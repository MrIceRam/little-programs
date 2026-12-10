# -*- coding: utf-8 -*-
"""Тест прогона: открыть test_scheme.xprt, инициализировать, прогнать до 20с, снять выход Ws."""
import comtypes.client as cc

mod = cc.GetModule(r'C:\SimInTech64\source\exe\mmain.tlb')
obj = cc.CreateObject('{ACE730D7-1712-4C70-87C8-7E4C55622E91}')
srv = obj.QueryInterface(mod.IMVTU_Server)
try:
    srv.SetSilentMode(True)
except Exception:
    pass

prj = srv.OpenProject(r'D:\it\little-programs\Mirea\26-27\векнер\практика 5\test_scheme.xprt')
print('prj', prj)

srv.ProjectStart(prj)
print('started')

lst = srv.GetProjectSignalList(prj)
n = srv.GetListCount(lst)
print('signals count:', n)
names = []
for i in range(n):
    nm, cap, desc = srv.GetDataInfoFromList(lst, i)
    print(' ', repr(nm), '|', repr(cap))
    names.append(nm)

srv.ProjectStop(prj)
srv.CloseProject(prj)
print('done')
