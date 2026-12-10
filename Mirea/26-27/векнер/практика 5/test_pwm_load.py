# -*- coding: utf-8 -*-
import time
import comtypes.client as cc

mod = cc.GetModule(r'C:\SimInTech64\source\exe\mmain.tlb')
obj = cc.CreateObject('{ACE730D7-1712-4C70-87C8-7E4C55622E91}')
srv = obj.QueryInterface(mod.IMVTU_Server)

prj = srv.OpenProject(r'D:\it\little-programs\Mirea\26-27\векнер\практика 5\pwm.xprt')
print('prj', prj)
srv.ProjectStart(prj)
print('state:', srv.GetProjectStateFlag(prj))
srv.ProjectRun(prj)
for i in range(5):
    srv.ProcessAllMessages()
    time.sleep(0.2)
    print('t =', srv.GetProjectTime(prj), 'state:', srv.GetProjectStateFlag(prj))
srv.ProjectStop(prj)
srv.CloseProject(prj)
print('done')
