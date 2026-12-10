# -*- coding: utf-8 -*-
"""Базовый прогон pwm.xprt -> reference_base.dat"""
import os, time, shutil
import comtypes.client as cc

BASE = r'D:\it\little-programs\Mirea\26-27\векнер\практика 5'
mod = cc.GetModule(r'C:\SimInTech64\source\exe\mmain.tlb')
srv = cc.CreateObject('{ACE730D7-1712-4C70-87C8-7E4C55622E91}').QueryInterface(mod.IMVTU_Server)

df = os.path.join(BASE, 'reference.dat')
if os.path.exists(df):
    os.remove(df)

prj = srv.OpenProject(os.path.join(BASE, 'pwm.xprt'))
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
    shutil.copy(df, os.path.join(BASE, 'reference_base.dat'))
    print('baseline saved, lines:', sum(1 for _ in open(df)))
else:
    print('NO DATA FILE')
