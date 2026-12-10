# -*- coding: utf-8 -*-
"""Вариант: слой Автоматика на позиции 0, блоки Layer=0. Прогон."""
import re, os, time
import comtypes.client as cc

BASE = r'D:\it\little-programs\Mirea\26-27\векнер\практика 5'

pwm = open(os.path.join(BASE, 'pwm.xprt'), 'rb').read().decode('utf-8', 'replace')
i = pwm.find('<layers>')
j = pwm.find('</layers>') + len('</layers>')
blocks = []
pos = 0
src = pwm[i:j]
while True:
    s = src.find('<layer>', pos)
    if s < 0:
        break
    e = src.find('</layer>', s) + len('</layer>')
    blocks.append(src[s:e])
    pos = e
auto = [b for b in blocks if 'mbtylib.dll@layer' in b][0]
auto = re.sub(r'(<name>`endtime`</name>.*?<value>)`[^`]*`', r'\g<1>`30`', auto, flags=re.S)

mine = open(os.path.join(BASE, 'scheme_tofile.xprt'), encoding='utf-8').read()
i2 = mine.find('<layers>')
j2 = mine.find('</layers>') + len('</layers>')
null_layer_src = mine[i2:j2]
nl_start = null_layer_src.find('<layer>')
nl_end = null_layer_src.find('</layer>') + len('</layer>')
null_seg = null_layer_src[nl_start:nl_end]

# Автоматика первым
new_layers = '<layers>\n' + auto + '\n' + null_seg + '\n</layers>'
doc = mine[:i2] + new_layers + mine[j2:]

# в объектах поменять Layer 1 -> 0
out = []
pos = 0
while True:
    s = doc.find('<object>', pos)
    if s < 0:
        break
    e = doc.find('</object>', s) + len('</object>')
    seg = doc[s:e]
    pat = re.compile(r'(<name>`Layer`</name>\s*<caption>`Номер решателя`</caption>\s*<type>`1`</type>\s*<mode>`\d+`</mode>\s*<value>)`1`', re.S)
    new_seg, n = pat.subn(lambda m: m.group(1) + '`0`', seg)
    doc = doc.replace(seg, new_seg)
    pos = e

tmpl = os.path.join(BASE, 'scheme_run.xprt')
with open(tmpl, 'w', encoding='utf-8') as f:
    f.write(doc)
print('saved', tmpl)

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
while time.time() - t0 < 90:
    srv.ProcessAllMessages()
    t = srv.GetProjectTime(prj)
    st = srv.GetProjectStateFlag(prj)
    if t != last:
        print('t =', t, 'state:', st)
        last = t
    if t >= 29.99 or st not in (1, 3):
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
