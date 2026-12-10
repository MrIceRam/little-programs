# -*- coding: utf-8 -*-
"""Полный тест: схема + запись в файл + прогон."""
import os
import comtypes.client as cc

mod = cc.GetModule(r'C:\SimInTech64\source\exe\mmain.tlb')
obj = cc.CreateObject('{ACE730D7-1712-4C70-87C8-7E4C55622E91}')
srv = obj.QueryInterface(mod.IMVTU_Server)
try:
    srv.SetSilentMode(True)
except Exception:
    pass

prj = srv.NewProject()
print('prj', prj)

step = srv.CreateBlock(prj, 1, 0, 'Ступенька')
ws = srv.CreateBlock(prj, 1, 0, 'Передаточная функция общего вида')
gr = srv.CreateBlock(prj, 1, 0, 'Временной график')
fw = srv.CreateBlock(prj, 1, 0, 'В файл')
print('blocks:', step, ws, gr, fw)

srv.SetBlockPosition(step, 100, 100, 60, 40, 0)
srv.SetBlockPosition(ws, 250, 100, 110, 50, 0)
srv.SetBlockPosition(gr, 480, 60, 320, 200, 0)
srv.SetBlockPosition(fw, 480, 300, 90, 50, 0)

srv.SetBlockProp(step, 't', '[0]')
srv.SetBlockProp(step, 'y0', '[0]')
srv.SetBlockProp(step, 'y1', '[1]')
srv.SetBlockProp(ws, 'b', '[[13]]')
srv.SetBlockProp(ws, 'a', '[[0.3,2.4,2.1,1.9,1.6,0.3]]')

outfile = r'D:\it\little-programs\Mirea\26-27\векнер\практика 5\test_data.dat'
if os.path.exists(outfile):
    os.remove(outfile)
srv.SetBlockProp(fw, 'filename', outfile)
srv.SetBlockProp(fw, 'step', '[0.01]')

p1 = srv.GetOutPort(step, 0)
p2 = srv.GetInPort(ws, 0)
p3 = srv.GetOutPort(ws, 0)
p4 = srv.GetInPort(gr, 0)
p5 = srv.GetInPort(fw, 0)
print('ports:', p1, p2, p3, p4, p5)

w1 = srv.CreateWire(prj, 1, 0, 0, 0, p1, p2, 2)
w2 = srv.CreateWire(prj, 1, 0, 0, 0, p3, p4, 2)
w3 = srv.CreateWire(prj, 1, 0, 0, 0, p3, p5, 2)
print('wires:', w1, w2, w3)

# параметры решателя
for sig in ('tmax', 'hmin', 'hmax', 'startstep', 'intmet'):
    try:
        desc = srv.FindSignalData(sig, prj)
        print('found signal', sig, '->', desc)
    except Exception as e:
        print('signal', sig, 'not found:', e)

res = srv.RunTo(prj, 30)
print('RunTo result:', res, 'time:', srv.GetProjectTime(prj))

srv.SaveProjectXML(prj, r'D:\it\little-programs\Mirea\26-27\векнер\практика 5\test_scheme2.xprt')
srv.ProjectStop(prj)
srv.CloseProject(prj)
print('done')

if os.path.exists(outfile):
    with open(outfile) as f:
        lines = f.readlines()
    print('data lines:', len(lines))
    print('head:', ''.join(lines[:5]))
    print('tail:', ''.join(lines[-3:]))
else:
    print('NO DATA FILE')
