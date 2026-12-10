# -*- coding: utf-8 -*-
import os, time
import comtypes.client as cc

mod = cc.GetModule(r'C:\SimInTech64\source\exe\mmain.tlb')
obj = cc.CreateObject('{ACE730D7-1712-4C70-87C8-7E4C55622E91}')
srv = obj.QueryInterface(mod.IMVTU_Server)

prj = srv.OpenTemplate('Схема модели общего вида')
print('prj from template:', prj)

step = srv.CreateBlock(prj, 1, 0, 'Ступенька')
ws = srv.CreateBlock(prj, 1, 0, 'Передаточная функция общего вида')
srv.InitBlock(step)
srv.InitBlock(ws)
srv.SetBlockProp(step, 't', '[0]')
srv.SetBlockProp(step, 'y0', '[0]')
srv.SetBlockProp(step, 'y1', '[1]')
srv.SetBlockProp(ws, 'b', '[[13]]')
srv.SetBlockProp(ws, 'a', '[[0.3,2.4,2.1,1.9,1.6,0.3]]')

srv.ProjectStart(prj)
print('state:', srv.GetProjectStateFlag(prj), 't =', srv.GetProjectTime(prj))
srv.ProjectRun(prj)
for i in range(10):
    srv.ProcessAllMessages()
    time.sleep(0.2)
    t = srv.GetProjectTime(prj)
    print('t =', t, 'state:', srv.GetProjectStateFlag(prj))
    if t > 0:
        break

srv.ProjectStop(prj)
srv.CloseProject(prj)
print('done')
