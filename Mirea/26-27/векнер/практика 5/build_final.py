# -*- coding: utf-8 -*-
"""Финальная сборка: pwm host + k6(Константа=1) -> Ws5(наша ПФ) -> ToFile11.
Использование: build_final.py <a5> <out.xprt> <datname> [endtime]"""
import re, sys

BASE = r'D:\it\little-programs\Mirea\26-27\векнер\практика 5'
toks = re.compile(r'<(/?)(page|object)>')

A_COEFS = [0.3, 2.4, 2.1, 1.9, 1.6, 0.3]   # порядок SimInTech: от свободного члена
B_COEFS = [13]

def page_objects(txt):
    p0 = txt.find('<page>')
    pd_, od, cur, pe = 1, 0, None, None
    objs = []
    last_end = None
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
    # вставлять новые объекты надо сразу после последнего (перед <connect_list>)
    return objs, last_end

def fmt(v):
    if abs(v - round(v)) < 1e-12:
        return str(int(round(v)))
    return repr(v)

def main():
    a5 = float(sys.argv[1]) if len(sys.argv) > 1 else 0.3
    outx = sys.argv[2] if len(sys.argv) > 2 else 'scheme_final2.xprt'
    dat = sys.argv[3] if len(sys.argv) > 3 else 'out.dat'
    endtime = sys.argv[4] if len(sys.argv) > 4 else '60'

    a = A_COEFS[:-1] + [a5]
    a_str = '[[%s]]' % ' , '.join(fmt(x) for x in a)
    b_str = '[[%s]]' % ' , '.join(fmt(x) for x in B_COEFS)

    ex3 = open(BASE + r'\ex3.xprt', 'rb').read().decode('utf-8', 'replace')
    eobjs, _ = page_objects(ex3)
    frags = {}
    for sp in eobjs:
        m = re.search(r'<name>`([^`]*)`</name>', ex3[sp[0]:sp[0]+300])
        if m and m.group(1) in ('k6', 'Ws5'):
            frags[m.group(1)] = ex3[sp[0]:sp[1]]

    # настраиваем параметры
    ws = frags['Ws5']
    ws = re.sub(r'(<name>`b`</name>\s*<caption>`[^`]*`</caption>\s*<type>`\d+`</type>\s*<mode>`\d+`</mode>\s*<value>)`[^`]*`(</value>)',
                r'\g<1>`' + b_str + r'`\g<2>', ws, count=1)
    ws = re.sub(r'(<name>`a`</name>\s*<caption>`[^`]*`</caption>\s*<type>`\d+`</type>\s*<mode>`\d+`</mode>\s*<value>)`[^`]*`(</value>)',
                r'\g<1>`' + a_str + r'`\g<2>', ws, count=1)
    assert ('`%s`' % a_str) in ws, 'a not set'
    k6 = frags['k6']  # значение уже [1]

    # порты
    for nm, frag in (('k6', k6), ('Ws5', ws)):
        ps = frag.find('<ports>'); pe2 = frag.find('</ports>')
        pn = re.findall(r'<name>`([^`]*)`</name>', frag[ps:pe2])
        print(nm, 'ports:', pn)

    # --- уникальные UID / BlockIndex во избежание конфликтов с host ---
    pwm0 = open(BASE + r'\pwm.xprt', 'rb').read().decode('utf-8', 'replace')
    used = set(re.findall(r'<uid>`(\d+)`</uid>', pwm0))
    fresh = 100
    def remap_ids(frag):
        def repl(m):
            nonlocal fresh
            while str(fresh) in used:
                fresh += 1
            v = str(fresh)
            used.add(v)
            fresh += 1
            return m.group(1) + v + m.group(3)
        # <uid>`N`</uid>
        frag = re.sub(r'(<uid>`)(\d+)(`</uid>)', repl, frag)
        # свойства BlockIndex / UID
        frag = re.sub(r'(<name>`(?:BlockIndex|UID)`</name>(?:(?!</data>).)*?<value>`)(\d+)(`</value>)', repl, frag, flags=re.S)
        return frag
    k6 = remap_ids(k6)
    ws = remap_ids(ws)

    pwm = open(BASE + r'\pwm.xprt', 'rb').read().decode('utf-8', 'replace')
    pobjs, page_end = page_objects(pwm)
    names = []
    for sp in pobjs:
        m = re.search(r'<name>`([^`]*)`</name>', pwm[sp[0]:sp[0]+300])
        names.append(m.group(1) if m else '?')
    tf_idx = names.index('ToFile11')
    feed_idx = names.index('MBTYWire3')
    N = len(pobjs)
    K_I, W_I = N, N + 1

    wire_tpl = open(BASE + r'\parts\wire.xml', 'rb').read().decode('utf-8', 'replace')
    def make_wire(name, sbi, sbn, spi, ebi, ebn, epi):
        w = wire_tpl
        w = w.replace('<name>`MBTYWire`</name>', '<name>`%s`</name>' % name, 1)
        w = w.replace('<value>`MBTYWire`</value>', '<value>`%s`</value>' % name, 1)
        w = re.sub(r'<start_bl_index>`[^`]*`</start_bl_index>', '<start_bl_index>`%d`</start_bl_index>' % sbi, w)
        w = re.sub(r'<start_bl_name>`[^`]*`</start_bl_name>', '<start_bl_name>`%s`</start_bl_name>' % sbn, w)
        w = re.sub(r'<start_port_index>`[^`]*`</start_port_index>', '<start_port_index>`%d`</start_port_index>' % spi, w)
        w = re.sub(r'<end_bl_index>`[^`]*`</end_bl_index>', '<end_bl_index>`%d`</end_bl_index>' % ebi, w)
        w = re.sub(r'<end_bl_name>`[^`]*`</end_bl_name>', '<end_bl_name>`%s`</end_bl_name>' % ebn, w)
        w = re.sub(r'<end_port_index>`[^`]*`</end_port_index>', '<end_port_index>`%d`</end_port_index>' % epi, w)
        return w

    # порты: k6 outport — узнаем из списка портов (первый = index 0)
    wire_k_ws = make_wire('W_in', K_I, 'k6', 0, W_I, 'Ws5', 0)
    wire_ws_tf = make_wire('W_out', W_I, 'Ws5', 1, tf_idx, 'ToFile11', 0)

    # перепайка питателя
    fs, fe = pobjs[feed_idx]
    doc = pwm[:fs] + wire_ws_tf + pwm[fe:]
    shift = len(wire_ws_tf) - (fe - fs)
    pe2 = page_end + shift
    addition = k6.rstrip() + '\n' + ws.rstrip() + '\n' + wire_k_ws.rstrip() + '\n  '
    doc = doc[:pe2] + addition + doc[pe2:]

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
    print('saved', outx, 'XML OK, a =', a_str)

if __name__ == '__main__':
    main()
