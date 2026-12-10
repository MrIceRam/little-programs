# -*- coding: utf-8 -*-
import re, os
import comtypes.client as cc

BASE = r'D:\it\little-programs\Mirea\26-27\векнер\практика 5'
doc = open(os.path.join(BASE, 'scheme_final.xprt'), encoding='utf-8').read()

mod = cc.GetModule(r'C:\SimInTech64\source\exe\mmain.tlb')
obj = cc.CreateObject('{ACE730D7-1712-4C70-87C8-7E4C55622E91}')
srv = obj.QueryInterface(mod.IMVTU_Server)

def try_open(label, drop_wires=False):
    d = doc
    if drop_wires:
        pos = 0
        out = []
        while True:
            i = d.find('<object>', pos)
            if i < 0:
                break
            j = d.find('</object>', i) + len('</object>')
            seg = d[i:j]
            m = re.search(r'<class_name>`([^`]*)`</class_name>', seg)
            if m and 'связь' in m.group(1).lower():
                d = d.replace(seg, '')
                continue
            pos = j
    fname = os.path.join(BASE, 'bisect_tmp2.xprt')
    with open(fname, 'w', encoding='utf-8') as f:
        f.write(d)
    try:
        prj = srv.OpenProject(fname)
        srv.ProjectStart(prj)
        st = srv.GetProjectStateFlag(prj)
        srv.ProjectStop(prj)
        srv.CloseProject(prj)
        print(label, '-> state', st)
    except Exception as e:
        print(label, '-> CRASH', type(e).__name__)

try_open('только блоки, без связей', drop_wires=True)
print('done')
