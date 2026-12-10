# -*- coding: utf-8 -*-
import os, time
import comtypes.client as cc

mod = cc.GetModule(r'C:\SimInTech64\source\exe\mmain.tlb')
obj = cc.CreateObject('{ACE730D7-1712-4C70-87C8-7E4C55622E91}')
srv = obj.QueryInterface(mod.IMVTU_Server)

demo = r'C:\SimInTech64\Demo\Автоматика и математика\Элементы ТАУ\Расчет частотных характеристик по передаточной функции\Расчет частотных характеристик по передаточной функции.prt'
prj = srv.OpenProject(demo)
print('prj', prj)

srv.ProjectStart(prj)
print('state:', srv.GetProjectStateFlag(prj), 't =', srv.GetProjectTime(prj))

srv.ProjectRun(prj)
for i in range(10):
    srv.ProcessAllMessages()
    time.sleep(0.2)
    print('t =', srv.GetProjectTime(prj), 'state:', srv.GetProjectStateFlag(prj))
    if srv.GetProjectTime(prj) > 0:
        break

srv.ProjectStop(prj)
srv.CloseProject(prj)
print('done')
