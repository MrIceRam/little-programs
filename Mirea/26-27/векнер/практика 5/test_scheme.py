# -*- coding: utf-8 -*-
"""Тест: создать схему Ступенька -> Ws -> Временной график, прогнать, снять данные."""
import comtypes.client as cc

mod = cc.GetModule(r'C:\SimInTech64\source\exe\mmain.tlb')
obj = cc.CreateObject('{ACE730D7-1712-4C70-87C8-7E4C55622E91}')
srv = obj.QueryInterface(mod.IMVTU_Server)
try:
    srv.SetSilentMode(True)
except Exception as e:
    print('silent:', e)

prj = srv.NewProject()
print('prj', prj)

step = srv.CreateBlock(prj, 1, 0, 'Ступенька')
ws = srv.CreateBlock(prj, 1, 0, 'Передаточная функция общего вида')
gr = srv.CreateBlock(prj, 1, 0, 'Временной график')
print('blocks:', step, ws, gr)

srv.SetBlockPosition(step, 100, 100, 60, 40, 0)
srv.SetBlockPosition(ws, 250, 100, 90, 50, 0)
srv.SetBlockPosition(gr, 450, 80, 300, 180, 0)

r = srv.SetBlockProp(ws, 'b', '[[13]]')
print('set b', r)
r = srv.SetBlockProp(ws, 'a', '[[0.3,2.4,2.1,1.9,1.6,0.3]]')
print('set a', r)

p1 = srv.GetOutPort(step, 0)
p2 = srv.GetInPort(ws, 0)
p3 = srv.GetOutPort(ws, 0)
p4 = srv.GetInPort(gr, 0)
print('ports:', p1, p2, p3, p4)

w1 = srv.CreateWire(prj, 1, 0, 0, 0, p1, p2, 2)
w2 = srv.CreateWire(prj, 1, 0, 0, 0, p3, p4, 2)
print('wires:', w1, w2)

# список сигналов
lst = srv.GetProjectSignalList(prj)
n = srv.GetListCount(lst)
print('signals count:', n)
for i in range(n):
    nm, cap, desc = srv.GetDataInfoFromList(lst, i)
    print(' ', nm, '|', cap)

srv.SaveProjectXML(prj, r'D:\it\little-programs\Mirea\26-27\векнер\практика 5\test_scheme.xprt')
srv.CloseProject(prj)
print('done')
