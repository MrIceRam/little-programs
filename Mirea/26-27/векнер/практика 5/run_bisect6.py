# -*- coding: utf-8 -*-
import re, os
import comtypes.client as cc

BASE = r'D:\it\little-programs\Mirea\26-27\векнер\практика 5'

pwm = open(os.path.join(BASE, 'pwm.xprt'), 'rb').read().decode('utf-8', 'replace')
test = open(os.path.join(BASE, 'test_scheme2.xprt'), 'rb').read().decode('utf-8', 'replace')

def get_obj(data, name):
    pos = 0
    while True:
        s = data.find('<object>', pos)
        if s < 0:
            return None
        e = data.find('</object>', s) + len('</object>')
        seg = data[s:e]
        m = re.search(r'<name>`([^`]*)`</name>', seg)
        if m and m.group(1) == name:
            return seg
        pos = e

step_obj = get_obj(test, 'Step_source_1')
ws_obj = get_obj(test, 'Ws_3')
tofile_obj = get_obj(pwm, 'ToFile11')
graph_obj = get_obj(pwm, 'TimeGraphic9')

first_obj = pwm.find('<object>')
last_obj_end = pwm.rfind('</object>') + len('</object>')
header = pwm[:first_obj]
footer = pwm[last_obj_end:]

mod = cc.GetModule(r'C:\SimInTech64\source\exe\mmain.tlb')
obj = cc.CreateObject('{ACE730D7-1712-4C70-87C8-7E4C55622E91}')
srv = obj.QueryInterface(mod.IMVTU_Server)

variants = [
    ('step only', [step_obj]),
    ('ws only', [ws_obj]),
    ('tofile only', [tofile_obj]),
    ('graph only', [graph_obj]),
    ('step+ws', [step_obj, ws_obj]),
]
for label, objs in variants:
    doc = header + '\n' + '\n'.join(objs) + '\n' + footer
    fname = os.path.join(BASE, 'bisect_tmp2.xprt')
    with open(fname, 'w', encoding='utf-8') as f:
        f.write(doc)
    try:
        prj = srv.OpenProject(fname)
        srv.ProjectStart(prj)
        st = srv.GetProjectStateFlag(prj)
        srv.ProjectStop(prj)
        srv.CloseProject(prj)
        print(f'{label:20s} state={st}')
    except Exception as e:
        print(f'{label:20s} CRASH {type(e).__name__}')

print('done')
