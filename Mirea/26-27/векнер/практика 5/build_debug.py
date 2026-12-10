# -*- coding: utf-8 -*-
"""Поэтапная диагностика цепочки: T1 интегратор, T2 сумматор, T3 tap Sum3."""
import re, sys
sys.path.insert(0, r'D:\it\little-programs\Mirea\26-27\векнер\практика 5')
from build_chain import page_objects, BASE, fmt

pwm = open(BASE + r'\pwm.xprt', 'rb').read().decode('utf-8', 'replace')
pobjs, last_end = page_objects(pwm)
names, frags = [], {}
for sp in pobjs:
    m = re.search(r'<name>`([^`]*)`</name>', pwm[sp[0]:sp[0]+300])
    nm = m.group(1) if m else '?'
    names.append(nm)
    if nm in ('k6', 'Add_oper14', 'Integrator4'):
        frags[nm] = pwm[sp[0]:sp[1]]
tf_idx = names.index('ToFile11')
feed_idx = names.index('MBTYWire3')
N = len(pobjs)

used = set(re.findall(r'<uid>`(\d+)`</uid>', pwm))
fresh = [500]
def remap_ids(frag):
    def repl(m):
        while str(fresh[0]) in used: fresh[0] += 1
        v = str(fresh[0]); used.add(v); fresh[0] += 1
        return m.group(1) + v + m.group(3)
    frag = re.sub(r'(<uid>`)(\d+)(`</uid>)', repl, frag)
    frag = re.sub(r'(<name>`(?:BlockIndex|UID)`</name>(?:(?!</data>).)*?<value>`)(\d+)(`</value>)', repl, frag, flags=re.S)
    return frag

def clone(frag, oldname, newname):
    f = frag.replace('<name>`%s`</name>' % oldname, '<name>`%s`</name>' % newname, 1)
    f = f.replace('<value>`%s`</value>' % oldname, '<value>`%s`</value>' % newname, 1)
    return remap_ids(f)

def set_param(frag, pname, value, occurrence=1):
    pat = re.compile(r'(<name>`%s`</name>\s*<caption>`[^`]*`</caption>\s*<type>`\d+`</type>\s*<mode>`\d+`</mode>\s*<value>)`[^`]*`(</value>)' % pname)
    cnt = [0]
    def repl(m):
        cnt[0] += 1
        return m.group(1) + '`' + value + '`' + m.group(2) if cnt[0] == occurrence else m.group(0)
    return pat.sub(repl, frag)

wire_tpl = open(BASE + r'\parts\wire.xml', 'rb').read().decode('utf-8', 'replace')
def make_wire(wname, sbi, sbn, spi, ebi, ebn, epi):
    w = wire_tpl
    w = w.replace('<name>`MBTYWire`</name>', '<name>`%s`</name>' % wname, 1)
    w = w.replace('<value>`MBTYWire`</value>', '<value>`%s`</value>' % wname, 1)
    w = re.sub(r'<start_bl_index>`[^`]*`</start_bl_index>', '<start_bl_index>`%d`</start_bl_index>' % sbi, w)
    w = re.sub(r'<start_bl_name>`[^`]*`</start_bl_name>', '<start_bl_name>`%s`</start_bl_name>' % sbn, w)
    w = re.sub(r'<start_port_index>`[^`]*`</start_port_index>', '<start_port_index>`%d`</start_port_index>' % spi, w)
    w = re.sub(r'<end_bl_index>`[^`]*`</end_bl_index>', '<end_bl_index>`%d`</end_bl_index>' % ebi, w)
    w = re.sub(r'<end_bl_name>`[^`]*`</end_bl_name>', '<end_bl_name>`%s`</end_bl_name>' % ebn, w)
    w = re.sub(r'<end_port_index>`[^`]*`</end_port_index>', '<end_port_index>`%d`</end_port_index>' % epi, w)
    return remap_ids(w)

def build(fname, dat, blocks, wires, tap):
    """blocks: list of frag; wires: list of (sbn,spi,ebn,epi); tap=(sbn,spi) к ToFile.
    blocks[0] имеет индекс N и т.д.; блоки задаются списком (name, frag)."""
    IDX = {nm: N + i for i, (nm, _) in enumerate(blocks)}
    frags_ = [f for _, f in blocks]
    wires_xml = []
    for j, (sbn, spi, ebn, epi) in enumerate(wires):
        ebi = tf_idx if ebn == 'ToFile11' else IDX[ebn]
        wires_xml.append(make_wire('WD%d' % (j + 1), IDX[sbn], sbn, spi, ebi, ebn, epi))
    sbn, spi = tap
    wire_out = make_wire('WDout', IDX[sbn], sbn, spi, tf_idx, 'ToFile11', 0)
    fs, fe = pobjs[feed_idx]
    doc = pwm[:fs] + wire_out + pwm[fe:]
    shift = len(wire_out) - (fe - fs)
    ins = last_end + shift
    addition = '\n'.join(f.rstrip() for f in frags_) + '\n' + '\n'.join(w.rstrip() for w in wires_xml) + '\n  '
    doc = doc[:ins] + addition + doc[ins:]
    assert doc.count('reference.dat') == 1
    doc = doc.replace('reference.dat', dat)
    open(BASE + '\\' + fname, 'w', encoding='utf-8', newline='').write(doc)
    print('built', fname)

# T1: U1 -> Int1(k=3.333) -> ToFile   ожидание: 3.333*t
u1 = clone(frags['k6'], 'k6', 'U1')
i1 = set_param(clone(frags['Integrator4'], 'Integrator4', 'Int1'), 'k', '[3.333333333]')
build('dbg_t1.xprt', 'dbg_t1.dat',
      [('U1', u1), ('Int1', i1)],
      [('U1', 0, 'Int1', 0)],
      ('Int1', 1))

# T2: U1 -> три входа Sum1 -> ToFile  ожидание: 13-0.3-2.4 = 10.3
s1 = set_param(clone(frags['Add_oper14'], 'Add_oper14', 'Sum1'), 'a', '[13 , -0.3 , -2.4]')
build('dbg_t2.xprt', 'dbg_t2.dat',
      [('U1', clone(frags['k6'], 'k6', 'U1')), ('Sum1', s1)],
      [('U1', 0, 'Sum1', 1), ('U1', 0, 'Sum1', 2), ('U1', 0, 'Sum1', 3)],
      ('Sum1', 0))

# T3: U1 -> Sum3 -> Int1 -> ToFile(tap Sum3)  ожидание: 13
s3 = set_param(clone(frags['Add_oper14'], 'Add_oper14', 'Sum3'), 'a', '[13 , 1 , 0]')
build('dbg_t3.xprt', 'dbg_t3.dat',
      [('U1', clone(frags['k6'], 'k6', 'U1')), ('Sum3', s3), ('Int1', clone(frags['Integrator4'], 'Integrator4', 'Int1'))],
      [('U1', 0, 'Sum3', 1), ('Sum3', 0, 'Int1', 0)],
      ('Sum3', 0))
