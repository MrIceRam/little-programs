# -*- coding: utf-8 -*-
"""Сканирование a5 вниз от 0.3: поиск границы устойчивости и структуры корней."""
import numpy as np

A0 = [0.3, 1.6, 1.9, 2.1, 2.4, 0.3]

def info(a5):
    a = A0.copy()
    a[5] = a5
    r = np.roots(a)
    maxre = max(z.real for z in r)
    nc = sum(1 for z in r if abs(z.imag) > 1e-9)
    nrhp = sum(1 for z in r if z.real > 0)
    return maxre, nc, nrhp, r

prev = None
for a5 in np.arange(0.30, -0.005, -0.005):
    maxre, nc, nrhp, r = info(a5)
    state = (nc, nrhp)
    if prev is None or state != prev:
        print(f'a5={a5:8.3f}  maxRe={maxre:+.5f}  complex={nc}  RHP={nrhp}')
        prev = state

# точная граница: maxRe = 0
from scipy.optimize import brentq
f = lambda x: info(x)[0]
a_lo, a_hi = None, None
xs = np.arange(0.30, 0.0, -0.001)
for i in range(len(xs)-1):
    f1, f2 = f(xs[i]), f(xs[i+1])
    if f1 == 0 or f1*f2 < 0:
        a_lo, a_hi = xs[i], xs[i+1]
        break
if a_lo is not None:
    crit = brentq(f, a_lo, a_hi, xtol=1e-9)
    print()
    print(f'Граница устойчивости: a5* = {crit:.6f}, maxRe = {f(crit):+.2e}')
    print('корни на границе:')
    for z in sorted(info(crit)[3], key=lambda v: v.real):
        print(f'  {z.real:+.5f} {z.imag:+.5f}j')

# примеры для трёх случаев
print()
for a5 in [0.3, 0.15, 0.05]:
    maxre, nc, nrhp, r = info(a5)
    print(f'a5={a5}: maxRe={maxre:+.5f} complex={nc} RHP={nrhp}')
    for z in sorted(r, key=lambda v: v.real):
        print(f'   {z.real:+.5f} {z.imag:+.5f}j')
