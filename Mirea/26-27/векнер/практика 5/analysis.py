# -*- coding: utf-8 -*-
"""Расчёты для отчёта: корни, Гурвиц, Михайлов. Результаты -> analysis_results.txt"""
import numpy as np
import itertools, json

A = [0.3, 1.6, 1.9, 2.1, 2.4, 0.3]  # a0..a5 вариант 13
out = []

def roots_of(a):
    return np.roots(a)

def fmt_roots(r):
    r = sorted(r, key=lambda x: (x.real, x.imag))
    s = []
    for x in r:
        if abs(x.imag) < 1e-9:
            s.append('%.4f' % x.real)
        else:
            s.append('%.4f %s %.4fj' % (x.real, '+' if x.imag >= 0 else '-', abs(x.imag)))
    return s

def hurwitz(a):
    """Определители Гурвица Δ1..Δ5 для a0..a5."""
    a0, a1, a2, a3, a4, a5 = a
    M = np.array([
        [a1, a3, a5, 0, 0],
        [a0, a2, a4, 0, 0],
        [0, a1, a3, a5, 0],
        [0, a0, a2, a4, 0],
        [0, 0, a1, a3, a5],
    ])
    return [float(np.linalg.det(M[:k, :k])) for k in range(1, 6)]

def mikhailov(a, w):
    a0, a1, a2, a3, a4, a5 = a
    X = a1 * w**4 - a3 * w**2 + a5
    Y = a0 * w**5 - a2 * w**3 + a4 * w
    return X, Y

# --- базовая система ---
r = roots_of(A)
out.append('БАЗОВАЯ СИСТЕМА a = %s' % A)
out.append('Корни:')
for s in fmt_roots(r):
    out.append('  ' + s)
n_rhp = sum(1 for x in r if x.real > 1e-9)
out.append('Корней в ППП: %d из 5 -> система НЕУСТОЙЧИВА' % n_rhp)
out.append('')

# --- Гурвиц для базовой ---
d = hurwitz(A)
out.append('ГУРВИЦ (база):')
for i, x in enumerate(d, 1):
    out.append('  Δ%d = %.4f  %s' % (i, x, '>0' if x > 0 else '<0'))
out.append('  Δ2 = a1*a2 - a0*a3 = %.4f' % (A[1]*A[2] - A[0]*A[3]))
out.append('')

# --- вариация a5 ---
out.append('ВАРИАЦИЯ a5:')
for a5 in [1.0, 0.3, 0.0, -0.3, -0.5]:
    a = A[:-1] + [a5]
    r = roots_of(a)
    n_rhp = sum(1 for x in r if x.real > 1e-9)
    n_zero = sum(1 for x in r if abs(x.real) <= 1e-9)
    n_cplx = sum(1 for x in r if abs(x.imag) > 1e-9)
    out.append('  a5=%.1f: ППП=%d, на мнимой оси=%d, комплексных=%d, max Re=%.4f'
               % (a5, n_rhp, n_zero, n_cplx, max(x.real for x in r)))
    for s in fmt_roots(r):
        out.append('      ' + s)
out.append('')

# --- Михайлов точки ---
out.append('МИХАЙЛОВ (база): X(w)=a1 w^4 - a3 w^2 + a5;  Y(w)=a0 w^5 - a2 w^3 + a4 w')
for a5 in [0.3, 0.0, -0.5]:
    a = A[:-1] + [a5]
    X0, Y0 = mikhailov(a, 0.0)
    out.append('  a5=%.1f: D(0)=(%.2f, %.2f)' % (a5, X0, Y0))
out.append('')

# --- смена знаков: все 64 комбинации ---
out.append('СМЕНА ЗНАКОВ КОЭФФИЦИЕНТОВ (перебор всех 2^6=64):')
stable = []
for signs in itertools.product([1, -1], repeat=6):
    a = [s * x for s, x in zip(signs, A)]
    if a[0] <= 0:
        continue  # нормировка: a0 должен быть >0 для устойчивости (необх. условие)
    r = roots_of(a)
    if all(x.real < -1e-12 for x in r):
        stable.append(a)
out.append('  устойчивых комбинаций (с a0>0): %d' % len(stable))
# отдельно: есть ли вообще хоть одна (с любым a0)
stable_any = []
for signs in itertools.product([1, -1], repeat=6):
    a = [s * x for s, x in zip(signs, A)]
    r = roots_of(a)
    if all(x.real < -1e-12 for x in r):
        stable_any.append(a)
out.append('  устойчивых комбинаций вообще (любой знак a0): %d' % len(stable_any))
# необходимое условие: все коэффициенты одного знака
out.append('  необходимое условие (все ai>0) выполняется для базы, но достаточное — нет.')
out.append('')

# --- a0 отрицательный ---
a = [-0.3, 1.6, 1.9, 2.1, 2.4, 0.3]
r = roots_of(a)
out.append('СМЕНА ЗНАКА a0 -> -0.3:')
for s in fmt_roots(r):
    out.append('  ' + s)
out.append('  max Re = %.4f -> быстрый апериодический разгон' % max(x.real for x in r))

txt = '\n'.join(out)
open(r'D:\it\little-programs\Mirea\26-27\векнер\практика 5\analysis_results.txt', 'w', encoding='utf-8').write(txt)
print(txt)
