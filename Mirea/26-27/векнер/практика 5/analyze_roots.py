# -*- coding: utf-8 -*-
"""Анализ корней характеристического уравнения варианта 13 и подбор случаев."""
import numpy as np

# вариант 13: a0..a5 для 0.3p^5 + 1.6p^4 + 1.9p^3 + 2.1p^2 + 2.4p + 0.3
A0 = [0.3, 1.6, 1.9, 2.1, 2.4, 0.3]  # [a0,a1,a2,a3,a4,a5], a0 - старший, a5 - свободный

def roots_of(a):
    # numpy принимает коэффициенты от старшей степени: a0 p^5 + a1 p^4 + ...
    return np.roots(a)

print('=== Базовые коэффициенты ===')
r = roots_of(A0)
for z in sorted(r, key=lambda x: x.real):
    print(f'  {z.real:+.4f} {z.imag:+.4f}j')
print('устойчивость:', 'ДА' if all(z.real < 0 for z in r) else 'НЕТ')

# сканирование свободного члена a5: от базового вверх
print()
print('=== Сканирование a5 ===')
prev = None
for a5 in np.arange(0.3, 30.0, 0.05):
    a = A0.copy()
    a[5] = a5
    r = roots_of(a)
    maxre = max(z.real for z in r)
    n_complex = sum(1 for z in r if abs(z.imag) > 1e-9)
    n_rhp = sum(1 for z in r if z.real > 0)
    if prev is None or (n_complex, n_rhp) != prev:
        print(f'a5={a5:7.2f}  maxRe={maxre:+.4f}  complex={n_complex}  RHP={n_rhp}')
        prev = (n_complex, n_rhp)
    if n_rhp >= 2 and a5 > 3:
        break
