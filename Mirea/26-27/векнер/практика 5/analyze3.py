# -*- coding: utf-8 -*-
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
for a5 in np.concatenate([np.arange(0.3, 5, 0.05), np.arange(5, 60, 0.5), np.arange(60, 1000, 20)]):
    maxre, nc, nrhp, r = info(a5)
    state = (nc, nrhp)
    if prev is None or state != prev:
        print(f'a5={a5:9.2f}  maxRe={maxre:+.4f}  complex={nc}  RHP={nrhp}')
        prev = state
