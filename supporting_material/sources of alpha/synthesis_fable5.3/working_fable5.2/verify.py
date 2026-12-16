#!/usr/bin/env python3
"""Numerical checks of the derivations used in the synthesis.

Every block prints the closed form next to an independent computation
(exact enumeration, linear solve, numerical optimisation or Monte Carlo).
These are checks of algebra, not empirical evidence about markets.
"""
import math
import numpy as np
from scipy import optimize

rng = np.random.default_rng(20261126)
np.set_printoptions(precision=6, suppress=True)
OUT = []


def say(*a):
    s = " ".join(str(x) for x in a)
    OUT.append(s)
    print(s)


def corr(x, y):
    return float(np.corrcoef(x, y)[0, 1])


# ------------------------------------------------------------------ 1
say("=" * 78)
say("CHECK 1. One identity at three levels (heterogeneous-prior tree economy)")
# Binary tree with T periods. Each investor i has own transition probs at
# every node (heterogeneous priors, common filtration): each obeys the law of
# iterated expectations individually; the capacity-weighted average does not.
T = 5
I = 6
a = rng.uniform(0.5, 3.0, size=I)           # risk capacities
lam = 1.0 / a.sum()                           # price impact
S = 4.0
pi = lam * S                                  # premium per period
w = a * lam                                   # consensus weights
# node (t, k): k = number of up-moves, k=0..t  (recombining lattice is enough)
P = {}                                        # P[i][t][k] = prob of up for investor i
for i in range(I + 1):                        # index I = the analyst (not in the market average)
    P[i] = [rng.uniform(0.2, 0.8, size=t + 1) for t in range(T)]
vT = np.array([80.0 + 9.0 * k + rng.normal(0, 3) for k in range(T + 1)])   # terminal payoff
u = [rng.normal(0, 1.5, size=t + 1) for t in range(T)]                     # non-fundamental position


def E(i, t, X):
    """Investor i's one-step conditional expectation at date t of X defined on date t+1 nodes."""
    return P[i][t] * X[1:t + 2] + (1 - P[i][t]) * X[0:t + 1]


def Ebar(t, X):
    return sum(w[i] * E(i, t, X) for i in range(I))


def Etoterm(i, t, X_T):
    """Investor i's expectation at date t of a terminal variable (uses own LIE)."""
    X = X_T
    for s in range(T - 1, t - 1, -1):
        X = E(i, s, X)
    return X

# prices by backward induction
p = [None] * (T + 1)
p[T] = vT.copy()
for t in range(T - 1, -1, -1):
    p[t] = Ebar(t, p[t + 1]) - pi + lam * u[t]

# higher-order valuation Hk[t] = Ebar_t ... Ebar_{T-1}[v]; priced pressure Psi[t]
Hk = [None] * (T + 1)
Psi = [None] * (T + 1)
Hk[T] = vT.copy()
Psi[T] = np.zeros(T + 1)
for t in range(T - 1, -1, -1):
    Hk[t] = Ebar(t, Hk[t + 1])
    Psi[t] = lam * u[t] + Ebar(t, Psi[t + 1])
err_price = max(np.max(np.abs(p[t] - (Hk[t] - (T - t) * pi + Psi[t]))) for t in range(T + 1))
say("  max |p_t - (H_t - (T-t)pi + Psi_t)|                =", f"{err_price:.2e}")

A = I                                          # analyst index
first = [None] * (T + 1)                      # first-order consensus Ebar_t[v] := sum_i w_i E_i,t[v]
EA_v = [None] * (T + 1)
for t in range(T + 1):
    EA_v[t] = Etoterm(A, t, vT) if t < T else vT.copy()
    first[t] = sum(w[i] * (Etoterm(i, t, vT) if t < T else vT) for i in range(I))
gap = [EA_v[t] - (T - t) * pi - p[t] for t in range(T + 1)]
termI = [EA_v[t] - first[t] for t in range(T + 1)]
termII = [Hk[t] - first[t] for t in range(T + 1)]
termIII = Psi
err_gap = max(np.max(np.abs(gap[t] - (termI[t] - termII[t] - termIII[t]))) for t in range(T + 1))
say("  max |g_t - (I - II - III)|   (level form)          =", f"{err_gap:.2e}")

errs_a, errs_b, errs_c = [], [], []
for t in range(T):
    alpha = E(A, t, p[t + 1]) - p[t] - pi
    closure = gap[t] - E(A, t, gap[t + 1])
    flowform = (E(A, t, Hk[t + 1]) - Ebar(t, Hk[t + 1])) + (E(A, t, Psi[t + 1]) - Ebar(t, Psi[t + 1])) - lam * u[t]
    errs_a.append(np.max(np.abs(alpha - closure)))
    errs_b.append(np.max(np.abs(alpha - flowform)))
    # zero-sum: capacity-weighted alphas of the market's own investors sum to -u_t
    tot = sum(a[i] * (E(i, t, p[t + 1]) - p[t] - pi) for i in range(I))
    errs_c.append(np.max(np.abs(tot + u[t])))
# level form of the price and the three-change form of alpha (Prop. anatomy a, b)
err_lvl = max(np.max(np.abs(p[t] - (first[t] + termII[t] + Psi[t] - (T - t) * pi))) for t in range(T + 1))
errs_three = []
for t in range(T):
    alpha = E(A, t, p[t + 1]) - p[t] - pi
    three = (E(A, t, first[t + 1]) - first[t]) + (E(A, t, termII[t + 1]) - termII[t]) + (E(A, t, Psi[t + 1]) - Psi[t])
    errs_three.append(np.max(np.abs(alpha - three)))
say("  max |p_t - (Ebar_t[v] + B_t + Psi_t - (T-t)pi)|     =", f"{err_lvl:.2e}")
say("  max |alpha_t - E^A[dEbar v + dB + dPsi]|  (change)  =", f"{max(errs_three):.2e}")
say("  max |alpha_t - (g_t - E^A_t g_{t+1})|              =", f"{max(errs_a):.2e}")
say("  max |alpha_t - (D[H_{t+1}] + D[Psi_{t+1}] - lam u)| =", f"{max(errs_b):.2e}")
say("  max |sum_i a_i alpha^i_t + u_t|   (zero-sum)       =", f"{max(errs_c):.2e}")
# (a) position identity and realized zero-sum of active positions (tree economy of CHECK 1)
errs_pos, errs_real = [], []
for t in range(T):
    act = [a[i] * (E(i, t, p[t + 1]) - Ebar(t, p[t + 1])) for i in range(I)]          # a_i D^i_t[p_{t+1}]
    pos = [a[i] * (E(i, t, p[t + 1]) - p[t]) for i in range(I)]                        # demands
    for i in range(I):
        errs_pos.append(np.max(np.abs(pos[i] - (w[i] * (S - u[t]) + act[i]))))
    errs_real.append(np.max(np.abs(sum(act))))
say("  max |n_i - (w_i (nbar - u_t) + a_i D^i[p_{t+1}])|   =", f"{max(errs_pos):.2e}")
say("  max |sum_i a_i D^i[p_{t+1}]|  (active positions net to zero, node by node) =", f"{max(errs_real):.2e}")
# (b) remark on news: with a public consensus, Ebar_t[(Ebar_{t+1}-Ebar_t) v] equals the wedge when two rounds remain
t = T - 2
lhs = Ebar(t, first[t + 1]) - first[t]
say("  two rounds left: Ebar_t[Ebar_{t+1} v] - Ebar_t[v] vs wedge B_t: max diff", f"{np.max(np.abs(lhs - termII[t])):.2e}",
    " (wedge values", [f"{x:+.4f}" for x in termII[t]], ")")
# telescoping: cumulative expected alpha to maturity equals the gap
cum = np.zeros(1)
X = [None] * (T + 1)
X[T] = np.zeros(T + 1)
for t in range(T - 1, -1, -1):
    alpha = E(A, t, p[t + 1]) - p[t] - pi
    X[t] = alpha + E(A, t, X[t + 1])
say("  |sum of expected alphas to T - g_0|                =", f"{abs(X[0][0] - gap[0][0]):.2e}")
# failure of LIE for the average operator, and size of the wedge at t=0
say("  beauty-contest wedge at t=0: H_0 - Ebar_0[v]       =", f"{termII[0][0]:+.4f}",
    "(first-order consensus", f"{first[0][0]:.4f})")
# F's 'beliefs' term D[Ebar_{t+1} p_{t+2}] contains disagreement about future pressure
t = 0
belF = E(A, t, Ebar(t + 1, p[t + 2])) - Ebar(t, Ebar(t + 1, p[t + 2]))
pureH = E(A, t, Hk[t + 1]) - Ebar(t, Hk[t + 1])
fut = E(A, t, Ebar(t + 1, Psi[t + 2])) - Ebar(t, Ebar(t + 1, Psi[t + 2]))
say("  F2 'beliefs' term at t=0                           =", f"{belF[0]:+.5f}")
say("     = D[H_1] ", f"{pureH[0]:+.5f}", " + disagreement on future priced pressure", f"{fut[0]:+.5f}",
    " (sum", f"{pureH[0] + fut[0]:+.5f})")

# ------------------------------------------------------------------ 2
say("=" * 78)
say("CHECK 2. Beauty contest: fixed horizon (AMS example) and Morris-Shin weight")
mu = 0.5
k = 4
sched = [mu ** (j - 1) * (1 - mu) for j in range(k, 0, -1)]
say("  mu=1/2, four rounds: per-round closure of (v-y):", [f"{x:.4f}" for x in sched],
    " initial weight on v:", mu ** k)
prof = [(mu ** (k - h) - mu ** k) / (1 - mu ** k) for h in range(0, k + 1)]
say("  share of initial gap closed after h rounds:", [f"{x:.4f}" for x in prof])
# Morris-Shin: precision of public alpha_, private beta_; complementarity r
al, be, r = 1.0, 2.0, 0.85
mu2 = be / (al + be)
w_truth_closed = be * (1 - r) / (al + be * (1 - r))
w_truth_geo = (1 - r) * mu2 / (1 - r * mu2)
w_truth_series = (1 - r) * sum(r ** j * mu2 ** (j + 1) for j in range(2000))
# independent: iterate best responses a_i = (1-r)E_i[theta] + r E_i[abar] with a_i = k y + (1-k) x_i
kk = 0.0
for _ in range(10000):
    # E_i[theta] = (1-mu) y + mu x_i ; abar = k y + (1-k) theta ; E_i[abar] = k y + (1-k) E_i[theta]
    kk = (1 - r) * (1 - mu2) + r * (kk + (1 - kk) * (1 - mu2))
say("  weight on truth: closed form", f"{w_truth_closed:.6f}", " geometric mixture", f"{w_truth_geo:.6f}",
    " series", f"{w_truth_series:.6f}", " best-response fixed point", f"{1 - kk:.6f}")
say("  weight on public signal", f"{1 - w_truth_closed:.4f}", " vs Bayesian", f"{1 - mu2:.4f}")
say("  mean chain length 1/(1-r) =", f"{1 / (1 - r):.3f}",
    "; fixed horizon with the same weight: k* =", f"{math.log(w_truth_closed) / math.log(mu2):.3f}")
coef = r * mu2 * (1 - mu2) / (1 - r * mu2)
say("  wedge coefficient  P - Ebar[theta] = c (y - theta),  c =", f"{coef:.4f}",
    " check", f"{(1 - w_truth_closed) - (1 - mu2):.4f}")
gapneeded = 40 / coef
ybar = 80 + mu2 * gapneeded
say("  a $40 wedge (P=120, average belief 80) needs y - theta =", f"{gapneeded:.1f}",
    " i.e. y =", f"{ybar:.1f}", " theta =", f"{ybar - gapneeded:.1f}",
    " P =", f"{(1 - w_truth_closed) * ybar + w_truth_closed * (ybar - gapneeded):.1f}")
# Monte Carlo of the second-order average expectation in the stripped-down example
n_inv, n_sim = 4000, 400
ty, tx = 1.0, 1.0
m = tx / (tx + ty)
errs = []
for _ in range(n_sim):
    v = rng.normal(0, 3)
    y = v + rng.normal(0, 1 / math.sqrt(ty))
    x = v + rng.normal(0, 1 / math.sqrt(tx), size=n_inv)
    e1 = (1 - m) * y + m * x                 # E_i[v] under a flat prior
    avg1 = e1.mean()
    e2 = (1 - m) * y + m * e1                # E_i[average first-order expectation]
    avg2 = e2.mean()
    errs.append((avg1 - ((1 - m) * y + m * v), avg2 - ((1 - m ** 2) * y + m ** 2 * v)))
errs = np.array(errs)
say("  MC: mean abs error of first/second-order averages vs (1-mu^k)y+mu^k v:",
    f"{np.abs(errs[:, 0]).mean():.4f}", f"{np.abs(errs[:, 1]).mean():.4f}", "(sampling error of order 1/sqrt(4000))")

# ------------------------------------------------------------------ 3
say("=" * 78)
say("CHECK 3. Knowledge link: IC = sqrt(kappa); correlated errors; CH's skill = kappa")
n = 2_000_000
tau_m, tau_a = 4.0, 0.25
kap = tau_a / (tau_m + tau_a)
N = rng.normal(0, 1 / math.sqrt(tau_m), n)          # v - m
eps = rng.normal(0, 1 / math.sqrt(tau_a), n)
d = N + eps                                          # raw disagreement s - m
x = kap * d
say("  kappa =", f"{kap:.5f}", " sqrt(kappa) =", f"{math.sqrt(kap):.5f}", " MC corr(view, v-m) =", f"{corr(x, N):.5f}")
say("  expected profit kappa/tau_m =", f"{kap / tau_m:.6f}", " MC E[view*(v-m)] =", f"{np.mean(x * N):.6f}")
say("  regression of (v-m) on raw disagreement (CH's skill lambda): MC", f"{np.cov(N, d)[0, 1] / np.var(d):.5f}",
    " = kappa", f"{kap:.5f}")
for rho in (0.3, 0.6, 0.9):
    se, sa = 1 / math.sqrt(tau_m), 1 / math.sqrt(tau_a)
    cov = rho * se * sa
    L = np.linalg.cholesky(np.array([[se ** 2, cov], [cov, sa ** 2]]))
    z = rng.normal(size=(n, 2)) @ L.T
    e, ea = z[:, 0], z[:, 1]                         # market error e (m = v + e), analyst error
    dd = ea - e                                      # s - m
    NN = -e
    k_closed = (se ** 2 - rho * se * sa) / (se ** 2 + sa ** 2 - 2 * rho * se * sa)
    k_mc = np.cov(NN, dd)[0, 1] / np.var(dd)
    say(f"  rho={rho}: kappa_rho closed {k_closed:+.5f}  MC {k_mc:+.5f}   (zero at rho = sigma_e/sigma_eps = {se / sa:.2f})")
say("  F2 examples: IR=1 with 100 bets needs IC=0.1 -> kappa =", 0.1 ** 2)
for Nn in (1, 50):
    Kq = 0.05
    say(f"  research budget K/tau_m=0.05, N={Nn}: IR = {math.sqrt(Kq / (1 + Kq / Nn)):.4f}")
say("  CH examples: IR = 0.8*0.02*sqrt(10000) =", 0.8 * 0.02 * 100,
    "; IC needed for IR 0.8 with BR 15 and 36 (TC=1):", f"{0.8 / math.sqrt(15):.3f}", f"{0.8 / math.sqrt(36):.3f}")

# ------------------------------------------------------------------ 4
say("=" * 78)
say("CHECK 4. Pricing link: whisper model, transfer identity, tau = kappa/a^2")
# Anderson calibration
sW2, sN2, psi, se2 = 0.25, 0.75, 1.0, 2.765625
sS2 = sW2 + sN2
sY2 = psi ** 2 * sN2 + se2
a_leg = sW2 / math.sqrt(sW2 * sS2)
b_leg = psi * sN2 / math.sqrt(sS2 * sY2)
q_ = -a_leg * b_leg / math.sqrt((1 - a_leg ** 2) * (1 - b_leg ** 2))
say("  Anderson: a =", f"{a_leg:.4f}", " b =", f"{b_leg:.4f}", " ab =", f"{a_leg * b_leg:.4f}",
    " q =", f"{q_:.4f}", " Delta =", f"{-a_leg * b_leg:.4f}", " r = 0")
# F = W + 0.2 N (KPI-S example, uncalibrated)
varF = sW2 + 0.04 * sN2
a2 = (sW2 + 0.2 * sN2) / math.sqrt(varF * sS2)
r2 = psi * 0.2 * sN2 / math.sqrt(varF * sY2)
cFN = 0.2 * sN2 / math.sqrt(varF * sN2)
cNY = psi * sN2 / math.sqrt(sN2 * sY2)
say("  F=W+0.2N: a =", f"{a2:.4f}", " r =", f"{r2:.4f}", " tau =", f"{r2 / (a2 * b_leg):.3f}",
    " | chain through N: corr(F,N)*corr(N,Y) =", f"{cFN:.4f}*{cNY:.4f} = {cFN * cNY:.4f}")
# Bayesian forecasters in the whisper model, Monte Carlo
n = 4_000_000
W = rng.normal(0, math.sqrt(sW2), n)
Nn = rng.normal(0, math.sqrt(sN2), n)
Sx = W + Nn
Y = psi * Nn + rng.normal(0, math.sqrt(se2), n)
sa2 = 3.0
ea = rng.normal(0, math.sqrt(sa2), n)
kappa = sN2 / (sN2 + sa2)
omega = sW2 / sS2
rows = []
# (i) blind: observes published consensus and an independent signal on the print only
k0 = sS2 / (sS2 + sa2)
F0 = k0 * (Sx + ea)
# (ii) whisper-aware, calibrated plug-in forecast of S
F1 = W + kappa * (Nn + ea)
# (iii) whisper-aware, stripped
F2 = kappa * (Nn + ea)
# (iv) whisper only
F3 = W
bmc = corr(Sx, Y)
for name, F in (("blind independent signal", F0), ("whisper-aware, plug-in  ", F1),
                ("whisper-aware, stripped ", F2), ("whisper only (Anderson) ", F3)):
    aa, rr = corr(F, Sx), corr(F, Y)
    rows.append((name, aa, rr, rr / (aa * bmc)))
    say(f"  {name}: a = {aa:.4f}  r = {rr:+.4f}  tau = r/(ab) = {rr / (aa * bmc):+.3f}")
a1_closed = math.sqrt(omega + kappa * (1 - omega))
say("  closed forms: kappa =", f"{kappa:.4f}", " omega =", omega,
    "| blind: a =", f"{math.sqrt(k0):.4f}", " r = ab =", f"{math.sqrt(k0) * b_leg:.4f}",
    "| plug-in: a =", f"{a1_closed:.4f}", " r = kappa*b/a =", f"{kappa * b_leg / a1_closed:.4f}",
    " tau = kappa/a^2 =", f"{kappa / a1_closed ** 2:.4f}",
    "| stripped: r = sqrt(kappa)*b/sqrt(1-omega) =", f"{math.sqrt(kappa) * b_leg / math.sqrt(1 - omega):.4f}")
say("  calibration: Var(F)/Cov(F,S) for plug-in =", f"{np.var(F1) / np.cov(F1, Sx)[0, 1]:.4f}",
    "; gamma_hat = r*a/b =", f"{corr(F1, Y) * corr(F1, Sx) / bmc:.4f}", "(kappa", f"{kappa:.4f})")
# ordering r_plug <= r_blind <= r_stripped on a grid
ok = True
for om in np.linspace(0.02, 0.95, 40):
    for s in np.logspace(-2, 2, 60):                # sigma_a^2 / sigma_S^2
        kap_ = (1 - om) / (1 - om + s)
        r0 = math.sqrt(1 / (1 + s))
        r1 = kap_ / math.sqrt(om + kap_ * (1 - om))
        r2_ = math.sqrt(kap_ / (1 - om))
        ok &= (r1 <= r0 + 1e-12) and (r0 <= r2_ + 1e-12)
say("  ordering r_plugin <= r_blind <= r_stripped holds on a 40x60 grid of (omega, sigma_a^2/sigma_S^2):", ok)
# Swordfish reported numbers and their algebraic implications
a_s, b_s, r_s, n_s = 0.435, 0.440, 0.016, 8692
prod = a_s * b_s
resid = math.sqrt((1 - a_s ** 2) * (1 - b_s ** 2))
say("  Swordfish (reported a,b,r): ab =", f"{prod:.4f}", " residual scale =", f"{resid:.4f}",
    " Delta =", f"{r_s - prod:.4f}", " q =", f"{(r_s - prod) / resid:.4f}",
    " zero-IC q =", f"{-prod / resid:.4f}", " tau =", f"{r_s / prod:.4f}")
se_r = 1 / math.sqrt(n_s)
say("  s.e.(r) = 1/sqrt(n) =", f"{se_r:.5f}", " t =", f"{r_s / se_r:.2f}",
    " s.e.(tau) =", f"{se_r / prod:.3f}", " (1-tau)/s.e. =", f"{(1 - r_s / prod) / (se_r / prod):.1f}")
kap_hat = r_s * a_s / b_s
om_hat = (a_s ** 2 - kap_hat) / (1 - kap_hat)
cNY_hat = b_s / math.sqrt(1 - om_hat)
strip = math.sqrt(kap_hat) * cNY_hat
say("  IF the whisper model held and the score were a calibrated forecast: kappa_hat = r a / b =",
    f"{kap_hat:.4f}", "(s.e.", f"{se_r * a_s / b_s:.4f})", " omega_lower_bound =", f"{om_hat:.4f}",
    " corr(N,Y) =", f"{cNY_hat:.4f}", " stripped IC =", f"{strip:.4f}",
    " dilution factor =", f"{strip / r_s:.2f}", "=", f"{a_s / math.sqrt(kap_hat * (1 - om_hat)):.2f}")
ap, bp, rp = 0.38, 0.13, 0.008
say("  pooled KPI row: product =", f"{ap * bp:.4f}", " tau =", f"{rp / (ap * bp):.3f}",
    " s.e.(tau) =", f"{se_r / (ap * bp):.3f}", " kappa_hat =", f"{rp * ap / bp:.4f}",
    "(s.e.", f"{se_r * ap / bp:.4f})", " 0.008-0.38*0.13 =", f"{rp - ap * bp:.4f}")
# KPI-S standardized regression of y on (o, x)
coef_x = (r_s - prod) / (1 - a_s ** 2)
say("  y on (o,x): coef on x =", f"{coef_x:.3f}", " coef on o =", f"{b_s - a_s * coef_x:.3f}",
    " R2 gain =", f"{(r_s - prod) ** 2 / (1 - a_s ** 2):.4f}",
    " R2 =", f"{b_s ** 2 + (r_s - prod) ** 2 / (1 - a_s ** 2):.4f}",
    " fitted corr =", f"{math.sqrt(b_s ** 2 + (r_s - prod) ** 2 / (1 - a_s ** 2)):.3f}")
say("  KPI-P sample-size arithmetic: IC for t=3 at n=8692:", f"{3 / math.sqrt(8692):.4f}",
    " at n=2500:", f"{3 / math.sqrt(2500):.4f}", " paired s.e. rho=0.9:", f"{math.sqrt(2 * 0.1 / 8692):.4f}")
say("  economic scale of IC=0.016: IR = IC*sqrt(BR) at BR=2500:", f"{0.016 * 50:.2f}", " at BR=8692:", f"{0.016 * math.sqrt(8692):.2f}")

# ------------------------------------------------------------------ 5
say("=" * 78)
say("CHECK 5. Recognition link: share = market-prior R^2 of the public signal")
# Gaussian: F2's catalyst example
t0 = 1 / 100.0
for noise_sd in (10.0, 30.0):
    ty_ = 1 / noise_sd ** 2
    beta = ty_ / (t0 + ty_)
    say(f"  market sd $10, signal noise ${noise_sd:.0f}: recognition share = {beta:.3f}; a $6 view pays ${6 * beta:.2f}")
# Binary: A62's permit example, exact enumeration, general prior
def permit(pA, pM, acc, hi=120.0, lo=80.0):
    post_f = pM * acc / (pM * acc + (1 - pM) * (1 - acc))
    post_u = pM * (1 - acc) / (pM * (1 - acc) + (1 - pM) * acc)
    P0 = lo + (hi - lo) * pM
    Pf, Pu = lo + (hi - lo) * post_f, lo + (hi - lo) * post_u
    prA = pA * acc + (1 - pA) * (1 - acc)
    exp_exit = prA * Pf + (1 - prA) * Pu
    # R^2 of state on signal under the market prior
    pr_sig = pM * acc + (1 - pM) * (1 - acc)
    cov = pM * acc - pM * pr_sig
    R2 = cov ** 2 / (pM * (1 - pM) * pr_sig * (1 - pr_sig))
    return P0, Pf, Pu, exp_exit, (pA - pM) * (hi - lo), R2

P0, Pf, Pu, ex, full, R2 = permit(0.65, 0.5, 0.75)
say(f"  permit: P0={P0:.2f}  P(fav)={Pf:.2f}  P(unfav)={Pu:.2f}  analyst's expected exit={ex:.2f}"
    f"  full view=${full:.2f}  recognised=${ex - P0:.2f}  share={(ex - P0) / full:.4f}  R2=(2a-1)^2={R2:.4f}")
for pA, pM, acc in ((0.7, 0.4, 0.8), (0.3, 0.6, 0.65), (0.55, 0.2, 0.9)):
    P0, Pf, Pu, ex, full, R2 = permit(pA, pM, acc)
    say(f"  general prior pM={pM}, pA={pA}, accuracy={acc}: share={(ex - P0) / full:.5f}  market R2={R2:.5f}")
# profiles
h_half = 4.0
say("  profiles with half-life 4 (share closed at h = 1,2,4,8,12,24):")
hs = (1, 2, 4, 8, 12, 24)
say("    fixed fact (hyperbolic)  ", [f"{h / (h + h_half):.3f}" for h in hs])
say("    moving state (exponential)", [f"{1 - 2 ** (-h / h_half):.3f}" for h in hs])
t0_, iota = 2.0, 0.5
prod_ = 1.0
okp = True
for s in range(1, 30):
    Ks = iota / (t0_ + iota * s)
    prod_ *= (1 - Ks)
    okp &= abs((1 - prod_) - iota * s / (t0_ + iota * s)) < 1e-12
say("  1 - prod(1-K_s) equals iota*h/(tau0+iota*h) for the fixed-fact case:", okp)
# chain law IC_h^2 = kappa * rho_h * (1 - pressure share)
n = 4_000_000
sN = 1.0
tau0 = 1 / sN ** 2
tau_a_, tau_y_ = 0.05, 0.6
sP = 0.9
kap = tau_a_ / (tau0 + tau_a_)
rho_h = tau_y_ / (tau0 + tau_y_)
Nn = rng.normal(0, sN, n)
view = kap * (Nn + rng.normal(0, 1 / math.sqrt(tau_a_), n))
news = rho_h * (Nn + rng.normal(0, 1 / math.sqrt(tau_y_), n))
press = rng.normal(0, sP, n)
ret = news + press
pi_h = sP ** 2 / (rho_h * sN ** 2 + sP ** 2)
say("  chain law: kappa =", f"{kap:.4f}", " rho_h =", f"{rho_h:.4f}", " 1-pi_h =", f"{1 - pi_h:.4f}",
    " product =", f"{kap * rho_h * (1 - pi_h):.5f}", " MC IC^2 =", f"{corr(view, ret) ** 2:.5f}")
say("    legs: corr(view,N) =", f"{corr(view, Nn):.4f}", "(sqrt kappa", f"{math.sqrt(kap):.4f})",
    " corr(N,ret) =", f"{corr(Nn, ret):.4f}", "(", f"{math.sqrt(rho_h * (1 - pi_h)):.4f})",
    " residual partial corr q =", f"{(corr(view, ret) - corr(view, Nn) * corr(Nn, ret)) / math.sqrt((1 - corr(view, Nn) ** 2) * (1 - corr(Nn, ret) ** 2)):+.4f}")
# analyst whose information overlaps the coming public signal's noise: Delta > 0
noise_y = rng.normal(0, 1 / math.sqrt(tau_y_), n)
view2 = Nn + noise_y + rng.normal(0, 2.0, n)        # a noisy preview of the public signal itself
ret2 = rho_h * (Nn + noise_y) + press
a_, b_, r_ = corr(view2, Nn), corr(Nn, ret2), corr(view2, ret2)
say("  preview-of-the-catalyst analyst: a*b =", f"{a_ * b_:.4f}", " r =", f"{r_:.4f}",
    " Delta =", f"{r_ - a_ * b_:+.4f}", " (positive: the view carries the signal's noise as well as N)")
# horizon variance formula
phi, su, Lam, sv = 0.9, 1.0, 0.7, 0.5
nper, paths = 400, 20000
uu = np.zeros((paths, nper + 1))
uu[:, 0] = rng.normal(0, su, paths)
for t in range(nper):
    uu[:, t + 1] = phi * uu[:, t] + rng.normal(0, su * math.sqrt(1 - phi ** 2), paths)
for nh in (1, 5, 20, 100):
    rr = rng.normal(0, sv * math.sqrt(nh), paths) + Lam * (uu[:, 200 + nh] - uu[:, 200])
    closed = nh * sv ** 2 + 2 * Lam ** 2 * su ** 2 * (1 - phi ** nh)
    say(f"  horizon n={nh:>3}: Var closed {closed:.4f}  MC {rr.var():.4f}  pressure share {2 * Lam ** 2 * su ** 2 * (1 - phi ** nh) / closed:.3f}")

# ------------------------------------------------------------------ 6
say("=" * 78)
say("CHECK 6. Realization: A6's gap identity reproduces F2's (payout + re-rating) formula")
# A6 example
P, V, VT, Dd, gT = 80.0, 100.0, 107.0, 3.0, 10.0
tot = (VT - gT + Dd - P) / P
say("  A6 example: value term", (VT - V + Dd) / P, " gap term", ((V - P) - gT) / P, " total", tot, " net alpha", tot - 0.10 - 0.01,
    "| gap widening to 30: total", (VT - 30 + Dd - P) / P)
def alpha_from_identity(delta, theta, xi, muV, dt=1e-6):
    V0 = 100.0
    P0 = (1 - delta) * V0
    V1 = V0 * (1 + muV * dt)
    delta1 = delta * (1 - theta * dt)
    P1 = (1 - delta1) * V1
    D = xi * V0 * dt
    value_term = (V1 - V0 + D) / P0
    gap_term = ((V0 - P0) - (V1 - P1)) / P0
    bench = (muV + xi) * dt
    direct = (P1 + D - P0) / P0 - bench
    return (value_term + gap_term - bench) / dt, direct / dt, value_term / dt - bench / dt, gap_term / dt
for delta, theta, xi, muV in ((0.2, 0.0, 0.04, 0.05), (0.2, 0.5, 0.04, 0.05), (0.35, 0.2, 0.0, 0.12)):
    ident, direct, vt, gt = alpha_from_identity(delta, theta, xi, muV)
    closed = (xi + theta) * delta / (1 - delta)
    say(f"  delta={delta}, theta={theta}, payout={xi}, growth={muV}: identity {ident:.5f}  direct {direct:.5f}  closed {closed:.5f}"
        f"  [value term - benchmark {vt:+.5f}, gap term {gt:+.5f}]")
say("  half-life of a discount closing at theta=0.5/yr:", f"{12 * math.log(2) / 0.5:.1f}", "months")
say("  activist break-even: $10m / 8% =", 10 / 0.08, "m")

# ------------------------------------------------------------------ 7
say("=" * 78)
say("CHECK 7. Pressure: amplification with reflexive feedback")
def loop(z, Lam, c, nu, chi, iters=20000):
    """Iterate: price decline ell -> forced sales c*nu*ell -> price; value feeds back with coefficient chi."""
    ell = 0.0
    for _ in range(iters):
        dv0 = z
        # dv = (1-chi) dv0 + chi * ell ; ell = dv + Lam*c*nu*ell
        ell_new = (1 - chi) * dv0 + chi * ell + Lam * c * nu * ell
        if abs(ell_new) > 1e12:
            return float("inf")
        ell = ell_new
    return ell
for Lam, c, nu, chi in ((0.5, 0.8, 1.0, 0.0), (0.5, 0.8, 1.0, 0.3), (0.5, 0.8, 1.0, 0.55), (0.5, 0.8, 1.0, 0.65)):
    g = Lam * c * nu
    closed = 1 / (1 - g / (1 - chi)) if g < 1 - chi else float("inf")
    say(f"  loop gain Lam*c*nu={g:.2f}, chi={chi}: iterated multiplier {loop(1.0, Lam, c, nu, chi):.4f}"
        f"  closed 1/(1-g/(1-chi)) = {closed:.4f}   stable iff g < 1-chi = {1 - chi:.2f}")
# static reflexive fixed point
Lamu, chi = 6.0, 0.4
A_ = np.array([[1.0, -1.0], [-chi, 1.0]])            # unknowns (p - v0, v - v0): p - v0 = (v - v0) + Lam u ; v - v0 = chi (p - v0)
sol = np.linalg.solve(A_, np.array([Lamu, 0.0]))
say("  static: Lam*u=6, chi=0.4: p-v0 =", f"{sol[0]:.3f}", "(closed", f"{Lamu / (1 - chi):.3f})",
    " v-v0 =", f"{sol[1]:.3f}", " mispricing p-v =", f"{sol[0] - sol[1]:.3f}", " real share =", f"{sol[1] / sol[0]:.3f}")
# persistence multiplier
lam_, phi_ = 0.2, 0.8
say("  persistence: lam*sum phi^j =", f"{lam_ * sum(phi_ ** j for j in range(5000)):.4f}", " Lam = lam/(1-phi) =", f"{lam_ / (1 - phi_):.4f}")

# ------------------------------------------------------------------ 8
say("=" * 78)
say("CHECK 8. Implementation: capacity under square-root and linear impact")
alpha, c0, sig, Vol, Px = 0.06, 0.8, 0.02, 2.0e6, 50.0
f = lambda Q: -(alpha * Px * Q - c0 * sig * Px * Q ** 1.5 / math.sqrt(Vol))
res = optimize.minimize_scalar(f, bounds=(1.0, 1e9), method="bounded", options={"xatol": 1e-6})
Qstar = Vol * (2 * alpha / (3 * c0 * sig)) ** 2
Pistar = (4 / 27) * Px * Vol * alpha ** 3 / (c0 * sig) ** 2
say("  square-root: Q* numeric", f"{res.x:.1f}", " closed", f"{Qstar:.1f}", " profit numeric", f"{-res.fun:.1f}", " closed", f"{Pistar:.1f}",
    " share of gross kept:", f"{-res.fun / (alpha * Px * res.x):.4f}")
say("  doubling alpha multiplies profit by", f"{(2 * alpha) ** 3 / alpha ** 3:.0f}", "(square-root law) vs 4 (linear impact)")
eta = 1e-4
g2 = lambda Q: -(alpha * Px * Q - 0.5 * eta * Q ** 2)
res2 = optimize.minimize_scalar(g2, bounds=(1.0, 1e9), method="bounded", options={"xatol": 1e-6})
say("  linear: Q* numeric", f"{res2.x:.1f}", " closed", f"{alpha * Px / eta:.1f}", " profit numeric", f"{-res2.fun:.1f}",
    " closed", f"{(alpha * Px) ** 2 / (2 * eta):.1f}")
# breadth vs concentration: research budget K split over N names
K, tm = 0.2, 4.0
base = None
for Nn_ in (1, 4, 16, 64):
    kap_n = (K / Nn_) / (tm + K / Nn_)
    sd_view = math.sqrt(kap_n / tm)
    E3 = sd_view ** 3 * 2 * math.sqrt(2 / math.pi)       # E|x|^3 for a normal
    E2 = sd_view ** 2
    tot3, tot2, ir2 = Nn_ * E3, Nn_ * E2, Nn_ * kap_n
    if base is None:
        base = (tot3, tot2, ir2)
    say(f"  N={Nn_:>2}: IR^2 = sum kappa = {ir2:.5f} ({ir2 / base[2]:.3f} of N=1);  capacity value (cube) {tot3 / base[0]:.3f} of N=1"
        f"  [N^-1/2 = {Nn_ ** -0.5:.3f}];  linear-impact value {tot2 / base[1]:.3f} of N=1")

# ------------------------------------------------------------------ 9
say("=" * 78)
say("CHECK 9. Information-theoretic reading (the remark was cut from the survey on 27 November 2026;")
say("         the block is kept so that the later checks draw the same random numbers)")
for ic in (0.02, 0.1, 0.2):
    say(f"  IC={ic}: mutual information -0.5 ln(1-IC^2) = {-0.5 * math.log(1 - ic ** 2):.6f} nats;  0.5 IC^2 = {0.5 * ic ** 2:.6f};"
        f"  Kelly growth gain IC^2/(2(1-IC^2)) = {ic ** 2 / (2 * (1 - ic ** 2)):.6f}")
say("  IR=1: growth IR^2/2 = 0.5 nats/yr =", f"{0.5 / math.log(2):.3f}", "bits/yr")
# MC of the Kelly gain: r = x + e, bet f(x) = E[r|x]/Var(r|x)
n = 2_000_000
ic = 0.1
xs = rng.normal(0, ic, n)
rs = xs + rng.normal(0, math.sqrt(1 - ic ** 2), n)
fbet = xs / (1 - ic ** 2)
growth = np.mean(fbet * rs - 0.5 * fbet ** 2 * (1 - ic ** 2))
say("  MC continuous-time Kelly growth with a signal of IC 0.1:", f"{growth:.6f}", " closed", f"{ic ** 2 / (2 * (1 - ic ** 2)):.6f}")

# ------------------------------------------------------------------ 10
say("=" * 78)
say("CHECK 10. Miscellaneous identities quoted from the corpus")
# MOS vs perfect prog
n = 1_000_000
Fv = rng.normal(0, 1.3, n)
Sv = 0.4 * Fv + rng.normal(0, 1, n)
Yv = 0.5 * (Sv - 0.9 * 0.4 * Fv) + rng.normal(0, 1, n)
beta = np.cov(Sv, Yv)[0, 1] / np.var(Sv)
theta = np.cov(Fv, Yv)[0, 1] / np.var(Fv)
lhs = np.mean((Yv - Yv.mean() - beta * (Fv - Fv.mean())) ** 2) - np.mean((Yv - Yv.mean() - theta * (Fv - Fv.mean())) ** 2)
say("  MSE(beta F) - MSE(theta F) =", f"{lhs:.5f}", " (beta-theta)^2 Var(F) =", f"{(beta - theta) ** 2 * np.var(Fv):.5f}")
# composition: tau_pooled = 1 + Cov(a_s,b_s)/(abar bbar) with full transfer within strata
a_sv = np.array([0.6, 0.4, 0.2])
b_sv = np.array([0.05, 0.15, 0.35])
say("  composition effect with full transfer inside strata: tau_pooled =",
    f"{np.mean(a_sv * b_sv) / (a_sv.mean() * b_sv.mean()):.3f}", " = 1 + Cov/(abar*bbar) =",
    f"{1 + np.mean((a_sv - a_sv.mean()) * (b_sv - b_sv.mean())) / (a_sv.mean() * b_sv.mean()):.3f}")
# KPI-P bound alpha/gamma
tau_, om_ = 0.08, 0.25
say("  loading ratio (1/tau - 1 + omega)/omega at tau=0.08, omega=0.25:", f"{(1 / tau_ - 1 + om_) / om_:.1f}", " >= 1/tau =", 1 / tau_)


# ------------------------------------------------------------------ 11
say("=" * 78)
say("CHECK 11. Additions made in revision")
# constants restated locally (earlier blocks reuse some names)
sW2, sN2, psi, se2, sa2 = 0.25, 0.75, 1.0, 2.765625, 3.0
sS2 = sW2 + sN2
sY2 = psi ** 2 * sN2 + se2
a_s, b_s, r_s = 0.435, 0.440, 0.016
xi_, mu2 = 0.85, 2.0 / 3.0
# (c) the index-change example: all agree on v; announcement at t+1 of a purchase at t+2 with lam*U = 1
lamU, pM, pA_ = 1.0, 0.2, 0.7
Psi_next = np.array([0.0, lamU])                       # no announcement / announcement
alpha_ex = pA_ * Psi_next[1] - pM * Psi_next[1]        # E^A[p_{t+1}] - p_t - pi with common beliefs about v
say("  index-change example: alpha = D[Psi_{t+1}] =", alpha_ex, "; flows term lam*D[u_{t+1}] = 0 ; F2 'beliefs' term =", alpha_ex)
# (d) gamma_N, tau a^2 and the R^2 about N for the four forecasters of Table 5 (closed forms)
k0_ = sS2 / (sS2 + sa2)
kap_ = sN2 / (sN2 + sa2)
om_ = sW2 / sS2
say("  loading on N (= tau a^2): whisper 0 ; blind", f"{k0_:.4f}", "; plug-in", f"{kap_:.4f}", "; stripped", f"{kap_:.4f}",
    " | kappa =", f"{kap_:.4f}", " | blind forecaster's R^2 about N =", f"{k0_ * (1 - om_):.4f}",
    " | overstatement factor (1-om*k0)/(1-om) =", f"{(1 - om_ * k0_) / (1 - om_):.4f}")
# (e) Sec 4.2: stripped correlation as a function of omega for forecasts reproducing the reported (a,b,r)
gN = r_s * a_s / b_s
for om in (0.1762, 0.25, 0.4, 0.6, 0.8):
    cW = (a_s ** 2 - gN * (1 - om)) / om                  # calibrated: a^2 = gamma_W om + gamma_N (1-om)
    say(f"  omega={om:.4f}: loading on whisper {cW:.3f}  stripped corr sqrt(gN)*b/sqrt(1-om) = {math.sqrt(gN) * b_s / math.sqrt(1 - om):.4f}")
for BRv in (500, 2500, 10000):
    say(f"  breadth {BRv:>5}: IC 0.191 -> IR {0.191 * math.sqrt(BRv):5.1f};  IC 0.016 -> IR {0.016 * math.sqrt(BRv):.2f}")
# (f) MOS identity in Anderson's calibration
beta_ = psi * sN2 / sS2
for name, th, vF in (("whisper only", 0.0, sW2), ("plug-in", kap_ * psi * sN2 / (sW2 + kap_ * sN2), sW2 + kap_ * sN2)):
    say(f"  served-forecast penalty, {name}: beta={beta_:.3f} theta={th:.3f} Var(F)={vF:.3f} -> (beta-theta)^2 Var(F) = {(beta_ - th) ** 2 * vF:.4f}  (Var(Y) = {sY2:.4f})")
# (g) Prop. recognition outside its conditions: three payoffs, binary signal that fires on the middle one
vals = np.array([0.0, 1.0, 3.0])
pMk = np.array([1 / 3, 1 / 3, 1 / 3])
pAk = np.array([0.6, 0.1, 0.3])
fire = np.array([0.1, 0.9, 0.1])
mM = (pMk * vals).sum()
xview = (pAk * vals).sum() - mM
py1 = (pMk * fire).sum()
post1 = pMk * fire / py1
post0 = pMk * (1 - fire) / (1 - py1)
p1, p0_ = (post1 * vals).sum(), (post0 * vals).sum()
pA1 = (pAk * fire).sum()
change = pA1 * p1 + (1 - pA1) * p0_ - mM
varM = (pMk * vals ** 2).sum() - mM ** 2
R2M = (py1 * (p1 - mM) ** 2 + (1 - py1) * (p0_ - mM) ** 2) / varM
say(f"  failure case: view {xview:+.4f}, prices after signal {p1:.4f}/{p0_:.4f}, analyst's expected price change {change:+.4f}, market R^2 {R2M:.4f}")
# (h) one-sided amplification: mean of the price change with symmetric shocks
zs = rng.normal(0, 1, 2_000_000)
for g in (0.2, 0.4, 0.6):
    chg = np.where(zs < 0, zs / (1 - g), zs)
    say(f"  one-sided amplification g={g}: mean {chg.mean():+.4f} (closed {-g / (1 - g) / math.sqrt(2 * math.pi):+.4f})  sd {chg.std():.3f}  skew {((chg - chg.mean()) ** 3).mean() / chg.std() ** 3:+.3f}")
# (i) sign of kappa_rho - kappa
for se_, sa_ in ((0.5, 2.0), (2.0, 0.5)):
    rho = 0.3
    krho = (se_ ** 2 - rho * se_ * sa_) / (se_ ** 2 + sa_ ** 2 - 2 * rho * se_ * sa_)
    k = se_ ** 2 / (se_ ** 2 + sa_ ** 2)
    closed = rho * se_ * sa_ * (se_ ** 2 - sa_ ** 2) / ((se_ ** 2 + sa_ ** 2) * (se_ ** 2 + sa_ ** 2 - 2 * rho * se_ * sa_))
    say(f"  sigma_e={se_}, sigma_eps={sa_}, rho=0.3: kappa_rho - kappa = {krho - k:+.4f} (closed {closed:+.4f})")
# (j) resale chain: forecasts from signals only versus forecasts that condition on the price
w_sig = (1 - xi_) * mu2 / (1 - xi_ * mu2)
say("  resale reading: weight on truth, forecasts from signals only", f"{w_sig:.4f}", "; conditioning on the traded price gives p = Ebar[v], weight", f"{mu2:.4f}")
# (k) chain example and the KPI case in chain terms
say("  chain example: sqrt(0.02)*sqrt(30) =", f"{math.sqrt(0.02 * 30):.3f}", "; sqrt(0.02*0.25*0.6) =", f"{math.sqrt(0.003):.4f}",
    "; times sqrt(30) =", f"{math.sqrt(0.003 * 30):.3f}")
cNY2 = psi ** 2 * sN2 / sY2
say("  KPI case: corr(N,Y)^2 =", f"{cNY2:.4f}", "; kappa*corr^2 =", f"{kap_ * cNY2:.4f}", "; sqrt =", f"{math.sqrt(kap_ * cNY2):.4f}")


# ------------------------------------------------------------------ 12
say("=" * 78)
say("CHECK 12. Remark on horizon: objective per unit of time when views are not rationed")
def per_period(h, iota=0.1, tau_m_=1.0, P0=0.5, phi_=0.9):
    rho = iota * h / (tau_m_ + iota * h)             # recognition share, fixed fact
    news = rho / tau_m_                              # variance of the market's revision
    press = P0 * (1 - phi_ ** h)                     # 2 Lambda^2 sigma_u^2 (1 - phi^h)
    return rho * news / (news + press) / h, rho, news / (news + press)
for phi_ in (0.9, 0.5):
    row = []
    for h in (1, 2, 5, 10, 20, 40):
        f, rho, nu = per_period(h, phi_=phi_)
        row.append(f"h={h}: rho={rho:.3f} nu={nu:.3f} rho*nu/h={f:.4f}")
    say(f"  persistence {phi_}: " + " | ".join(row))
    best = max((1, 2, 5, 10, 20, 40), key=lambda h: per_period(h, phi_=phi_)[0])
    say(f"     maximizer on the grid: h={best};  rho*nu alone is increasing in h:",
        all(per_period(h2, phi_=phi_)[1] * per_period(h2, phi_=phi_)[2] > per_period(h1, phi_=phi_)[1] * per_period(h1, phi_=phi_)[2]
            for h1, h2 in ((1, 2), (2, 5), (5, 10), (10, 20), (20, 40))))


# ------------------------------------------------------------------ 13
say("=" * 78)
say("CHECK 13. Section 4.2 from the reported score-error moments v_D, c_D (no calibration assumed)")
vD, cD = 0.834, -0.745
a_r, b_r, r_r, n_r = 0.435, 0.440, 0.016, 8692
vX = 1 + vD + 2 * cD                 # Var(X)/Var(O)
gbar = 1 + cD                        # Cov(X,O)/Var(O)
say(f"  Var(X)/Var(O) = {vX:.4f}; gamma-bar = Cov(X,O)/Var(O) = {gbar:.4f}; implied a = {gbar / math.sqrt(vX):.4f}")
say(f"  calibration would need gamma-bar = Var(X)/Var(O); slope of O on X = {gbar / vX:.3f}")
tau_r = r_r / (a_r * b_r)
gN = (r_r / b_r) * math.sqrt(vX)
se_gN = (1 / math.sqrt(n_r)) / b_r * math.sqrt(vX)
say(f"  tau = {tau_r:.4f}; gamma_N = tau*gamma-bar = {tau_r * gbar:.4f} = (r/b) sd(X)/sd(O) = {gN:.4f} (s.e. {se_gN:.4f}); under calibration r a/b = {r_r * a_r / b_r:.4f}")
om_lb = (gbar - gN) / (1 - gN)
say(f"  omega >= (gamma-bar - gamma_N)/(1 - gamma_N) = {om_lb:.4f}  (needs gamma_W <= 1)")
for om in (om_lb, 0.3, 0.5, 0.8):
    gW = (gbar - gN * (1 - om)) / om
    noise = vX - gW ** 2 * om - gN ** 2 * (1 - om)
    r_strip = r_r / math.sqrt(1 - gW ** 2 * om / vX)
    r_bayes = math.sqrt(gN) * b_r / math.sqrt(1 - om)
    say(f"  omega={om:.4f}: gamma_W={gW:.3f} noise share of Var(X)={noise / vX:.3f}  score with the priced part removed: corr={r_strip:.4f};  Bayesian noise instead: {r_bayes:.4f}")
# Monte Carlo of one member of the family (omega at the bound)
om = om_lb; gW = 1.0
sO = 1.0; sW2_, sN2_ = om, 1 - om
psi_ = 1.0
# choose noise in Y so that corr(O,Y) = b
sY2_ = (psi_ * sN2_) ** 2 / (b_r ** 2 * sO)
se2_ = sY2_ - psi_ ** 2 * sN2_
n_mc = 4_000_000
W_ = rng.normal(0, math.sqrt(sW2_), n_mc); N_ = rng.normal(0, math.sqrt(sN2_), n_mc)
eta_ = rng.normal(0, math.sqrt(vX - gW ** 2 * sW2_ - gN ** 2 * sN2_), n_mc)
Y_ = psi_ * N_ + rng.normal(0, math.sqrt(se2_), n_mc)
X_ = gW * W_ + gN * N_ + eta_
O_ = W_ + N_
c = lambda u, v: float(np.corrcoef(u, v)[0, 1])
say(f"  Monte Carlo at the bound: a={c(X_, O_):.4f} b={c(O_, Y_):.4f} r={c(X_, Y_):.4f}; priced part removed: {c(X_ - gW * W_, Y_):.4f}")


# ------------------------------------------------------------------ 14
say("=" * 78)
say("CHECK 14. Corrections after the second review")
# (a) Remark on horizon: rho_h * nu_h need not rise with h (fixed fact, persistent pressure)
def prod_rn(h, H, phi_, c):
    rho = h / (H + h)                       # eq. (21) with half-life H = tau_m/iota
    return rho * rho / (rho + c * (1 - phi_ ** h)), rho / (rho + c * (1 - phi_ ** h))
say("  H=1, phi=0.9, 2 Lam^2 s_u^2 tau_m=2: rho*nu at h=1,3,10,20:",
    [f"{prod_rn(h, 1.0, 0.9, 2.0)[0]:.3f}" for h in (1, 3, 10, 20)])
for H, phi_ in ((10.0, 0.9), (30.0, 0.9), (10.0, 0.5)):
    d = prod_rn(0.02, H, phi_, 0.5)[1] - prod_rn(0.01, H, phi_, 0.5)[1]
    say(f"  half-life H={H:4.0f}, phi={phi_}: 2/|ln phi| = {2 / abs(math.log(phi_)):5.2f}; nu_h rises from the start: {d > 0}")
# whole-period threshold: nu_2 > nu_1 iff H > 2 phi/(1-phi)
for H in (17.5, 18.5):
    nu1 = prod_rn(1, H, 0.9, 0.5)[1]; nu2 = prod_rn(2, H, 0.9, 0.5)[1]
    say(f"  half-life H={H}, phi=0.9: 2 phi/(1-phi) = {2 * 0.9 / 0.1:.1f}; nu_2 > nu_1: {nu2 > nu1}")
# optimum of rho*nu/h never beyond the half-life (random parameters)
viol = 0
for _ in range(20000):
    H = math.exp(rng.uniform(math.log(0.5), math.log(60))); phi_ = rng.uniform(0.2, 0.99); c_ = math.exp(rng.uniform(math.log(0.01), math.log(100)))
    hs = np.arange(1, 400)
    rho = hs / (H + hs); obj = rho * rho / (rho + c_ * (1 - phi_ ** hs)) / hs
    if hs[int(np.argmax(obj))] > math.ceil(H):
        viol += 1
say(f"  20,000 random parameter draws: optimum of rho*nu/h beyond the half-life (rounded up) in {viol} cases")
# (b) Section 4.2 in correlations only (whisper model; no calibration)
a_r, b_r, r_r, n_r = 0.435, 0.440, 0.016, 8692
rb = r_r / b_r
say(f"  corr(X,N) = (r/b) sqrt(1-omega) <= r/b = {rb:.4f} (s.e. {1 / math.sqrt(n_r) / b_r:.4f}); R^2 about N at most {rb ** 2:.5f}")
g = lambda om: 1 - ((a_r - rb * (1 - om)) ** 2 / om + rb ** 2 * (1 - om))    # 1 - corr(X,W)^2 - corr(X,N)^2
om_min = optimize.brentq(g, 0.01, 0.9)
om_max = 1 - b_r ** 2
say(f"  corr(X,W)^2 + corr(X,N)^2 <= 1 with corr(X,W) = [a - (r/b)(1-omega)]/sqrt(omega) gives omega >= {om_min:.4f};  corr(N,Y) <= 1 gives omega <= 1 - b^2 = {om_max:.4f}")
rXW_min = (a_r - rb * (1 - om_min)) / math.sqrt(om_min)
say(f"  at the bound: whisper removed gives {r_r / math.sqrt(1 - rXW_min ** 2):.4f} = corr(N,Y) = {b_r / math.sqrt(1 - om_min):.4f}")
for om in (0.17, 0.1762, 0.20, 0.30, 0.50, 0.80):
    rXW = (a_r - rb * (1 - om)) / math.sqrt(om)
    say(f"  omega={om:.4f}: corr(X,W)={rXW:.4f}  corr(X,N)={rb * math.sqrt(1 - om):.4f}  whisper removed: r/sqrt(1-corr(X,W)^2) = {r_r / math.sqrt(1 - rXW ** 2):.4f}   (corr(N,Y) = {b_r / math.sqrt(1 - om):.3f})")
om = 0.30
gW_ = (a_r - rb * (1 - om)) / om; gN_ = rb
sY2_ = (1 - om) ** 2 / b_r ** 2; se2_ = sY2_ - (1 - om)
W_ = rng.normal(0, math.sqrt(om), 4_000_000); N_ = rng.normal(0, math.sqrt(1 - om), 4_000_000)
X_ = gW_ * W_ + gN_ * N_ + rng.normal(0, math.sqrt(1 - gW_ ** 2 * om - gN_ ** 2 * (1 - om)), 4_000_000)
Y_ = N_ + rng.normal(0, math.sqrt(se2_), 4_000_000)
cc = lambda u, v: float(np.corrcoef(u, v)[0, 1])
say(f"  Monte Carlo, omega=0.30: a={cc(X_, W_ + N_):.4f} b={cc(W_ + N_, Y_):.4f} r={cc(X_, Y_):.4f}; whisper removed: {cc(X_ - gW_ * W_, Y_):.4f}")
# (c) one-sided amplification: the mean is -(g/(1-g)) E|z|/2 for any symmetric shock
zs_ = rng.laplace(0, 1 / math.sqrt(2), 2_000_000)
gg = 0.4
chg_ = np.where(zs_ < 0, zs_ / (1 - gg), zs_)
say(f"  Laplace shocks, sd {zs_.std():.3f}: mean {chg_.mean():+.4f}; -(g/(1-g)) E|z|/2 = {-gg / (1 - gg) * np.abs(zs_).mean() / 2:+.4f}; normal formula would give {-gg / (1 - gg) / math.sqrt(2 * math.pi):+.4f}")
# (d) steady-state gain of the random-walk-plus-noise filter
q_ = 0.25
K_closed = (-q_ + math.sqrt(q_ ** 2 + 4 * q_)) / 2
P_ = 1.0
for _ in range(500):
    Pm = P_ + 1.0                 # state shock variance 1, observation noise variance 4
    K_it = Pm / (Pm + 4.0)
    P_ = (1 - K_it) * Pm
say(f"  constant gain: closed form {K_closed:.4f}; Riccati iteration {K_it:.4f}")


# ------------------------------------------------------------------ 15
say("=" * 78)
say("CHECK 15. What a book earns: the fundamental law as a special case (revision of 27 November 2026)")
rng3 = np.random.default_rng(20261127)        # own stream, so that earlier checks are unchanged
Nb = 40
A_ = rng3.normal(size=(Nb, Nb))
Om = A_ @ A_.T / Nb + 0.5 * np.eye(Nb)        # conditional covariance of residual returns (not diagonal)
mu_t = rng3.normal(0, 0.05, Nb)               # true conditional means
ip = lambda u, v: float(u @ Om @ v)           # covariance of two books' returns
nrm = lambda u: math.sqrt(ip(u, u))
rho_b = lambda u, v: ip(u, v) / (nrm(u) * nrm(v))
IRf = lambda u: float(u @ mu_t) / nrm(u)
w_star = np.linalg.solve(Om, mu_t)
IRs = math.sqrt(float(mu_t @ np.linalg.solve(Om, mu_t)))
mu_hat = 0.3 * mu_t + rng3.normal(0, 0.05, Nb)             # incomplete, noisy forecast
w_x = np.linalg.solve(Om, mu_hat)                           # paper book
w_h = w_x + np.linalg.solve(Om, rng3.normal(0, 0.08, Nb))   # held book = paper book + deviations
TCb = rho_b(w_h, w_x)
d_b = w_h - ip(w_h, w_x) / ip(w_x, w_x) * w_x               # overlay
say(f"  (a) IR(w) = {IRf(w_h):+.6f};  rho(w,w*) IR* = {rho_b(w_h, w_star) * IRs:+.6f};  difference {abs(IRf(w_h) - rho_b(w_h, w_star) * IRs):.1e}")
say(f"  (b) TC = {TCb:.4f}, IR(paper) = {IRf(w_x):+.4f}, IR(overlay) = {IRf(d_b):+.4f}, IR* = {IRs:.4f}")
rhs_b = TCb * IRf(w_x) + math.sqrt(1 - TCb ** 2) * IRf(d_b)
say(f"      TC IR(paper) + sqrt(1-TC^2) IR(overlay) = {rhs_b:+.6f};  difference from IR(w) {abs(rhs_b - IRf(w_h)):.1e}")
say(f"      the law's value TC IR(paper) = {TCb * IRf(w_x):+.4f};  bound sqrt(IR*^2 - IR(paper)^2) = {math.sqrt(IRs ** 2 - IRf(w_x) ** 2):.4f} >= |IR(overlay)|")
w2 = w_star + np.linalg.solve(Om, rng3.normal(0, 0.08, Nb))
say(f"      complete forecast: IR(w) = {IRf(w2):+.6f};  TC IR* = {rho_b(w2, w_star) * IRs:+.6f}")
Rb = rng3.multivariate_normal(mu_t, Om, size=400_000)
for name, u in (("held", w_h), ("paper", w_x), ("overlay", d_b)):
    pnl = Rb @ u
    say(f"      Monte Carlo {name:8s}: ratio {pnl.mean() / pnl.std():+.4f}  (closed form {IRf(u):+.4f})")
say(f"      Monte Carlo corr(held, paper) = {corr(Rb @ w_h, Rb @ w_x):.4f} (TC {TCb:.4f}); corr(overlay, paper) = {corr(Rb @ d_b, Rb @ w_x):+.4f}")
IRstar_, IRp_, TC_ = 2.0, 0.8, 0.6
say(f"  text example: law {TC_ * IRp_:.2f}; an overlay of 0.3 moves the result by {math.sqrt(1 - TC_ ** 2) * 0.3:.2f}; the held book beats the paper book iff IR(overlay) > {IRp_ * math.sqrt((1 - TC_) / (1 + TC_)):.2f}")
say("  Grinold's factor with a coefficient that is constant or varies across periods (N = 400, 20,000 periods)")
Nn, Tt = 400, 20000
for ICbar, sIC in ((0.03, 0.0), (0.03, 0.03), (0.03, 0.06)):
    ICt = ICbar + sIC * rng3.normal(size=Tt)
    xs_ = rng3.normal(size=(Tt, Nn))
    zs2 = ICt[:, None] * xs_ + np.sqrt(1 - ICt[:, None] ** 2) * rng3.normal(size=(Tt, Nn))
    pnl = (xs_ * zs2).sum(1) / np.sqrt((xs_ * xs_).sum(1))
    say(f"    IC = {ICbar}, sd(IC) = {sIC}: ratio per period {pnl.mean() / pnl.std():.4f};  IC/sqrt(1/N + sd^2) = {ICbar / math.sqrt(1 / Nn + sIC ** 2):.4f};  IC sqrt(N) = {ICbar * math.sqrt(Nn):.4f}")
say("  ex post: share of the variation of realized performance due to the paper book")
xs_ = rng3.normal(size=(Tt, Nn)); cs_ = rng3.normal(size=(Tt, Nn))
for TCt in (0.3, 0.6, 0.9):
    ys_ = TCt * xs_ + math.sqrt(1 - TCt ** 2) * cs_
    zs2 = 0.03 * xs_ + rng3.normal(size=(Tt, Nn))
    held = (ys_ * zs2).sum(1) / np.sqrt((ys_ * ys_).sum(1)); paper = (xs_ * zs2).sum(1) / np.sqrt((xs_ * xs_).sum(1))
    say(f"    TC = {TCt}: corr(held, paper)^2 = {corr(held, paper) ** 2:.3f};  TC^2 = {TCt ** 2:.3f}")

# ------------------------------------------------------------------ 16
say("=" * 78)
say("CHECK 16. What two legs leave open; the product estimator (revision of 27 November 2026;")
say("          the remark that used the estimator was left out of the paper to keep it within 50 pages)")
Mm = 3_000_000
r12, r23, r13 = (rng3.uniform(-1, 1, Mm) for _ in range(3))
okm = 1 - r12 ** 2 - r23 ** 2 - r13 ** 2 + 2 * r12 * r23 * r13 > 0
r12, r23, r13 = r12[okm], r23[okm], r13[okm]
qq = (r13 - r12 * r23) / np.sqrt((1 - r12 ** 2) * (1 - r23 ** 2))
say(f"  uniform law over 3x3 correlation matrices (rejection sampling, accepted {okm.mean():.4f}; pi^2/16 = {math.pi ** 2 / 16:.4f})")
say(f"    partial correlation: mean {qq.mean():+.4f}, sd {qq.std():.4f} (uniform on [-1,1]: {1 / math.sqrt(3):.4f}); corr with a leg {corr(qq, r12):+.4f}; corr of squares {corr(qq ** 2, r12 ** 2):+.4f}, {corr(qq ** 2, r23 ** 2):+.4f}")
sel = (np.abs(r12 - 0.435) < 0.02) & (np.abs(r23 - 0.44) < 0.02)
say(f"    legs near (0.435, 0.440), n = {sel.sum()}: third correlation mean {r13[sel].mean():+.3f}, sd {r13[sel].std():.3f}; closed form mean {0.435 * 0.44:.3f}, sd {math.sqrt((1 - 0.435 ** 2) * (1 - 0.44 ** 2) / 3):.3f}")
for a_, b_ in ((0.435, 0.440), (math.sqrt(0.02), math.sqrt(0.15))):
    c_ = math.sqrt((1 - a_ ** 2) * (1 - b_ ** 2))
    say(f"  legs {a_:.3f}, {b_:.3f}: product {a_ * b_:.4f}; range [{a_ * b_ - c_:+.4f}, {a_ * b_ + c_:+.4f}]; a partial correlation of 0.02 shifts the correlation by {0.02 * c_ / (a_ * b_):.1%} of the product")
a_, b_ = math.sqrt(0.02), math.sqrt(0.15)
for n_ in (30, 2000):
    reps = 40000 if n_ == 30 else 4000
    S_ = rng3.normal(size=(reps, n_))
    F_ = a_ * S_ + math.sqrt(1 - a_ ** 2) * rng3.normal(size=(reps, n_))
    Yq = b_ * S_ + math.sqrt(1 - b_ ** 2) * rng3.normal(size=(reps, n_))
    def rc(U, V):
        U = U - U.mean(1, keepdims=True); V = V - V.mean(1, keepdims=True)
        return (U * V).sum(1) / np.sqrt((U * U).sum(1) * (V * V).sum(1))
    direct = rc(F_, Yq); prod = rc(F_, S_) * rc(S_, Yq)
    say(f"  restriction true, n = {n_}: standard error of the direct estimate {direct.std():.4f}, of the product of estimated legs {prod.std():.4f}; true value {a_ * b_:.4f}")
say(f"  observations needed to detect a partial correlation of 0.02 at two standard errors: {(2 / 0.02) ** 2:.0f}")
say(f"  stripped forecaster: r_2 / b = sqrt(kappa/(1-omega)) = {math.sqrt(0.2 / (1 - 0.9)):.3f} at kappa = 0.2, omega = 0.9 (exceeds 1 iff kappa > 1 - omega)")


# ------------------------------------------------------------------ 17
say("=" * 78)
say("CHECK 17. When the law's first factor holds: complete is not accurate; the budget, exactly (after the third review)")
rng4 = np.random.default_rng(20261128)


def book_trial(Jb, reps, kind):
    held, law, paper = [], [], []
    for _ in range(reps):
        if kind == "calibrated":                       # noisy forecast that is the conditional mean; long-only tilt
            al = rng4.normal(0, 0.05, Jb)
            xf = 0.2 * (al + rng4.normal(0, 0.10, Jb))             # E[alpha | signal] = 0.2 signal
            yb = np.maximum(xf, 0) - np.maximum(xf, 0).mean()
        elif kind == "fat tails, cap":                 # linear forecast of fat-tailed alphas is not the conditional mean
            al = 0.05 * rng4.standard_t(3, Jb) / math.sqrt(3)
            xf = 0.2 * (al + rng4.normal(0, 0.10, Jb))
            cap = np.quantile(np.abs(xf), 0.8)
            yb = np.clip(xf, -cap, cap)
        else:                                          # override: the book uses a second signal the forecast lacks
            a1 = rng4.normal(0, 0.05, Jb); a2 = rng4.normal(0, 0.03, Jb)
            al = a1 + a2
            xf = 0.2 * (a1 + rng4.normal(0, 0.10, Jb))
            yb = xf + 0.3 * (a2 + rng4.normal(0, 0.06, Jb)) * (np.linalg.norm(xf) / math.sqrt(Jb)) / 0.03
        TCv = xf @ yb / (np.linalg.norm(xf) * np.linalg.norm(yb))
        held.append(yb @ al / np.linalg.norm(yb)); paper.append(xf @ al / np.linalg.norm(xf)); law.append(TCv * paper[-1])
    return np.mean(held), np.mean(law), np.mean(paper)


for kind in ("calibrated", "fat tails, cap", "override"):
    h_, l_, p_ = book_trial(500, 4000, kind)
    say(f"  {kind:15s} J = 500: held {h_:.3f};  TC x paper {l_:.3f};  paper {p_:.3f}")
say("  budget K/tau_m = 0.05 split over J names: mean of IR*^2 = sum kappa/(1-kappa) = K/tau_m for every J")
for Jn in (1, 2, 50):
    ta = 0.05 / Jn; kap = ta / (1 + ta)
    Nn_ = rng4.normal(size=(400_000, Jn)); sg_ = Nn_ + rng4.normal(size=(400_000, Jn)) / math.sqrt(ta)
    xv = kap * sg_
    say(f"    J = {Jn:2d}: sum kappa = {Jn * kap:.4f};  sum kappa/(1-kappa) = {Jn * kap / (1 - kap):.4f};  simulated mean of IR*^2 = {(xv ** 2 / (1 - kap)).sum(1).mean():.4f}")
say(f"  partial correlation of -0.217 on 8,692 events: {0.217 * math.sqrt(8692 - 3):.1f} standard errors if independent; {0.217 * math.sqrt(869 - 3):.1f} if a tenth are")

with open("checks_output.txt", "w") as fh:
    fh.write("\n".join(OUT) + "\n")
