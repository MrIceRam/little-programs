# -*- coding: utf-8 -*-
"""Прогон всех случаев задания 5.1/5.2 в SimInTech."""
import os, subprocess, sys, time

BASE = r'D:\it\little-programs\Mirea\26-27\векнер\практика 5'
PY = sys.executable
env = dict(os.environ, PYTHONUTF8='1')

CASES = [
    # name, a0, a1, a2, a3, a4, a5, endtime
    ('base',   0.3, 1.6, 1.9, 2.1, 2.4, 0.3, 60),   # базовая (неустойчива)
    ('a5_10',  0.3, 1.6, 1.9, 2.1, 2.4, 1.0, 60),   # a5=1.0: ещё мнимые корни в ППП
    ('a5_0',   0.3, 1.6, 1.9, 2.1, 2.4, 0.0, 60),   # a5=0: граница (корень в начале координат)
    ('a5_n03', 0.3, 1.6, 1.9, 2.1, 2.4, -0.3, 60),  # a5<0: 3 корня в ППП
    ('a5_n05', 0.3, 1.6, 1.9, 2.1, 2.4, -0.5, 60),  # для Михайлова: глубокая неустойчивость
    ('a0_neg', -0.3, 1.6, 1.9, 2.1, 2.4, 0.3, 2),   # смена знака a0: апериодический разгон
]

for name, a0, a1, a2, a3, a4, a5, et in CASES:
    xprt = 'chain_%s.xprt' % name
    dat = 'chain_%s.dat' % name
    if os.path.exists(os.path.join(BASE, dat)):
        print(name, 'already done, skip')
        continue
    r = subprocess.run([PY, 'build_chain.py', xprt, dat, str(et),
                        str(a0), str(a1), str(a2), str(a3), str(a4), str(a5)],
                       cwd=BASE, env=env, capture_output=True, text=True)
    print(r.stdout.strip() or r.stderr[-300:])
    r = subprocess.run([PY, 'run_host.py', xprt, dat], cwd=BASE, env=env,
                       capture_output=True, text=True, timeout=600)
    tail = (r.stdout.strip().splitlines() or [''])[-4:]
    print(name, '|', ' | '.join(t.strip() for t in tail[:2]))
    # прибить возможные зависшие mmain
    subprocess.run(['taskkill', '//F', '//IM', 'mmain.exe'], capture_output=True)
print('ALL DONE')
