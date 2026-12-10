# -*- coding: utf-8 -*-
import comtypes.client as cc

mod = cc.GetModule(r'C:\SimInTech64\source\exe\mmain.tlb')
obj = cc.CreateObject('{ACE730D7-1712-4C70-87C8-7E4C55622E91}')
srv = obj.QueryInterface(mod.IMVTU_Server)

def test(name, cls, props=None):
    prj = srv.NewProject()
    bid = srv.CreateBlock(prj, 1, 0, cls)
    results = {}
    if props:
        for pn, pv in props.items():
            try:
                r = srv.SetBlockProp(bid, pn, pv)
                results[pn] = r
            except Exception as e:
                results[pn] = f'ERR {e}'
    srv.ProjectStart(prj)
    st = srv.GetProjectStateFlag(prj)
    print(f'{name:30s} state={st}   props={results}')
    srv.ProjectStop(prj)
    srv.CloseProject(prj)

test('Ws alone (no props)', 'Передаточная функция общего вида')
test('Ws + a/b', 'Передаточная функция общего вида',
     {'b': '[[13]]', 'a': '[[0.3,2.4,2.1,1.9,1.6,0.3]]'})
test('Step + t/y0/y1', 'Ступенька', {'t': '[0]', 'y0': '[0]', 'y1': '[1]'})
test('Const + value', 'Константа', {'value': '[1]', 'Value': '[1]'})
print('done')
