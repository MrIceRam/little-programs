# -*- coding: utf-8 -*-
"""Бисекция с родными блоками: что ломает init в pwm host."""
import re, sys
sys.path.insert(0, r'D:\it\little-programs\Mirea\26-27\векнер\практика 5')
import build_final as BF

BASE = BF.BASE
ex3 = open(BASE + r'\ex3.xprt', 'rb').read().decode('utf-8', 'replace')
eobjs, _ = BF.page_objects(ex3)
frags = {}
for sp in eobjs:
    m = re.search(r'<name>`([^`]*)`</name>', ex3[sp[0]:sp[0]+300])
    if m and m.group(1) in ('k6', 'Ws5'):
        frags[m.group(1)] = ex3[sp[0]:sp[1]]

pwm = open(BASE + r'\pwm.xprt', 'rb').read().decode('utf-8', 'replace')
pobjs, last_end = BF.page_objects(pwm)

variants = {
    'g1_k6':  [frags['k6']],
    'g2_ws':  [frags['Ws5']],
    'g3_both': [frags['k6'], frags['Ws5']],
}
import xml.parsers.expat as expat
for nm, parts in variants.items():
    addition = '\n'.join(p.rstrip() for p in parts) + '\n  '
    doc = pwm[:last_end] + addition + pwm[last_end:]
    open(BASE + '\\' + nm + '.xprt', 'w', encoding='utf-8', newline='').write(doc)
    p = expat.ParserCreate()
    p.Parse(doc.encode('utf-8'), True)
print('built')

import comtypes.client as cc
mod = cc.GetModule(r'C:\SimInTech64\source\exe\mmain.tlb')
srv = cc.CreateObject('{ACE730D7-1712-4C70-87C8-7E4C55622E91}').QueryInterface(mod.IMVTU_Server)
for nm in variants:
    try:
        prj = srv.OpenProject(BASE + '\\' + nm + '.xprt')
        srv.ProjectStart(prj)
        print(nm, 'init =', srv.GetProjectStateFlag(prj))
        srv.ProjectStop(prj); srv.CloseProject(prj)
    except Exception as e:
        print(nm, 'EXC', str(e)[:100])
