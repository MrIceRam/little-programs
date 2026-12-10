# -*- coding: utf-8 -*-
import re, os, time
import comtypes.client as cc

BASE = r'D:\it\little-programs\Mirea\26-27\векнер\практика 5'

pwm = open(os.path.join(BASE, 'pwm.xprt'), 'rb').read().decode('utf-8', 'replace')
i = pwm.find('<layers>')
j = pwm.find('</layers>') + len('</layers>')
layers_pwm = pwm[i:j]
print('pwm layers count:', layers_pwm.count('<layer>'))

mine = open(os.path.join(BASE, 'scheme_tofile.xprt'), encoding='utf-8').read()
i2 = mine.find('<layers>')
j2 = mine.find('</layers>') + len('</layers>')
# берём слой Автоматика: найдём <layer> содержащий mbtylib.dll@layer
lstart = layers_pwm.find('<layer>')
# соберём только слой с pluginname mbtylib.dll@layer
blocks = []
pos = 0
while True:
    s = layers_pwm.find('<layer>', pos)
    if s < 0:
        break
    e = layers_pwm.find('</layer>', s) + len('</layer>')
    seg = layers_pwm[s:e]
    blocks.append(seg)
    pos = e
auto = [b for b in blocks if 'mbtylib.dll@layer' in b]
print('auto layers found:', len(auto))
assert auto
new_layers = '<layers>\n' + '\n'.join(auto) + '\n</layers>'
# endtime -> 30
new_layers = re.sub(r'(<name>`endtime`</name>.*?<value>)`[^`]*`', r'\g<1>`30`', new_layers, flags=re.S)
mine2 = mine[:i2] + new_layers + mine[j2:]
tmpl = os.path.join(BASE, 'scheme_run.xprt')
with open(tmpl, 'w', encoding='utf-8') as f:
    f.write(mine2)
print('saved', tmpl, len(mine2))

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
