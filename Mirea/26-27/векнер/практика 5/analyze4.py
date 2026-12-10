# -*- coding: utf-8 -*-
"""Проверка чтения B: a0+a1 p+a2 p^2+a3 p^3+a4 p^4+a5 p^5, варьируем свободный член a0."""
import numpy as np

# чтение B: D(p) = a0 + a1 p + a2 p^2 + a3 p^3 + a4 p^4 + a5 p^5
# вариант 13: a0=0.3 a1=1.6 a2=1.9 a3=2.1 a4=2.4 a5=0.3
# np.roots: от старшего -> [a5, a4, a3, a2, a1, a0]
B = [0.3, 2.4, 2.1, 1.9, 1.6, 0.3]

r = np.roots(B)
print('=== чтение B, базовые ===')
for z in sorted(r, key=lambda v: v.real):
    print(f'  {z.real:+.5f} {z.imag:+.5f}j')
print('устойчива:', all(z.real < 0 for z in r))

def info(a0):
    b = B.copy()
    b[5] = a0  # свободный член
    r = np.roots(b)
    return max(z.real for z in r), sum(1 for z in r if abs(z.imag) > 1e-9), sum(1 for z in r if z.real > 0), r

print()
print('=== скан a0 вверх ===')
prev = None
for a0 in np.arange(0.3, 60, 0.1):
    maxre, nc, nrhp, _ = info(a0)
    if prev is None or (nc, nrhp) != prev:
        print(f'a0={a0:7.1f}  maxRe={maxre:+.4f}  complex={nc}  RHP={nrhp}')
        prev = (nc, nrhp)

print()
print('=== скан a0 вниз ===')
prev = None
for a0 in np.arange(0.3, -0.01, -0.01):
    maxre, nc, nrhp, _ = info(a0)
    if prev is None or (nc, nrhp) != prev:
        print(f'a0={a0:7.3f}  maxRe={maxre:+.4f}  complex={nc}  RHP={nrhp}')
        prev = (nc, nrhp)
