# -*- coding: utf-8 -*-
"""Исследование влияния коэффициентов на устойчивость (вариант 13).
Полином: D(p) = 0.3 p^5 + 1.6 p^4 + 1.9 p^3 + 2.1 p^2 + 2.4 p + 0.3
"""
import numpy as np

A = [0.3, 1.6, 1.9, 2.1, 2.4, 0.3]  # a0..a5 (a0 старший)

def st(a):
    r = np.roots(a)
    maxre = max(z.real for z in r)
    nrhp = sum(1 for z in r if z.real > 0)
    nc = sum(1 for z in r if abs(z.imag) > 1e-9)
    return maxre, nrhp, nc, r

print('база:', st(A)[:3])
print()

# скан отрицательных значений a5
print('=== a5 отрицательные ===')
for a5 in [-0.1, -0.3, -0.5, -1, -2, -5]:
    b = A.copy(); b[5] = a5
    maxre, nrhp, nc, _ = st(b)
    print(f'a5={a5:6.1f} maxRe={maxre:+.4f} RHP={nrhp} complex={nc}')

print()
print('=== смена знака отдельных коэффициентов ===')
for i in range(6):
    b = A.copy(); b[i] = -b[i]
    maxre, nrhp, nc, _ = st(b)
    print(f'a{i} -> {-A[i]:+5.1f}   maxRe={maxre:+.4f} RHP={nrhp} complex={nc}')

print()
print('=== все комбинации знаков (64) - стабильные ===')
import itertools
stable = []
for signs in itertools.product([1, -1], repeat=6):
    b = [s * v for s, v in zip(signs, A)]
    maxre, nrhp, nc, _ = st(b)
    if nrhp == 0:
        stable.append((signs, maxre))
for signs, maxre in stable:
    print(signs, f'maxRe={maxre:+.4f}')
print('найдено стабильных:', len(stable))
