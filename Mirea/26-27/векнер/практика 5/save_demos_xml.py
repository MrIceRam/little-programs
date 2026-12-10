# -*- coding: utf-8 -*-
import os
import comtypes.client as cc

mod = cc.GetModule(r'C:\SimInTech64\source\exe\mmain.tlb')
obj = cc.CreateObject('{ACE730D7-1712-4C70-87C8-7E4C55622E91}')
srv = obj.QueryInterface(mod.IMVTU_Server)

out = r'D:\it\little-programs\Mirea\26-27\векнер\практика 5'
demos = [
    (r'C:\SimInTech64\Demo\Автоматика и математика\Гибридные системы\Ван-дер-Поль.prt', 'vdp.xprt'),
    (r'C:\SimInTech64\Demo\Автоматика и математика\Модуляция\Тесты систем с ШИМ\Модель следящего привода с ШИМ\Следящая система с ШИМ сигнала ошибки - референс.prt', 'pwm.xprt'),
    (r'C:\SimInTech64\Demo\Автоматика и математика\Синтез САУ\SimInTech\Пример3.prt', 'ex3.xprt'),
]
for src, name in demos:
    try:
        prj = srv.OpenProject(src)
        print(name, 'opened:', prj)
        srv.SaveProjectXML(prj, os.path.join(out, name))
        srv.CloseProject(prj)
        print(name, 'saved')
    except Exception as e:
        print(name, 'ERROR:', e)

print('done')
