# -*- coding: utf-8 -*-
import time
import comtypes.client as cc

mod = cc.GetModule(r'C:\SimInTech64\source\exe\mmain.tlb')
obj = cc.CreateObject('{ACE730D7-1712-4C70-87C8-7E4C55622E91}')
srv = obj.QueryInterface(mod.IMVTU_Server)

def try_strategy(name, fn):
    prj = srv.NewProject()
    bid = fn(prj)
    srv.ProjectStart(prj)
    st = srv.GetProjectStateFlag(prj)
    print(name, '-> state:', st)
    srv.ProjectStop(prj)
    srv.CloseProject(prj)
    return st

def s1(prj):  # ничего не делать
    return srv.CreateBlock(prj, 1, 0, 'Ступенька')

def s2(prj):  # BlockAfterEdit
    b = srv.CreateBlock(prj, 1, 0, 'Ступенька')
    srv.BlockAfterEdit(b)
    return b

def s3(prj):  # InitBlock + BlockAfterEdit
    b = srv.CreateBlock(prj, 1, 0, 'Ступенька')
    srv.InitBlock(b)
    srv.BlockAfterEdit(b)
    return b

def s4(prj):  # RepaintEditor + ClearProjectActions
    b = srv.CreateBlock(prj, 1, 0, 'Ступенька')
    srv.RepaintEditor(prj)
    srv.ClearProjectActions(prj)
    return b

def s5(prj):  # layer 0
    return srv.CreateBlock(prj, 0, 0, 'Ступенька')

for name, fn in [('plain', s1), ('AfterEdit', s2), ('Init+AfterEdit', s3),
                 ('Repaint+Clear', s4), ('layer0', s5)]:
    try:
        try_strategy(name, fn)
    except Exception as e:
        print(name, 'ERROR', e)

print('done')
