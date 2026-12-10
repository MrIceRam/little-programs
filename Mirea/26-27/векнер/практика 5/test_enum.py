# -*- coding: utf-8 -*-
import os, time
import comtypes.client as cc

mod = cc.GetModule(r'C:\SimInTech64\source\exe\mmain.tlb')
obj = cc.CreateObject('{ACE730D7-1712-4C70-87C8-7E4C55622E91}')
srv = obj.QueryInterface(mod.IMVTU_Server)

demo = r'C:\SimInTech64\Demo\Автоматика и математика\Синтез САУ\SimInTech\Пример3.prt'
prj = srv.OpenProject(demo)
print('prj', prj)

n = srv.GetPageObjectCount(prj)
print('objects on page:', n)
for i in range(n):
    bid = srv.GetPageBlockId(prj, i)
    print(i, bid)

srv.CloseProject(prj)
print('done')
