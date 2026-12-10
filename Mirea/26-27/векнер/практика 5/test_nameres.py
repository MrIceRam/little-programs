# -*- coding: utf-8 -*-
"""Тест: если в связи поменять start_bl_name (индекс оставить старым/-1),
подключится ли она к другому блоку по имени?"""
import re, os, time
import comtypes.client as cc

BASE = r'D:\it\little-programs\Mirea\26-27\векнер\практика 5'
pwm = open(os.path.join(BASE, 'pwm.xprt'), 'rb').read().decode('utf-8', 'replace')

# найдём связь с start_bl_index=-1 и end ToFile11 (feeder)
pos = 0
feeder = None
while True:
    s = pwm.find('<object>', pos)
    if s < 0:
        break
    e = pwm.find('</object>', s) + len('</object>')
    seg = pwm[s:e]
    if 'ToFile11' in seg and 'start_bl_index>`-1`' in seg:
        feeder = seg
        break
    pos = e

assert feeder, 'feeder not found'
# меняем: старт от Integrator4 port 0 (выход интегратора)
new_feeder = feeder.replace('<start_bl_index>`-1`</start_bl_index>', '<start_bl_index>`-1`</start_bl_index>')
new_feeder = re.sub(r'<start_bl_name>`[^`]*`</start_bl_name>', '<start_bl_name>`Integrator4`</start_bl_name>', new_feeder)
if '<start_bl_name>' not in new_feeder:
    # добавим поле имени, если его не было
    new_feeder = new_feeder.replace('<start_port_index>`-1`</start_port_index>',
                                    '<start_bl_name>`Integrator4`</start_bl_name>\n   <start_port_index>`0`</start_port_index>')
new_feeder = new_feeder.replace('<start_port_index>`-1`</start_port_index>', '<start_port_index>`0`</start_port_index>')
doc = pwm.replace(feeder, new_feeder)
out = os.path.join(BASE, 'pwm_rewire.xprt')
open(out, 'w', encoding='utf-8').write(doc)
print('saved', out)

mod = cc.GetModule(r'C:\SimInTech64\source\exe\mmain.tlb')
obj = cc.CreateObject('{ACE730D7-1712-4C70-87C8-7E4C55622E91}')
srv = obj.QueryInterface(mod.IMVTU_Server)

df = os.path.join(BASE, 'reference.dat')
if os.path.exists(df):
    os.remove(df)

prj = srv.OpenProject(out)
srv.ProjectStart(prj)
print('state:', srv.GetProjectStateFlag(prj))
srv.ProjectRun(prj)
t0 = time.time()
while time.time() - t0 < 60:
    srv.ProcessAllMessages()
    t = srv.GetProjectTime(prj)
    st = srv.GetProjectStateFlag(prj)
    if t >= 2.5 or st not in (1, 3):
        break
    time.sleep(0.05)
print('t =', srv.GetProjectTime(prj), 'state:', srv.GetProjectStateFlag(prj))
srv.ProjectStop(prj)
srv.CloseProject(prj)

if os.path.exists(df):
    lines = open(df).readlines()
    print('reference.dat lines:', len(lines))
    print('head:', ''.join(lines[:3]))
    print('tail:', ''.join(lines[-3:]))
else:
    print('NO DATA FILE')
print('done')
