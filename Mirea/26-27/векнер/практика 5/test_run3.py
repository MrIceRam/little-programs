# -*- coding: utf-8 -*-
import os, time
import comtypes.client as cc

mod = cc.GetModule(r'C:\SimInTech64\source\exe\mmain.tlb')
obj = cc.CreateObject('{ACE730D7-1712-4C70-87C8-7E4C55622E91}')
srv = obj.QueryInterface(mod.IMVTU_Server)

prj = srv.OpenProject(r'D:\it\little-programs\Mirea\26-27\векнер\практика 5\test_scheme2.xprt')
print('prj', prj)

outfile = r'D:\it\little-programs\Mirea\26-27\векнер\практика 5\test_data.dat'
if os.path.exists(outfile):
    os.remove(outfile)

srv.ProjectStart(prj)
print('state after start:', srv.GetProjectStateFlag(prj))

srv.ProjectRun(prj)
print('state after run:', srv.GetProjectStateFlag(prj), 't =', srv.GetProjectTime(prj))

r = srv.WaitForTime(prj, 10)
print('WaitForTime(10):', r, 't =', srv.GetProjectTime(prj), 'state:', srv.GetProjectStateFlag(prj))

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
