# -*- coding: utf-8 -*-
import comtypes.client as cc

mod = cc.GetModule(r'C:\SimInTech64\source\exe\mmain.tlb')
obj = cc.CreateObject('{ACE730D7-1712-4C70-87C8-7E4C55622E91}')
srv = obj.QueryInterface(mod.IMVTU_Server)

prj = srv.NewProject()
print('NewProject ->', prj)

candidates = ['Передаточная функция', 'Передаточная функция общего вида',
              'Ступенчатое воздействие', 'Временной график', 'Интегратор', 'Сумматор']
for cand in candidates:
    for layer in (1, 0):
        try:
            bid = srv.CreateBlock(prj, layer, 0, cand)
            print(repr(cand), 'layer', layer, '-> BlockId =', bid)
            if bid:
                break
        except Exception as e:
            print(repr(cand), 'layer', layer, '-> ERROR:', e)

srv.SaveProjectXML(prj, r'D:\it\little-programs\Mirea\26-27\векнер\практика 5\test_out.xprt')
print('saved')
srv.CloseProject(prj)
print('done')
