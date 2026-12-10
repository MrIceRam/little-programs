# -*- coding: utf-8 -*-
"""Сборка итоговой схемы из частей pwm + test, прогон с записью данных."""
import re, os, time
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
wire_tpl = get_obj(pwm, 'MBTYWire')

def set_value(obj, prop_name, value):
    """Установить value у свойства с данным name внутри объекта."""
    pat = re.compile(r'(<name>`' + re.escape(prop_name) + r'`</name>\s*<caption>`[^`]*`</caption>\s*<type>`\d+`</type>\s*<mode>`\d+`</mode>\s*<value>)`[^`]*`', re.S)
    new, n = pat.subn(lambda m: m.group(1) + '`' + value + '`', obj, count=1)
    assert n == 1, f'prop {prop_name} not found'
    return new

def set_points(obj, pts):
    pat = re.compile(r'(<points>\s*<type>`26`</type>\s*<value>)`[^`]*`', re.S)
    return pat.sub(lambda m: m.group(1) + '`' + pts + '`', obj, count=1)

# --- конфиг блоков ---
step_obj = set_value(step_obj, 't', '[0]')
step_obj = set_value(step_obj, 'y0', '[0]')
step_obj = set_value(step_obj, 'yk', '[1]')
step_obj = set_points(step_obj, '[(130 , 120),(160 , 120),(130 , 100),(130 , 145)]')

ws_obj = set_value(ws_obj, 'b', '[[13]]')
ws_obj = set_value(ws_obj, 'a', '[[0.3,2.4,2.1,1.9,1.6,0.3]]')
ws_obj = set_points(ws_obj, '[(250 , 110),(340 , 110),(250 , 90),(250 , 135)]')

datafile = os.path.join(BASE, 'data', 'case.dat').replace('\\', '/')
os.makedirs(os.path.join(BASE, 'data'), exist_ok=True)
tofile_obj = set_value(tofile_obj, 'filename', 'data/case.dat')
tofile_obj = set_value(tofile_obj, 'step', '[0.01]')
tofile_obj = set_points(tofile_obj, '[(450 , 200),(466 , 200),(450 , 184),(450 , 220)]')

graph_obj = set_points(graph_obj, '[(400 , 60),(760 , 60),(400 , 30),(400 , 260)]')

def make_wire(wid, s_idx, s_name, s_port, sx, sy, e_idx, e_name, e_port, ex, ey):
    w = wire_tpl
    w = re.sub(r'<name>`[^`]*`</name>', f'<name>`Wire{wid}`</name>', w, count=1)
    w = re.sub(r'<start_bl_index>`[^`]*`</start_bl_index>', f'<start_bl_index>`{s_idx}`</start_bl_index>', w)
    w = re.sub(r'<start_bl_name>`[^`]*`</start_bl_name>', f'<start_bl_name>`{s_name}`</start_bl_name>', w)
    w = re.sub(r'<start_port_index>`[^`]*`</start_port_index>', f'<start_port_index>`{s_port}`</start_port_index>', w)
    w = re.sub(r'<start_x>`[^`]*`</start_x>', f'<start_x>`{sx}`</start_x>', w)
    w = re.sub(r'<start_y>`[^`]*`</start_y>', f'<start_y>`{sy}`</start_y>', w)
    w = re.sub(r'<end_bl_index>`[^`]*`</end_bl_index>', f'<end_bl_index>`{e_idx}`</end_bl_index>', w)
    w = re.sub(r'<end_bl_name>`[^`]*`</end_bl_name>', f'<end_bl_name>`{e_name}`</end_bl_name>', w)
    w = re.sub(r'<end_port_index>`[^`]*`</end_port_index>', f'<end_port_index>`{e_port}`</end_port_index>', w)
    w = re.sub(r'<end_x>`[^`]*`</end_x>', f'<end_x>`{ex}`</end_x>', w)
    w = re.sub(r'<end_y>`[^`]*`</end_y>', f'<end_y>`{ey}`</end_y>', w)
    w = re.sub(r'(<points>\s*<type>`26`</type>\s*<value>)`[^`]*`', r'\g<1>`[(' + f'{sx} , {sy}),({ex} , {ey})' + ']`', w, flags=re.S)
    return w

w1 = make_wire(1, 0, 'Step_source_1', 0, 160, 122, 1, 'Ws_3', 0, 250, 122)
w2 = make_wire(2, 1, 'Ws_3', 1, 340, 122, 2, 'ToFile11', 0, 450, 202)
w3 = make_wire(3, 1, 'Ws_3', 1, 340, 122, 3, 'TimeGraphic9', 0, 400, 145)

objects = '\n'.join([step_obj, ws_obj, tofile_obj, graph_obj, w1, w2, w3])

# --- собираем документ: шапка pwm до первого <object>, объекты, от </object> последнего до конца ---
first_obj = pwm.find('<object>')
last_obj_end = pwm.rfind('</object>') + len('</object>')
header = pwm[:first_obj]
footer = pwm[last_obj_end:]
doc = header + '\n' + objects + '\n' + footer

out = os.path.join(BASE, 'scheme_final.xprt')
with open(out, 'w', encoding='utf-8') as f:
    f.write(doc)
print('saved', out, len(doc))

# --- прогон ---
mod = cc.GetModule(r'C:\SimInTech64\source\exe\mmain.tlb')
obj = cc.CreateObject('{ACE730D7-1712-4C70-87C8-7E4C55622E91}')
srv = obj.QueryInterface(mod.IMVTU_Server)

prj = srv.OpenProject(out)
srv.ProjectStart(prj)
print('state:', srv.GetProjectStateFlag(prj))
srv.ProjectRun(prj)
t0 = time.time()
last = -1
while time.time() - t0 < 120:
    srv.ProcessAllMessages()
    t = srv.GetProjectTime(prj)
    st = srv.GetProjectStateFlag(prj)
    if t != last:
        print('t =', t, 'state:', st)
        last = t
    if t >= 29.99 or st not in (1, 3):
        break
    time.sleep(0.05)
srv.ProjectStop(prj)
srv.CloseProject(prj)

df = os.path.join(BASE, 'data', 'case.dat')
if os.path.exists(df):
    lines = open(df).readlines()
    print('lines:', len(lines))
    print('head:', ''.join(lines[:3]))
    print('tail:', ''.join(lines[-3:]))
else:
    print('NO DATA FILE at', df)
print('done')
