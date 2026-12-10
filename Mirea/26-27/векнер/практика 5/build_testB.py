# -*- coding: utf-8 -*-
"""Тест B: только перепайка питателя ToFile11 на Integrator4 (индекс 4, порт 1)."""
import re

BASE = r'D:\it\little-programs\Mirea\26-27\векнер\практика 5'
pwm = open(BASE + r'\pwm.xprt', 'rb').read().decode('utf-8', 'replace')

p0 = pwm.find('<page>')
toks = re.compile(r'<(/?)(page|object)>')
page_depth, obj_depth, cur, page_end = 1, 0, None, None
objs = []
for m in toks.finditer(pwm, p0 + len('<page>')):
    closing = m.group(1) == '/'
    tag = m.group(2)
    if tag == 'page':
        if closing:
            page_depth -= 1
            if page_depth == 0:
                page_end = m.start(); break
        else:
            page_depth += 1
    else:
        if not closing:
            if page_depth == 1 and obj_depth == 0: cur = m.start()
            obj_depth += 1
        else:
            obj_depth -= 1
            if page_depth == 1 and obj_depth == 0: objs.append((cur, m.end()))

names = []
for s, e in objs:
    m = re.search(r'<name>`([^`]*)`</name>', pwm[s:s+400])
    names.append(m.group(1) if m else '?')
tf_idx = names.index('ToFile11')
feed_idx = names.index('MBTYWire3')
int_idx = names.index('Integrator4')
print('ToFile11:', tf_idx, 'Integrator4:', int_idx, 'feeder pos:', feed_idx)

wire_tpl = open(BASE + r'\parts\wire.xml', 'rb').read().decode('utf-8', 'replace')
w = wire_tpl
w = w.replace('<name>`MBTYWire`</name>', '<name>`W_test`</name>', 1)
w = w.replace('<value>`MBTYWire`</value>', '<value>`W_test`</value>', 1)
w = re.sub(r'<start_bl_index>`[^`]*`</start_bl_index>', '<start_bl_index>`%d`</start_bl_index>' % int_idx, w)
w = re.sub(r'<start_bl_name>`[^`]*`</start_bl_name>', '<start_bl_name>`Integrator4`</start_bl_name>', w)
w = re.sub(r'<start_port_index>`[^`]*`</start_port_index>', '<start_port_index>`1`</start_port_index>', w)
w = re.sub(r'<end_bl_index>`[^`]*`</end_bl_index>', '<end_bl_index>`%d`</end_bl_index>' % tf_idx, w)
w = re.sub(r'<end_bl_name>`[^`]*`</end_bl_name>', '<end_bl_name>`ToFile11`</end_bl_name>', w)
w = re.sub(r'<end_port_index>`[^`]*`</end_port_index>', '<end_port_index>`0`</end_port_index>', w)

fs, fe = objs[feed_idx]
doc = pwm[:fs] + w + pwm[fe:]
doc = doc.replace('reference.dat', 'test_b.dat')
open(BASE + r'\test_b.xprt', 'w', encoding='utf-8', newline='').write(doc)

import xml.parsers.expat as expat
p = expat.ParserCreate()
p.Parse(doc.encode('utf-8'), True)
print('XML OK, saved test_b.xprt')
