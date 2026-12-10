# -*- coding: utf-8 -*-
"""Варианты: pwm + отдельные добавки, проверка инициализации."""
import re, os, sys, time

BASE = r'D:\it\little-programs\Mirea\26-27\векнер\практика 5'
pwm = open(BASE + r'\pwm.xprt', 'rb').read().decode('utf-8', 'replace')
toks = re.compile(r'<(/?)(page|object)>')

p0 = pwm.find('<page>')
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
N = len(objs)

step_xml = open(BASE + r'\parts\step.xml', 'rb').read().decode('utf-8', 'replace')
ws_xml   = open(BASE + r'\parts\ws.xml',   'rb').read().decode('utf-8', 'replace')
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

STEP_I, WS_I = N, N + 1
wire_step_ws = make_wire('W_step', STEP_I, 'Step_source_1', 0, WS_I, 'Ws_3', 0)
wire_ws_tf   = make_wire('W_out',  WS_I, 'Ws_3', 1, tf_idx, 'ToFile11', 0)

variants = {
    'v1_step_only':  (step_xml,),
    'v2_ws_only':    (ws_xml,),
    'v3_step_ws':    (step_xml, ws_xml),
    'v4_with_wire':  (step_xml, ws_xml, wire_step_ws),
}
# v5: всё + перепайка
docs = {}
for nm, parts in variants.items():
    addition = '\n'.join(p.rstrip() for p in parts) + '\n  '
    docs[nm] = pwm[:page_end] + addition + pwm[page_end:]
# v5
fs, fe = objs[feed_idx]
d5 = pwm[:fs] + wire_ws_tf + pwm[fe:]
shift = len(wire_ws_tf) - (fe - fs)
pe5 = page_end + shift
addition = '\n'.join(p.rstrip() for p in (step_xml, ws_xml, wire_step_ws)) + '\n  '
docs['v5_full'] = d5[:pe5] + addition + d5[pe5:]

for nm, doc in docs.items():
    open(BASE + '\\' + nm + '.xprt', 'w', encoding='utf-8', newline='').write(doc)
print('built', list(docs))

# прогон по очереди: только init
import comtypes.client as cc
mod = cc.GetModule(r'C:\SimInTech64\source\exe\mmain.tlb')
srv = cc.CreateObject('{ACE730D7-1712-4C70-87C8-7E4C55622E91}').QueryInterface(mod.IMVTU_Server)
for nm in docs:
    try:
        prj = srv.OpenProject(BASE + '\\' + nm + '.xprt')
        srv.ProjectStart(prj)
        st = srv.GetProjectStateFlag(prj)
        print(nm, 'init state =', st)
        srv.ProjectStop(prj)
        srv.CloseProject(prj)
    except Exception as e:
        print(nm, 'EXC', e)
