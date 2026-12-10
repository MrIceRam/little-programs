# -*- coding: utf-8 -*-
"""Сборка scheme_host.xprt: pwm.xprt + Ступенька -> Ws -> (перепайка) -> ToFile11.
Индексы блоков = порядок <object> внутри своей <page> (все объекты считаются)."""
import re, sys

BASE = r'D:\it\little-programs\Mirea\26-27\векнер\практика 5'
pwm = open(BASE + r'\pwm.xprt', 'rb').read().decode('utf-8', 'replace')

# --- 1. Найти объекты главной страницы (первый <page>) с учётом вложенности ---
p0 = pwm.find('<page>')
toks = re.compile(r'<(/?)(page|object)>')
page_depth = 1
obj_depth = 0
objs = []          # (start, end) прямых объектов главной страницы
cur = None
page_end = None
for m in toks.finditer(pwm, p0 + len('<page>')):
    closing = m.group(1) == '/'
    tag = m.group(2)
    if tag == 'page':
        if closing:
            page_depth -= 1
            if page_depth == 0:
                page_end = m.start()
                break
        else:
            page_depth += 1
    else:
        if not closing:
            if page_depth == 1 and obj_depth == 0:
                cur = m.start()
            obj_depth += 1
        else:
            obj_depth -= 1
            if page_depth == 1 and obj_depth == 0:
                objs.append((cur, m.end()))
assert page_end, 'page end not found'
print('objects on main page:', len(objs))

def obj_name(span):
    seg = pwm[span[0]:span[0]+400]
    m = re.search(r'<name>`([^`]*)`</name>', seg)
    return m.group(1) if m else '?'

names = [obj_name(s) for s in objs]
tf_idx = names.index('ToFile11')
feed_idx = names.index('MBTYWire3')
print('ToFile11 index:', tf_idx, '| feeder MBTYWire3 at object pos:', feed_idx)

N = len(objs)
STEP_I, WS_I = N, N + 1

# --- 2. Заготовки блоков ---
step_xml = open(BASE + r'\parts\step.xml', 'rb').read().decode('utf-8', 'replace')
ws_xml   = open(BASE + r'\parts\ws.xml',   'rb').read().decode('utf-8', 'replace')
wire_tpl = open(BASE + r'\parts\wire.xml', 'rb').read().decode('utf-8', 'replace')

def make_wire(name, sbi, sbn, spi, ebi, ebn, epi):
    w = wire_tpl
    # имя объекта (первое поле name) и свойство Name
    w = w.replace('<name>`MBTYWire`</name>', '<name>`%s`</name>' % name, 1)
    w = w.replace('<value>`MBTYWire`</value>', '<value>`%s`</value>' % name, 1)
    w = re.sub(r'<start_bl_index>`[^`]*`</start_bl_index>', '<start_bl_index>`%d`</start_bl_index>' % sbi, w)
    w = re.sub(r'<start_bl_name>`[^`]*`</start_bl_name>',   '<start_bl_name>`%s`</start_bl_name>' % sbn, w)
    w = re.sub(r'<start_port_index>`[^`]*`</start_port_index>', '<start_port_index>`%d`</start_port_index>' % spi, w)
    w = re.sub(r'<end_bl_index>`[^`]*`</end_bl_index>',     '<end_bl_index>`%d`</end_bl_index>' % ebi, w)
    w = re.sub(r'<end_bl_name>`[^`]*`</end_bl_name>',       '<end_bl_name>`%s`</end_bl_name>' % ebn, w)
    w = re.sub(r'<end_port_index>`[^`]*`</end_port_index>', '<end_port_index>`%d`</end_port_index>' % epi, w)
    return w

wire_step_ws = make_wire('W_step', STEP_I, 'Step_source_1', 0, WS_I, 'Ws_3', 0)
wire_ws_tf   = make_wire('W_out',  WS_I, 'Ws_3', 1, tf_idx, 'ToFile11', 0)

# --- 3. Перепайка питателя ToFile11 ---
fs, fe = objs[feed_idx]
doc = pwm[:fs] + wire_ws_tf + pwm[fe:]

# вставка новых объектов перед </page> главной страницы (page_end сместился)
shift = len(wire_ws_tf) - (fe - fs)
page_end2 = page_end + shift
addition = step_xml.rstrip() + '\n' + ws_xml.rstrip() + '\n' + wire_step_ws.rstrip() + '\n  '
doc = doc[:page_end2] + addition + doc[page_end2:]

# --- 4. filename и endtime ---
# filename только у ToFile11 (reference.dat встречается один раз?)
assert doc.count('reference.dat') == 1, doc.count('reference.dat')
doc = doc.replace('reference.dat', 'out.dat')
# endtime: первый endtime=2.5 в слое автоматики
assert doc.count('<name>`endtime`</name>') >= 1
i = doc.find('<name>`endtime`</name>')
j = doc.find('<value>`', i)
k = doc.find('`</value>', j)
print('old endtime:', doc[j+8:k])
doc = doc[:j] + '<value>`60`' + doc[k:]

out = BASE + r'\scheme_host.xprt'
open(out, 'w', encoding='utf-8', newline='').write(doc)
print('saved', out, 'len', len(doc))
