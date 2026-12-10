# -*- coding: utf-8 -*-
"""Проверка комбинаций: блоки + связи без декоративных примитивов."""
import re, os
import comtypes.client as cc

BASE = r'D:\it\little-programs\Mirea\26-27\векнер\практика 5'
data = open(os.path.join(BASE, 'test_scheme2.xprt'), 'rb').read().decode('utf-8', 'replace')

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

mod = cc.GetModule(r'C:\SimInTech64\source\exe\mmain.tlb')
obj = cc.CreateObject('{ACE730D7-1712-4C70-87C8-7E4C55622E91}')
srv = obj.QueryInterface(mod.IMVTU_Server)

CORE = {'Ступенька', 'Передаточная функция общего вида', 'Временной график',
        'В файл', 'Математическая'}

def test_subset(keep_classes, label):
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
    print(f'{label:55s} state={st}')

test_subset(CORE, 'core (step+ws+graph+tofile+wires)')

# теперь добавляем примитивы по одному типу
for extra in ['Line', 'PolyLine', 'Point', 'Arc', 'Circle', 'Polygon', 'RotatedText']:
    test_subset(CORE | {extra}, f'core + {extra}')

print('done')
