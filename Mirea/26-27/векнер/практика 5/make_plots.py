# -*- coding: utf-8 -*-
"""Графики для отчёта ПР-5, вариант 13."""
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import os

BASE = r'D:\it\little-programs\Mirea\26-27\векнер\практика 5'
IMG = os.path.join(BASE, 'img')
os.makedirs(IMG, exist_ok=True)

A = [0.3, 1.6, 1.9, 2.1, 2.4, 0.3]

def load(name):
    d = np.loadtxt(os.path.join(BASE, name))
    return d[:, 0], d[:, 1]

def roots_a5(a5, a0=0.3):
    return np.roots([a0, 1.6, 1.9, 2.1, 2.4, a5])

def roots_full(a):
    return np.roots(a)

def draw_roots(ax, r, title):
    ax.axhline(0, color='k', lw=0.7)
    ax.axvline(0, color='k', lw=0.7)
    ax.axvspan(0, max(2.5, max(x.real for x in r) * 1.3), color='red', alpha=0.06)
    for x in r:
        c = 'red' if x.real > 1e-9 else ('green' if x.real < -1e-9 else 'blue')
        ax.plot(x.real, x.imag, 'x', color=c, ms=9, mew=2)
    ax.set_xlabel('Re p')
    ax.set_ylabel('Im p')
    ax.set_title(title, fontsize=10)
    ax.grid(True, ls=':', alpha=0.5)
    ax.set_aspect('equal', adjustable='datalim')

plt.rcParams.update({'font.size': 9, 'axes.titlesize': 10})

# ---------- 5.1: базовый переходный процесс ----------
t, y = load('chain_base.dat')
fig, axs = plt.subplots(1, 2, figsize=(10, 3.6))
axs[0].plot(t, y, 'b-', lw=0.8)
axs[0].set_title('Переходный процесс, базовая система (0–60 с)')
axs[0].set_xlabel('t, с'); axs[0].set_ylabel('y(t)')
axs[0].grid(True, ls=':', alpha=0.5)
m = t <= 15
axs[1].plot(t[m], y[m], 'b-', lw=0.9)
axs[1].set_title('Начальный участок (0–15 с)')
axs[1].set_xlabel('t, с'); axs[1].set_ylabel('y(t)')
axs[1].grid(True, ls=':', alpha=0.5)
fig.suptitle('Рис. 5.1.1. Переходный процесс системы (SimInTech): расходящиеся колебания', y=1.02, fontsize=11)
fig.tight_layout()
fig.savefig(os.path.join(IMG, 'fig511_base_step.png'), dpi=150, bbox_inches='tight')
plt.close(fig)

# ---------- 5.1: корни и переходные при вариации a5 ----------
cases = [
    ('a5 = 0.3 (база): комплексная пара в ППП', 0.3, 'chain_base.dat'),
    ('a5 = 1.0: пара в ППП + новая пара в ЛПП', 1.0, 'chain_a5_10.dat'),
    ('a5 = 0: корень в начале координат (граница)', 0.0, 'chain_a5_0.dat'),
    ('a5 = −0.3: ещё и действительный корень в ППП', -0.3, 'chain_a5_n03.dat'),
]
fig, axs = plt.subplots(2, 2, figsize=(9, 8))
for ax, (ttl, a5, _) in zip(axs.flat, cases):
    draw_roots(ax, roots_a5(a5), ttl)
fig.suptitle('Рис. 5.1.2. Корни характеристического уравнения на комплексной плоскости', y=1.0, fontsize=11)
fig.tight_layout()
fig.savefig(os.path.join(IMG, 'fig512_roots_a5.png'), dpi=150, bbox_inches='tight')
plt.close(fig)

fig, axs = plt.subplots(2, 2, figsize=(10, 7))
for ax, (ttl, a5, fn) in zip(axs.flat, cases):
    t, y = load(fn)
    m = t <= 40
    ax.plot(t[m], np.clip(y[m], -1500, 1500), 'b-', lw=0.8)
    ax.set_title(ttl, fontsize=9)
    ax.set_xlabel('t, с'); ax.set_ylabel('y(t)')
    ax.grid(True, ls=':', alpha=0.5)
fig.suptitle('Рис. 5.1.3. Переходные процессы при вариации свободного члена a5 (SimInTech)', y=1.0, fontsize=11)
fig.tight_layout()
fig.savefig(os.path.join(IMG, 'fig513_steps_a5.png'), dpi=150, bbox_inches='tight')
plt.close(fig)

# ---------- 5.1: границы и вывод пары в ЛПП ----------
bcases = [
    ('a5 = 0: граница апериодическая\n(корень p = 0)', 0.0, 'chain_a5_0.dat'),
    ('a5 = −1.1994: граница колебательная\n(пара ±1.32j, корень +0.349)', -1.1994, 'chain_a5_gr.dat'),
    ('a5 = −1.5: пара ушла в ЛПП,\nдействительный корень в ППП', -1.5, 'chain_a5_n15.dat'),
]
fig, axs = plt.subplots(2, 3, figsize=(12, 7))
tmax_b = [30, 17, 15]
for j, (ttl, a5, fn) in enumerate(bcases):
    draw_roots(axs[0, j], roots_a5(a5), ttl)
    t, y = load(fn)
    m = t <= tmax_b[j]
    axs[1, j].plot(t[m], y[m], 'b-', lw=0.9)
    axs[1, j].set_xlabel('t, с'); axs[1, j].set_ylabel('y(t)')
    axs[1, j].grid(True, ls=':', alpha=0.5)
axs[0, 0].set_ylabel('Im p')
fig.suptitle('Рис. 5.1.4. Вывод системы на границу устойчивости вариацией a5: корни и переходные процессы', y=1.0, fontsize=11)
fig.tight_layout()
fig.savefig(os.path.join(IMG, 'fig514_boundary.png'), dpi=150, bbox_inches='tight')
plt.close(fig)

# ---------- 5.1: смена знака a0 ----------
fig, axs = plt.subplots(1, 2, figsize=(10, 3.8))
draw_roots(axs[0], roots_full([-0.3, 1.6, 1.9, 2.1, 2.4, 0.3]),
           'a0 = −0.3: корень +6.50 в ППП')
t, y = load('chain_a0_neg.dat')
axs[1].plot(t, y, 'r-', lw=1.0)
axs[1].set_title('Переходный процесс при a0 = −0.3 (0–2 с)')
axs[1].set_xlabel('t, с'); axs[1].set_ylabel('y(t)')
axs[1].grid(True, ls=':', alpha=0.5)
fig.suptitle('Рис. 5.1.5. Изменение знака коэффициента a0: апериодический расходящийся процесс', y=1.02, fontsize=11)
fig.tight_layout()
fig.savefig(os.path.join(IMG, 'fig515_signs.png'), dpi=150, bbox_inches='tight')
plt.close(fig)

# ---------- 5.2: годографы Михайлова ----------
def mikh(a, w):
    a0, a1, a2, a3, a4, a5 = a
    return a1 * w**4 - a3 * w**2 + a5, a0 * w**5 - a2 * w**3 + a4 * w

w = np.linspace(0, 2.6, 4000)
mcases = [
    ('a5 = 0.3 (база, неустойчива)', A),
    ('a5 = 0 (граница: D(0) = 0)', [0.3, 1.6, 1.9, 2.1, 2.4, 0.0]),
    ('a5 = −1.1994 (граница: D(j1.32) = 0)', [0.3, 1.6, 1.9, 2.1, 2.4, -1.1994]),
    ('a5 = −0.5 (неустойчива)', [0.3, 1.6, 1.9, 2.1, 2.4, -0.5]),
]
fig, axs = plt.subplots(2, 2, figsize=(10, 9))
from mpl_toolkits.axes_grid1.inset_locator import inset_axes
for ax, (ttl, a) in zip(axs.flat, mcases):
    X, Y = mikh(a, w)
    ax.plot(X, Y, 'b-', lw=1.0)
    ax.plot(X[0], Y[0], 'go', ms=7, label='ω = 0')
    ax.plot(X[-1], Y[-1], 'rs', ms=7, label='ω = 2.6')
    ax.plot(0, 0, 'k+', ms=11, mew=2)
    ax.axhline(0, color='k', lw=0.6); ax.axvline(0, color='k', lw=0.6)
    ax.set_xlabel('X(ω) = Re D(jω)'); ax.set_ylabel('Y(ω) = Im D(jω)')
    ax.set_title(ttl, fontsize=10)
    ax.grid(True, ls=':', alpha=0.5)
    ax.legend(fontsize=8, loc='upper left')
    # врезка: начало годографа
    axin = inset_axes(ax, width='52%', height='52%', loc='lower right', borderpad=2.2)
    wz = np.linspace(0, 1.75, 2000)
    Xz, Yz = mikh(a, wz)
    axin.plot(Xz, Yz, 'b-', lw=1.1)
    axin.plot(Xz[0], Yz[0], 'go', ms=6)
    axin.plot(0, 0, 'k+', ms=10, mew=2)
    for w0 in [0.5, 1.0, 1.32, 1.6]:
        x0, y0 = mikh(a, np.array([w0]))
        axin.annotate('ω=%g' % w0, (x0[0], y0[0]), textcoords='offset points',
                      xytext=(4, 4), fontsize=7, color='dimgray')
    axin.axhline(0, color='k', lw=0.5); axin.axvline(0, color='k', lw=0.5)
    axin.set_title('начало годографа', fontsize=8)
    axin.tick_params(labelsize=7)
    axin.grid(True, ls=':', alpha=0.4)
fig.suptitle('Рис. 5.2.1. Годографы Михайлова D(jω) = X(ω) + jY(ω)', y=1.0, fontsize=11)
fig.tight_layout()
fig.savefig(os.path.join(IMG, 'fig521_mikhailov.png'), dpi=150, bbox_inches='tight')
plt.close(fig)

# ---------- 5.2: переходные процессы для трёх случаев Михайлова ----------
fig, ax = plt.subplots(figsize=(9, 4.2))
for fn, lbl, c, tm in [('chain_base.dat', 'a5 = 0.3 (база, неустойчива)', 'b', 35),
                       ('chain_a5_0.dat', 'a5 = 0 (граница)', 'g', 35),
                       ('chain_a5_n05.dat', 'a5 = −0.5 (неустойчива)', 'r', 19.5)]:
    t, y = load(fn)
    m = t <= tm
    ax.plot(t[m], y[m], c + '-', lw=0.9, label=lbl)
ax.set_xlabel('t, с'); ax.set_ylabel('y(t)')
ax.set_title('Рис. 5.2.2. Переходные процессы для случаев, исследованных по Михайлову (SimInTech)')
ax.grid(True, ls=':', alpha=0.5)
ax.legend()
fig.tight_layout()
fig.savefig(os.path.join(IMG, 'fig522_steps.png'), dpi=150, bbox_inches='tight')
plt.close(fig)

print('saved:', sorted(os.listdir(IMG)))
