# -*- coding: utf-8 -*-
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
    e = re.search(r'<end_bl_name>`([^`]*)`</end_bl_name>', seg)
    objs.append((m.group(1) if m else '?', e.group(1) if e else '', seg))

mod = cc.GetModule(r'C:\SimInTech64\source\exe\mmain.tlb')
obj = cc.CreateObject('{ACE730D7-1712-4C70-87C8-7E4C55622E91}')
srv = obj.QueryInterface(mod.IMVTU_Server)

CORE = {'Ступенька', 'Передаточная функция общего вида', 'Временной график',
        'В файл', 'Математическая'}

def test(label, drop_wire_to=None, extra_drop=set()):
    new_data = data
    for c, e, s in objs:
        if c not in CORE:
            new_data = new_data.replace(s, '')
        elif c == 'Математическая' and drop_wire_to and e == drop_wire_to:
            new_data = new_data.replace(s, '')
        elif c in extra_drop:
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
    except Exception as ex:
        st = f'ERR {ex}'
    print(f'{label:60s} state={st}')

test('full core, без связи ws->tofile', drop_wire_to='ToFile_0')
test('full core, без связи ws->graph', drop_wire_to='TimeGraphic_0')
test('tofile только: step+ws+tofile без graph', extra_drop={'Временной график'}, drop_wire_to='TimeGraphic_0')
print('done')
