# -*- coding: utf-8 -*-
import os, time
import comtypes.client as cc

BASE = r'D:\it\little-programs\Mirea\26-27\векнер\практика 5'

mod = cc.GetModule(r'C:\SimInTech64\source\exe\mmain.tlb')
obj = cc.CreateObject('{ACE730D7-1712-4C70-87C8-7E4C55622E91}')
srv = obj.QueryInterface(mod.IMVTU_Server)

prj = srv.OpenProject(os.path.join(BASE, 'scheme_tofile.xprt'))
for sig in ('tmax', 'hmin', 'hmax', 'startstep', 'intmet'):
    try:
        desc = srv.FindSignalData(sig, prj)
        v = srv.ReadAsFloat(desc)
        print(sig, '=', v)
    except Exception as e:
        print(sig, 'ERR', e)

# попробуем задать tmax=30
try:
    desc = srv.FindSignalData('tmax', prj)
    srv.WriteAsFloat(desc, 30.0)
    v = srv.ReadAsFloat(desc)
    print('tmax set ->', v)
except Exception as e:
    print('write ERR', e)

srv.CloseProject(prj)
print('done')
