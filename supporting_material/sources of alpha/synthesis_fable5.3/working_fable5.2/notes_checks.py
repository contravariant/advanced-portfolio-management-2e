#!/usr/bin/env python3
"""Two checks on the reader's notes that are not part of the survey (27 November 2026).

1. Variance of the difference of two estimated Sharpe ratios (Jobson-Korkie as corrected by Memmel):
   the squared terms carry a factor 1/2.
2. Hitting-time distribution of an arithmetic diffusion with positive drift, started above the level.
"""
import math
import numpy as np
from scipy.stats import norm

rng = np.random.default_rng(20261127)
T_, reps = 500, 40000
s1, s2, r_ = 0.5, 0.3, 0.6
L = np.linalg.cholesky(np.array([[1, r_], [r_, 1]]))
E = rng.normal(size=(reps, T_, 2)) @ L.T
X1 = s1 + E[:, :, 0]; X2 = s2 + E[:, :, 1]
dS = X1.mean(1) / X1.std(1) - X2.mean(1) / X2.std(1)
v_note = 2 * (1 - r_) + s1 ** 2 + s2 ** 2 - 2 * s1 * s2 * r_ ** 2
v_half = 2 * (1 - r_) + 0.5 * (s1 ** 2 + s2 ** 2 - 2 * s1 * s2 * r_ ** 2)
print(f"1. T var(SR1 - SR2): simulated {T_ * dS.var():.4f}; with 1/2 on the squared terms {v_half:.4f}; as printed {v_note:.4f}")

a0, b0, mu0, sg = 1.0, 0.0, 0.5, 1.0
for t in (1.0, 5.0, 50.0):
    printed = norm.cdf((b0 - a0 + mu0 * t) / (sg * math.sqrt(t))) + math.exp(2 * mu0 * (b0 - a0) / sg ** 2) * norm.cdf((b0 - a0 - mu0 * t) / (sg * math.sqrt(t)))
    exch = norm.cdf((b0 - a0 - mu0 * t) / (sg * math.sqrt(t))) + math.exp(2 * mu0 * (b0 - a0) / sg ** 2) * norm.cdf((b0 - a0 + mu0 * t) / (sg * math.sqrt(t)))
    print(f"2. t = {t:5.1f}: as printed {printed:.4f}; with the two arguments exchanged {exch:.4f}; limit exp(-2 mu (a-b)/sigma^2) = {math.exp(-2 * mu0 * (a0 - b0) / sg ** 2):.4f}")
dt = 0.002; steps = int(5.0 / dt); paths = 40000
Xp = np.full(paths, a0); hit = np.zeros(paths, bool)
for _ in range(steps):
    Xp = Xp + mu0 * dt + sg * math.sqrt(dt) * rng.normal(size=paths)
    hit |= Xp <= b0
print(f"   simulated P(tau <= 5) = {hit.mean():.4f} (discrete monitoring, biased slightly down)")
