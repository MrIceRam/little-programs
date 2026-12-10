# -*- coding: utf-8 -*-
"""Прогон scheme_host.xprt и сверка out.dat с Python-расчётом переходной."""
import os, sys, time
import comtypes.client as cc

BASE = r'D:\it\little-programs\Mirea\26-27\векнер\практика 5'
proj = sys.argv[1] if len(sys.argv) > 1 else 'scheme_host.xprt'
datafile = sys.argv[2] if len(sys.argv) > 2 else 'out.dat'

mod = cc.GetModule(r'C:\SimInTech64\source\exe\mmain.tlb')
srv = cc.CreateObject('{ACE730D7-1712-4C70-87C8-7E4C55622E91}').QueryInterface(mod.IMVTU_Server)

df = os.path.join(BASE, datafile)
if os.path.exists(df):
    os.remove(df)

prj = srv.OpenProject(os.path.join(BASE, proj))
srv.ProjectStart(prj)
print('state after start:', srv.GetProjectStateFlag(prj))
srv.ProjectRun(prj)
t0 = time.time()
last = -1
while time.time() - t0 < 300:
    srv.ProcessAllMessages()
    t = srv.GetProjectTime(prj)
    st = srv.GetProjectStateFlag(prj)
    if t != last:
        last = t
    if st == 0 or t >= 59.99:
        break
    time.sleep(0.1)
print('final t =', srv.GetProjectTime(prj), 'state:', srv.GetProjectStateFlag(prj))
srv.ProjectStop(prj)
srv.CloseProject(prj)

if os.path.exists(df):
    lines = open(df).readlines()
    print('data lines:', len(lines))
    print('head:', lines[:2])
    print('tail:', lines[-2:])
else:
    print('NO DATA FILE')
