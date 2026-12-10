# -*- coding: utf-8 -*-
import os
import comtypes.client as cc

BASE = r'D:\it\little-programs\Mirea\26-27\векнер\практика 5'

mod = cc.GetModule(r'C:\SimInTech64\source\exe\mmain.tlb')
obj = cc.CreateObject('{ACE730D7-1712-4C70-87C8-7E4C55622E91}')
srv = obj.QueryInterface(mod.IMVTU_Server)

demo = r'C:\SimInTech64\Demo\Автоматика и математика\Элементы ТАУ\Расчет частотных характеристик по передаточной функции\Расчет частотных характеристик по передаточной функции.prt'
prj = srv.OpenProject(demo)
srv.ProjectStart(prj)
lst = srv.GetProjectSignalList(prj)
n = srv.GetListCount(lst)
print('demo signals:', n)
for i in range(min(n, 40)):
    nm, cap, desc = srv.GetDataInfoFromList(lst, i)
    print(' ', nm, '|', cap)
srv.ProjectStop(prj)
srv.CloseProject(prj)
print('done')
