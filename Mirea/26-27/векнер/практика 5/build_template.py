# -*- coding: utf-8 -*-
"""Собирает рабочий шаблон схемы и прогоняет его с записью данных."""
import re, os, time
import comtypes.client as cc

BASE = r'D:\it\little-programs\Mirea\26-27\векнер\практика 5'
data = open(os.path.join(BASE, 'test_scheme2.xprt'), 'rb').read().decode('utf-8', 'replace')

CORE = {'Ступенька', 'Передаточная функция общего вида', 'В файл', 'Математическая'}
# удалить всё лишнее
out = []
pos = 0
while True:
    i = data.find('<object>', pos)
    if i < 0:
        break
    j = data.find('</object>', i) + len('</object>')
    seg = data[i:j]
    m = re.search(r'<class_name>`([^`]*)`</class_name>', seg)
    cls = m.group(1) if m else '?'
    e = re.search(r'<end_bl_name>`([^`]*)`</end_bl_name>', seg)
    endname = e.group(1) if e else ''
    if cls in CORE and not (cls == 'Математическая' and endname == 'TimeGraphic_0'):
        out.append((i, j, seg))
    pos = j

new_data = data
pos = 0
for i, j, seg in out:
    pass
# удаляем НЕ-ядро
result = data
pos = 0
while True:
    i = result.find('<object>', pos)
    if i < 0:
        break
    j = result.find('</object>', i) + len('</object>')
    seg = result[i:j]
    m = re.search(r'<class_name>`([^`]*)`</class_name>', seg)
    cls = m.group(1) if m else '?'
    e = re.search(r'<end_bl_name>`([^`]*)`</end_bl_name>', seg)
    endname = e.group(1) if e else ''
    if not (cls in CORE and not (cls == 'Математическая' and endname == 'TimeGraphic_0')):
        result = result.replace(seg, '')
        pos = 0
        continue
    pos = j

tmpl = os.path.join(BASE, 'scheme_tofile.xprt')
with open(tmpl, 'w', encoding='utf-8') as f:
    f.write(result)
print('template saved:', tmpl, len(result), 'chars')

# прогон
mod = cc.GetModule(r'C:\SimInTech64\source\exe\mmain.tlb')
obj = cc.CreateObject('{ACE730D7-1712-4C70-87C8-7E4C55622E91}')
srv = obj.QueryInterface(mod.IMVTU_Server)

outfile = os.path.join(BASE, 'test_data.dat')
if os.path.exists(outfile):
    os.remove(outfile)

prj = srv.OpenProject(tmpl)
srv.ProjectStart(prj)
print('state:', srv.GetProjectStateFlag(prj))
r = srv.RunTo(prj, 30)
print('RunTo:', r, 't =', srv.GetProjectTime(prj), 'state:', srv.GetProjectStateFlag(prj))
srv.ProjectStop(prj)
srv.CloseProject(prj)

if os.path.exists(outfile):
    lines = open(outfile).readlines()
    print('lines:', len(lines))
    print('head:', ''.join(lines[:3]))
    print('tail:', ''.join(lines[-3:]))
else:
    print('NO DATA FILE')
print('done')
