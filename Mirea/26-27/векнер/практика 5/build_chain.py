# -*- coding: utf-8 -*-
"""Сборка схемы: W(p)=13/D(p) цепочкой интеграторов из родных блоков pwm.
D(p) = a0 p^5 + a1 p^4 + a2 p^3 + a3 p^2 + a4 p + a5
ds5 = (13*u - a5*s1 - a4*s2 - a3*s3 - a2*s4 - a1*s5)/a0,  y = s1.
Sum1.a=[13,-a5,-a4] (u,s1,s2); Sum2.a=[-a3,-a2,-a1] (s3,s4,s5);
Sum3.a=[1,1,0] (Sum1,Sum2,const); Int1.k=1/a0; Int2..5.k=1.
Использование: build_chain.py <out.xprt> <dat> <endtime> <a0> <a1> <a2> <a3> <a4> <a5>
"""
import re, sys

BASE = r'D:\it\little-programs\Mirea\26-27\векнер\практика 5'
toks = re.compile(r'<(/?)(page|object)>')

def page_objects(txt):
    p0 = txt.find('<page>')
    pd_, od, cur, pe, last_end = 1, 0, None, None, None
    objs = []
    for m in toks.finditer(txt, p0 + 6):
        cl = m.group(1) == '/'
        if m.group(2) == 'page':
            pd_ += -1 if cl else 1
            if pd_ == 0:
                pe = m.start(); break
        else:
            if not cl:
                if pd_ == 1 and od == 0: cur = m.start()
                od += 1
            else:
                od -= 1
                if pd_ == 1 and od == 0:
                    objs.append((cur, m.end()))
                    last_end = m.end()
    return objs, last_end

def fmt(v):
    if v == int(v):
        return str(int(v))
    return ('%.10g' % v)

def main():
    outx = sys.argv[1]
    dat = sys.argv[2]
    endtime = sys.argv[3]
    a0, a1, a2, a3, a4, a5 = map(float, sys.argv[4:10])

    pwm = open(BASE + r'\pwm.xprt', 'rb').read().decode('utf-8', 'replace')
    pobjs, last_end = page_objects(pwm)
    names = []
    frags = {}
    for sp in pobjs:
        m = re.search(r'<name>`([^`]*)`</name>', pwm[sp[0]:sp[0]+300])
        nm = m.group(1) if m else '?'
        names.append(nm)
        if nm in ('k6', 'Add_oper14', 'Integrator4'):
            frags[nm] = pwm[sp[0]:sp[1]]
    tf_idx = names.index('ToFile11')
    feed_idx = names.index('MBTYWire3')
    N = len(pobjs)

    used_uids = set(re.findall(r'<uid>`(\d+)`</uid>', pwm))
    fresh = [200]
    def remap_ids(frag):
        def repl(m):
            while str(fresh[0]) in used_uids:
                fresh[0] += 1
            v = str(fresh[0])
            used_uids.add(v)
            fresh[0] += 1
            return m.group(1) + v + m.group(3)
        frag = re.sub(r'(<uid>`)(\d+)(`</uid>)', repl, frag)
        frag = re.sub(r'(<name>`(?:BlockIndex|UID)`</name>(?:(?!</data>).)*?<value>`)(\d+)(`</value>)',
                      repl, frag, flags=re.S)
        return frag

    def shift_points(frag, dx, dy):
        m = re.search(r'(<points>\s*<type>`26`</type>\s*<value>)`(\[[^`]*\])`(</value>)', frag)
        if not m:
            return frag
        coords = re.findall(r'\((-?[\d.]+) , (-?[\d.]+)\)', m.group(2))
        new = '[' + ','.join('(%s , %s)' % (fmt(float(x) + dx), fmt(float(y) + dy)) for x, y in coords) + ']'
        return frag[:m.start(2)] + '`' + new + '`' + frag[m.end(2):]

    def clone(frag, oldname, newname, dx=0, dy=0):
        f = frag
        f = f.replace('<name>`%s`</name>' % oldname, '<name>`%s`</name>' % newname, 1)
        f = f.replace('<value>`%s`</value>' % oldname, '<value>`%s`</value>' % newname, 1)
        f = remap_ids(f)
        f = shift_points(f, dx, dy)
        return f

    def set_param(frag, pname, value, occurrence=1):
        # движок читает <textvalue> — меняем и <value>, и <textvalue>
        pat = re.compile(r'(<name>`%s`</name>\s*<caption>`[^`]*`</caption>\s*<type>`\d+`</type>\s*<mode>`\d+`</mode>\s*<value>)`[^`]*`(</value>\s*<textvalue>)`[^`]*`(</textvalue>)' % pname)
        compact = value.replace(' ', '')
        cnt = [0]
        def repl(m):
            cnt[0] += 1
            if cnt[0] == occurrence:
                return m.group(1) + '`' + value + '`' + m.group(2) + '`' + compact + '`' + m.group(3)
            return m.group(0)
        return pat.sub(repl, frag)

    # --- клонируемые блоки ---
    blocks = []
    # константа
    blocks.append(clone(frags['k6'], 'k6', 'U1', 0, 200))
    # сумматоры
    s1w = '[%s , %s , %s]' % (fmt(13.0), fmt(-a5), fmt(-a4))
    s2w = '[%s , %s , %s]' % (fmt(-a3), fmt(-a2), fmt(-a1))
    b = clone(frags['Add_oper14'], 'Add_oper14', 'Sum1', 0, 260)
    blocks.append(set_param(b, 'a', s1w))
    b = clone(frags['Add_oper14'], 'Add_oper14', 'Sum2', 0, 320)
    blocks.append(set_param(b, 'a', s2w))
    b = clone(frags['Add_oper14'], 'Add_oper14', 'Sum3', 0, 380)
    blocks.append(set_param(b, 'a', '[1 , 1 , 0]'))
    # интеграторы
    k1 = fmt(1.0 / a0)
    for i in range(1, 6):
        b = clone(frags['Integrator4'], 'Integrator4', 'Int%d' % i, 60 * i, 440)
        b = set_param(b, 'k', '[%s]' % (k1 if i == 1 else '1'), occurrence=1)
        blocks.append(b)

    IDX = {}
    for i, nm in enumerate(['U1', 'Sum1', 'Sum2', 'Sum3', 'Int1', 'Int2', 'Int3', 'Int4', 'Int5']):
        IDX[nm] = N + i

    wire_tpl = open(BASE + r'\parts\wire.xml', 'rb').read().decode('utf-8', 'replace')
    wn = [0]
    def make_wire(sbn, spi, ebn, epi):
        wn[0] += 1
        w = wire_tpl
        w = w.replace('<name>`MBTYWire`</name>', '<name>`WW%d`</name>' % wn[0], 1)
        w = w.replace('<value>`MBTYWire`</value>', '<value>`WW%d`</value>' % wn[0], 1)
        w = re.sub(r'<start_bl_index>`[^`]*`</start_bl_index>', '<start_bl_index>`%d`</start_bl_index>' % IDX[sbn], w)
        w = re.sub(r'<start_bl_name>`[^`]*`</start_bl_name>', '<start_bl_name>`%s`</start_bl_name>' % sbn, w)
        w = re.sub(r'<start_port_index>`[^`]*`</start_port_index>', '<start_port_index>`%d`</start_port_index>' % spi, w)
        w = re.sub(r'<end_bl_index>`[^`]*`</end_bl_index>', '<end_bl_index>`%d`</end_bl_index>' % (IDX.get(ebn, tf_idx) if ebn != 'ToFile11' else tf_idx), w)
        w = re.sub(r'<end_bl_name>`[^`]*`</end_bl_name>', '<end_bl_name>`%s`</end_bl_name>' % ebn, w)
        w = re.sub(r'<end_port_index>`[^`]*`</end_port_index>', '<end_port_index>`%d`</end_port_index>' % epi, w)
        return remap_ids(w)

    # порт-карта: Const out=0; Sum out=0, in=1..3; Int in=0, out=1; ToFile in=0
    wires = [
        make_wire('U1', 0, 'Sum1', 1),
        make_wire('Int5', 1, 'Sum1', 2),
        make_wire('Int4', 1, 'Sum1', 3),
        make_wire('Int3', 1, 'Sum2', 1),
        make_wire('Int2', 1, 'Sum2', 2),
        make_wire('Int1', 1, 'Sum2', 3),
        make_wire('Sum1', 0, 'Sum3', 1),
        make_wire('Sum2', 0, 'Sum3', 2),
        make_wire('U1', 0, 'Sum3', 3),
        make_wire('Sum3', 0, 'Int1', 0),
        make_wire('Int1', 1, 'Int2', 0),
        make_wire('Int2', 1, 'Int3', 0),
        make_wire('Int3', 1, 'Int4', 0),
        make_wire('Int4', 1, 'Int5', 0),
    ]
    wire_out = make_wire('Int5', 1, 'ToFile11', 0)

    # перепайка питателя ToFile11
    fs, fe = pobjs[feed_idx]
    doc = pwm[:fs] + wire_out + pwm[fe:]
    shift = len(wire_out) - (fe - fs)
    ins = last_end + shift
    addition = '\n'.join(b.rstrip() for b in blocks) + '\n' + '\n'.join(w.rstrip() for w in wires) + '\n  '
    doc = doc[:ins] + addition + doc[ins:]

    assert doc.count('reference.dat') == 1
    doc = doc.replace('reference.dat', dat)
    i = doc.find('<name>`endtime`</name>')
    j = doc.find('<value>`', i)
    k = doc.find('`</value>', j)
    doc = doc[:j] + '<value>`%s`' % endtime + doc[k:]

    open(BASE + '\\' + outx, 'w', encoding='utf-8', newline='').write(doc)
    import xml.parsers.expat as expat
    p = expat.ParserCreate()
    p.Parse(doc.encode('utf-8'), True)
    print('saved', outx, '| blocks+', len(blocks), 'wires+', len(wires) + 1)

if __name__ == '__main__':
    main()
