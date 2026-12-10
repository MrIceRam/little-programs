# -*- coding: utf-8 -*-
import comtypes.client as cc

mod = cc.GetModule(r'C:\SimInTech64\source\exe\mmain.tlb')
obj = cc.CreateObject('{ACE730D7-1712-4C70-87C8-7E4C55622E91}')
srv = obj.QueryInterface(mod.IMVTU_Server)

blocks = ['Ступенька', 'Константа', 'Часы', 'Временной график', 'В файл',
          'Передаточная функция общего вида', 'Интегратор', 'Сумматор',
          'Кусочно-постоянная', 'Синус']

for cls in blocks:
    prj = srv.NewProject()
    try:
        bid = srv.CreateBlock(prj, 1, 0, cls)
        srv.ProjectStart(prj)
        st = srv.GetProjectStateFlag(prj)
        print(f'{cls:45s} BlockId={bid} state={st}')
        srv.ProjectStop(prj)
    except Exception as e:
        print(f'{cls:45s} ERROR {e}')
    srv.CloseProject(prj)

print('done')
