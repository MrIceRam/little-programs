# -*- coding: utf-8 -*-
"""Схема модели SimInTech (каноническая форма) для отчёта."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, FancyArrowPatch
import os

BASE = r'D:\it\little-programs\Mirea\26-27\векнер\практика 5'
IMG = os.path.join(BASE, 'img')

fig, ax = plt.subplots(figsize=(11.5, 4.6))
ax.set_xlim(0, 115)
ax.set_ylim(-38, 14)
ax.axis('off')

def block(x, y, w, h, text, fs=10):
    ax.add_patch(Rectangle((x, y), w, h, fill=False, lw=1.4))
    ax.text(x + w/2, y + h/2, text, ha='center', va='center', fontsize=fs)

def arrow(x1, y1, x2, y2, text='', dy=1.6):
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle='-|>',
                                 mutation_scale=13, lw=1.2, color='k'))
    if text:
        ax.text((x1+x2)/2, max(y1, y2)+dy, text, ha='center', fontsize=9)

Y = 0  # ось прямого хода
# вход
ax.text(2, Y+2.2, 'u(t) = 1(t)', fontsize=10)
arrow(2, Y, 12, Y)
# сумматор
ax.add_patch(Circle((16, Y), 4, fill=False, lw=1.4))
ax.plot([12.8, 19.2], [Y, Y], 'k-', lw=1)
ax.plot([16, 16], [Y-3.2, Y+3.2], 'k-', lw=1)
ax.text(13.6, Y+5.2, '+', fontsize=11)
# 1/a0
arrow(20, Y, 26, Y)
block(26, Y-4, 10, 8, '1/a₀', 10)
arrow(36, Y, 42, Y)
# интеграторы
xs = [42, 54, 66, 78, 90]
for i, x in enumerate(xs):
    block(x, Y-4, 10, 8, '∫', 13)
    if i < 4:
        arrow(x+10, Y, x+12, Y)
arrow(100, Y, 108, Y)
ax.text(109.5, Y+0.5, 'y(t)', fontsize=10)
ax.text(102, Y+2.2, 's₁ = y', fontsize=8.5)

# подписи состояний
labels = ['s₅', 's₄', 's₃', 's₂', 's₁']
for x, lb in zip(xs, labels):
    ax.text(x+5, Y+5.4, lb, ha='center', fontsize=8.5, color='dimgray')

# обратные связи: от выходов интеграторов вниз и в сумматор
gains = ['−a₁/a₀', '−a₂/a₀', '−a₃/a₀', '−a₄/a₀', '−a₅/a₀']
tapx = [x+5 for x in xs]
yb = -14
for tx, g in zip(tapx, gains):
    ax.plot([tx, tx], [Y-4, yb], 'k-', lw=1.0)
    ax.plot(tx, Y-4, 'k.', ms=3)
    block(tx-4.5, yb-6, 9, 5.4, g, 8)
    ax.plot([tx, tx], [yb-6, -26], 'k-', lw=1.0)
# общая шина обратной связи в сумматор
ax.plot([16, tapx[-1]], [-26, -26], 'k-', lw=1.0)
ax.plot([16, 16], [-26, Y-4], 'k-', lw=1.0)
ax.add_patch(FancyArrowPatch((16, -10), (16, Y-4), arrowstyle='-|>',
                             mutation_scale=13, lw=1.2, color='k'))
ax.text(17.2, -8, '−', fontsize=11)
# стрелки вниз от сумматоров весов — заменим: входы взвешиваются и складываются в Sum
ax.text(60, -31.5, 'Взвешенная сумма обратных связей подаётся на вход сумматора',
        ha='center', fontsize=8, color='dimgray')

ax.set_title('Структурная схема модели в SimInTech: W(p) = 13 / (a₀p⁵ + a₁p⁴ + a₂p³ + a₃p² + a₄p + a₅)\n'
             '(каноническая форма: цепочка из 5 интеграторов с взвешенными обратными связями)', fontsize=10)
fig.tight_layout()
fig.savefig(os.path.join(IMG, 'fig_scheme.png'), dpi=150, bbox_inches='tight')
print('saved fig_scheme.png')
