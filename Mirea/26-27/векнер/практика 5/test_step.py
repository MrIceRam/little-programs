# -*- coding: utf-8 -*-
import os, time
import comtypes.client as cc

BASE = r'D:\it\little-programs\Mirea\26-27\векнер\практика 5'

mod = cc.GetModule(r'C:\SimInTech64\source\exe\mmain.tlb')
obj = cc.CreateObject('{ACE730D7-1712-4C70-87C8-7E4C55622E91}')
srv = obj.QueryInterface(mod.IMVTU_Server)

prj = srv.OpenProject(os.path.join(BASE, 'scheme_run.xprt'))
srv.ProjectStart(prj)
print('state:', srv.GetProjectStateFlag(prj))
srv.ProjectRun(prj)
for i in range(20):
    srv.ProjectStep(prj)
    srv.ProcessAllMessages()
    t = srv.GetProjectTime(prj)
    print(i, 't =', t, 'state:', srv.GetProjectStateFlag(prj))
srv.ProjectPause(prj)
srv.ProjectStop(prj)
srv.CloseProject(prj)
print('done')
