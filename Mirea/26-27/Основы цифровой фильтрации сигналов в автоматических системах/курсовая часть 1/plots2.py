# -*- coding: utf-8 -*-
"""Компактные графики: обе кривые на одних осях (вариант 19, схема 1)."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from scipy import signal

plt.rcParams['font.family'] = 'DejaVu Sans'
plt.rcParams['font.size'] = 10

R1, R2 = 900.0, 4900.0
C1, C2 = 1.59e-6, 0.36e-6
a2 = R1 * R2 * C1 * C2
a1 = R1 * C1 + (R1 + R2) * C2
sys_tf = signal.TransferFunction([1.0], [a2, a1, 1.0])
p1, p2 = sys_tf.poles[1], sys_tf.poles[0]
K = 1.0 / a2 / (p1 - p2)

w = np.logspace(0, 5, 2000)
A_an = 1.0 / np.sqrt((1 - a2 * w**2)**2 + (a1 * w)**2)
phi_an = -np.degrees(np.arctan2(a1 * w, 1 - a2 * w**2))
w_out, mag_db, phase = signal.bode(sys_tf, w)
mag = 10.0 ** (mag_db / 20.0)

t = np.linspace(0, 0.012, 2000)
h_an = K * (np.exp(p1 * t) - np.exp(p2 * t))
t_sys, h_sys = signal.impulse(sys_tf, T=t)

FIG = (5.6, 2.5)

# АЧХ
fig, ax = plt.subplots(figsize=FIG, dpi=200)
ax.semilogx(w, A_an, 'b-', lw=2, label='аналитически')
ax.semilogx(w_out, mag, 'r--', lw=1.5, label='bode')
ax.set_xlabel('ω, рад/с'); ax.set_ylabel('A(ω)')
ax.set_xlim(1, 1e5); ax.set_ylim(0, 1.1)
ax.legend(loc='upper right', fontsize=9)
ax.grid(True, which='both', ls=':', alpha=0.6)
plt.tight_layout(); plt.savefig('img/achh2.png', bbox_inches='tight', facecolor='white'); plt.close()

# ФЧХ
fig, ax = plt.subplots(figsize=FIG, dpi=200)
ax.semilogx(w, phi_an, 'b-', lw=2, label='аналитически')
ax.semilogx(w_out, phase, 'r--', lw=1.5, label='bode')
ax.set_xlabel('ω, рад/с'); ax.set_ylabel('φ(ω), град')
ax.set_xlim(1, 1e5); ax.set_ylim(-185, 5)
ax.set_yticks(range(-180, 1, 45))
ax.legend(loc='lower left', fontsize=9)
ax.grid(True, which='both', ls=':', alpha=0.6)
plt.tight_layout(); plt.savefig('img/fchh2.png', bbox_inches='tight', facecolor='white'); plt.close()

# ИПФ
fig, ax = plt.subplots(figsize=FIG, dpi=200)
ax.plot(t * 1000, h_an, 'b-', lw=2, label='аналитически')
ax.plot(t_sys * 1000, h_sys, 'r--', lw=1.5, label='impulse')
ax.set_xlabel('t, мс'); ax.set_ylabel('h(t), 1/с')
ax.set_xlim(0, 12); ax.set_ylim(0, 240)
ax.legend(loc='upper right', fontsize=9)
ax.grid(True, ls=':', alpha=0.6)
plt.tight_layout(); plt.savefig('img/ipf2.png', bbox_inches='tight', facecolor='white'); plt.close()

print('saved achh2, fchh2, ipf2')
