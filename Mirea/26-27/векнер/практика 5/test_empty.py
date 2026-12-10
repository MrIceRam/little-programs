# -*- coding: utf-8 -*-
import time
import comtypes.client as cc

mod = cc.GetModule(r'C:\SimInTech64\source\exe\mmain.tlb')
obj = cc.CreateObject('{ACE730D7-1712-4C70-87C8-7E4C55622E91}')
srv = obj.QueryInterface(mod.IMVTU_Server)

prj = srv.NewProject()
srv.ProjectStart(prj)
print('empty state:', srv.GetProjectStateFlag(prj))
srv.ProjectRun(prj)
for i in range(5):
    srv.ProcessAllMessages()
    time.sleep(0.2)
    print('t =', srv.GetProjectTime(prj), 'state:', srv.GetProjectStateFlag(prj))
srv.ProjectStop(prj)

# теперь добавим только ступеньку
step = srv.CreateBlock(prj, 1, 0, 'Ступенька')
srv.InitBlock(step)
srv.ProjectStart(prj)
print('with step state:', srv.GetProjectStateFlag(prj))
srv.ProjectRun(prj)
for i in range(5):
    srv.ProcessAllMessages()
    time.sleep(0.2)
    print('t =', srv.GetProjectTime(prj), 'state:', srv.GetProjectStateFlag(prj))
srv.ProjectStop(prj)
srv.CloseProject(prj)
print('done')
