# -*- coding: utf-8 -*-
import os, time
import comtypes.client as cc

BASE = r'D:\it\little-programs\Mirea\26-27\векнер\практика 5'
tmpl = os.path.join(BASE, 'scheme_tofile.xprt')

mod = cc.GetModule(r'C:\SimInTech64\source\exe\mmain.tlb')
obj = cc.CreateObject('{ACE730D7-1712-4C70-87C8-7E4C55622E91}')
srv = obj.QueryInterface(mod.IMVTU_Server)

outfile = os.path.join(BASE, 'test_data.dat')
if os.path.exists(outfile):
    os.remove(outfile)

prj = srv.OpenProject(tmpl)
srv.ProjectStart(prj)
print('state:', srv.GetProjectStateFlag(prj))
srv.ProjectRun(prj)
t0 = time.time()
last = -1
while time.time() - t0 < 60:
    srv.ProcessAllMessages()
    t = srv.GetProjectTime(prj)
    st = srv.GetProjectStateFlag(prj)
    if t != last:
        print('t =', t, 'state:', st)
        last = t
    if t >= 30 or st not in (1, 3):
        break
    time.sleep(0.05)
srv.ProjectStop(prj)
srv.CloseProject(prj)

if os.path.exists(outfile):
    lines = open(outfile).readlines()
    print('lines:', len(lines))
    print('head:', ''.join(lines[:3]))
    print('tail:', ''.join(lines[-3:]))
else:
    print('NO DATA FILE')
print('done')
