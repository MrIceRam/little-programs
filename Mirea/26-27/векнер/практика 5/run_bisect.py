# -*- coding: utf-8 -*-
"""Бисекция: оставляем по одному блоку из test_scheme2.xprt и проверяем init."""
import re, os
import comtypes.client as cc

BASE = r'D:\it\little-programs\Mirea\26-27\векнер\практика 5'
data = open(os.path.join(BASE, 'test_scheme2.xprt'), 'rb').read().decode('utf-8', 'replace')

# собрать объекты
objs = []
pos = 0
while True:
    i = data.find('<object>', pos)
    if i < 0:
        break
    j = data.find('</object>', i) + len('</object>')
    seg = data[i:j]
    pos = j
    m = re.search(r'<class_name>`([^`]*)`</class_name>', seg)
    n = re.search(r'<name>`([^`]*)`</name>', seg)
    objs.append((n.group(1) if n else '?', m.group(1) if m else '?', seg))

print('objects:', [(n, c) for n, c, s in objs])

mod = cc.GetModule(r'C:\SimInTech64\source\exe\mmain.tlb')
obj = cc.CreateObject('{ACE730D7-1712-4C70-87C8-7E4C55622E91}')
srv = obj.QueryInterface(mod.IMVTU_Server)

def test_subset(keep_classes, label):
    parts = [s for n, c, s in objs if c in keep_classes]
    new_data = data
    for n, c, s in objs:
        if c not in keep_classes:
            new_data = new_data.replace(s, '')
    fname = os.path.join(BASE, 'bisect_tmp.xprt')
    with open(fname, 'w', encoding='utf-8') as f:
        f.write(new_data)
    try:
        prj = srv.OpenProject(fname)
        srv.ProjectStart(prj)
        st = srv.GetProjectStateFlag(prj)
        srv.ProjectStop(prj)
        srv.CloseProject(prj)
    except Exception as e:
        st = f'ERR {e}'
    print(f'{label:40s} state={st}')

test_subset({'Ступенька'}, 'only Ступенька')
test_subset({'Передаточная функция общего вида'}, 'only Ws')
test_subset({'Временной график'}, 'only График')
test_subset({'В файл'}, 'only В файл')
test_subset({'Ступенька', 'Передаточная функция общего вида', 'Математическая связь'}, 'step+ws+wires')
print('done')
