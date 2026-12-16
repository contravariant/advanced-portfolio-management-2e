#!/usr/bin/env python3
"""Numerical checks of 'An Integrated Theory of Alpha in Fundamental Investing'.

Each block prints a closed form from the paper next to an independent
computation (exact enumeration, linear algebra, or Monte Carlo with a fixed
seed).  These are checks of algebra.  They are not evidence about markets.
"""
import math
import numpy as np

rng = np.random.default_rng(20261127)
OUT = []


def say(*a):
    s = " ".join(str(x) for x in a)
    OUT.append(s)
    print(s)


def corr(x, y):
    return float(np.corrcoef(x, y)[0, 1])


def slope(y, x):
    return float(np.cov(x, y)[0, 1] / np.var(x, ddof=1))


# ---------------------------------------------------------------- calibration
P0 = 55.0            # price, dollars
sN = 10.0            # sd of the market's error N = v - m
sQ, sA = 3.0, 6.0    # sd of the part of N she has found; sd of her own error
sPsi = 1.5           # sd of priced pressure
HL_REC = 12.0        # months for public news to double the market's precision
HL_PSI = 6.0         # half-life of pressure, months
phi = 0.5 ** (1.0 / HL_PSI)


def rho(h):
    return h / (HL_REC + h)


def delta(h):
    return 1.0 - phi ** h


def shares(h):
    r, d = rho(h), delta(h)
    truth = r * r * sN ** 2
    noise = r * (1 - r) * sN ** 2
    decay = d * d * sPsi ** 2
    flows = (1 - phi ** (2 * h)) * sPsi ** 2
    tot = truth + noise + decay + flows
    return np.array([truth, noise, decay, flows]) / tot, tot


b = sQ ** 2 / (sQ ** 2 + sA ** 2)
kappa = b * sQ ** 2 / sN ** 2
say("=" * 78)
say("CALIBRATION")
say(f"  reliability b = {b:.4f}   coverage = {sQ**2/sN**2:.4f}   kappa = {kappa:.4f}")
for h in (1, 3, 12, 36, 60):
    sh, tot = shares(h)
    nu = sh[0] + sh[1]
    say(f"  h={h:>2}: rho={rho(h):.4f} delta={delta(h):.4f} Var(R)={tot:8.3f} nu={nu:.4f} "
        f"shares truth/noise/decay/flows = {sh[0]:.4f} {sh[1]:.4f} {sh[2]:.4f} {sh[3]:.4f}")

# ------------------------------------------------------------------ CHECK 1
say("=" * 78)
say("CHECK 1. Proposition 1 (two sources, who pays): tree with heterogeneous priors")
T, I = 5, 6
a = rng.uniform(0.5, 3.0, size=I)
lam = 1.0 / a.sum()
nbar = 4.0
pi = lam * nbar
w = a * lam
Pr = {i: [rng.uniform(0.2, 0.8, size=t + 1) for t in range(T)] for i in range(I + 1)}
vT = np.array([80.0 + 9.0 * k + rng.normal(0, 3) for k in range(T + 1)])
u = [rng.normal(0, 1.5, size=t + 1) for t in range(T)]


def E(i, t, X):
    return Pr[i][t] * X[1:t + 2] + (1 - Pr[i][t]) * X[0:t + 1]


def Ebar(t, X):
    return sum(w[i] * E(i, t, X) for i in range(I))


p = [None] * (T + 1)
p[T] = vT.copy()
for t in range(T - 1, -1, -1):
    p[t] = Ebar(t, p[t + 1]) - pi + lam * u[t]
e1 = e2 = e3 = e4 = 0.0
for t in range(T):
    for i in range(I + 1):
        alpha = E(i, t, p[t + 1]) - p[t] - pi
        dis = E(i, t, p[t + 1]) - Ebar(t, p[t + 1])
        e1 = max(e1, np.max(np.abs(alpha - (dis - lam * u[t]))))
    tot = sum(w[i] * (E(i, t, p[t + 1]) - p[t] - pi) for i in range(I))
    e2 = max(e2, np.max(np.abs(tot + lam * u[t])))
    pos = [a[i] * (E(i, t, p[t + 1]) - p[t]) for i in range(I)]
    act = [a[i] * (E(i, t, p[t + 1]) - Ebar(t, p[t + 1])) for i in range(I)]
    e3 = max(e3, max(np.max(np.abs(pos[i] - (w[i] * (nbar - u[t]) + act[i]))) for i in range(I)))
    e4 = max(e4, np.max(np.abs(sum(act))))
say(f"  max |alpha^i - (D^i[p'] - lam u)|              = {e1:.1e}")
say(f"  max |sum_i w_i alpha^i + lam u|                = {e2:.1e}")
say(f"  max |n_i - (w_i(nbar-u) + a_i D^i[p'])|        = {e3:.1e}")
say(f"  max |sum_i a_i D^i[p']|  (active positions)    = {e4:.1e}")

# ------------------------------------------------------------------ CHECK 2
say("=" * 78)
say("CHECK 2. Proposition 3.2 by exact backward induction (no conjectured form)")
# Binary payoff, one public binary signal a period, Bayesian market; the inelastic
# position is a symmetric two-state chain, so E[u'|u] = phi u exactly.
Tn, vL, vH, p0, acc2 = 10, 40.0, 70.0, 0.4, 0.65
lam2, q_stay, pi2, uscale = 0.37, 0.9, 0.21, 1.3
ph2 = 2 * q_stay - 1
Lam2 = lam2 / (1 - ph2)


def post(g, t):
    lh = p0 * acc2 ** g * (1 - acc2) ** (t - g)
    ll = (1 - p0) * (1 - acc2) ** g * acc2 ** (t - g)
    return lh / (lh + ll)


def mval(g, t):
    return vL + (vH - vL) * post(g, t)


price = {}
for g in range(Tn):                       # date T-1: next price is the payoff
    for ui in (-1, 1):
        price[(Tn - 1, g, ui)] = mval(g, Tn - 1) - pi2 + lam2 * ui * uscale
for t in range(Tn - 2, -1, -1):
    for g in range(t + 1):
        pg = post(g, t) * acc2 + (1 - post(g, t)) * (1 - acc2)      # P(next signal good)
        for ui in (-1, 1):
            ev = 0.0
            for gg, pr in ((g + 1, pg), (g, 1 - pg)):
                for uj in (-1, 1):
                    pu = q_stay if uj == ui else 1 - q_stay
                    ev += pr * pu * price[(t + 1, gg, uj)]
            price[(t, g, ui)] = ev - pi2 + lam2 * ui * uscale
worst = 0.0
for (t, g, ui), pv in price.items():
    k = Tn - t
    worst = max(worst, abs(pv - (mval(g, t) - k * pi2 + Lam2 * (1 - ph2 ** k) * ui * uscale)))
say(f"  max |p - (m - (T-t)pi + Lambda(1-phi^(T-t))u)| over {len(price)} nodes: {worst:.1e}")
say(f"  coefficient on u: {Lam2*(1-ph2**10):.4f} ten dates out, Lambda = {Lam2:.4f}")

# ------------------------------------------------------------------ CHECK 3
say("=" * 78)
say("CHECK 3. Theorem 1 (anatomy of the horizon return) and Theorem 3 (forecast quality), h=12")
n = 4_000_000
h = 12
r, d = rho(h), delta(h)
Q = rng.normal(0, sQ, n)
Qp = rng.normal(0, math.sqrt(sN ** 2 - sQ ** 2), n)
N = Q + Qp
epsA = rng.normal(0, sA, n)
s_eta = sN * math.sqrt((1 - r) / r)          # sd of the noise in the horizon's public news
eta = rng.normal(0, s_eta, n)
Psi = rng.normal(0, sPsi, n)
xi = rng.normal(0, sPsi * math.sqrt(1 - phi ** (2 * h)), n)
truth, noise, decay, flows = r * N, r * eta, -d * Psi, xi
R = truth + noise + decay + flows
sh, tot = shares(h)
nu = sh[0] + sh[1]
emp = np.array([np.var(c) for c in (truth, noise, decay, flows)]) / np.var(R)
say(f"  variance shares, closed form : {sh.round(4)}   nu = {nu:.4f}")
say(f"  variance shares, simulated   : {emp.round(4)}   Var(R) {np.var(R):.3f} vs {tot:.3f}")
say(f"  check nu*rho, nu*(1-rho), (1-nu)*delta/2, (1-nu)*(1-delta/2): "
    f"{nu*r:.4f} {nu*(1-r):.4f} {(1-nu)*d/2:.4f} {(1-nu)*(1-d/2):.4f}")

# her information: view on N, a signal on the noise, a signal on the flows; she knows Psi
dview = Q + epsA                              # raw view s - m
x = b * dview                                 # calibrated view
k_eta, k_f = 0.05, 0.05


def signal_with_r2(target, k):
    """Return E[target | signal] for a signal whose R^2 about target is k."""
    sd = target.std()
    z = target + rng.normal(0, sd * math.sqrt((1 - k) / k), target.size)
    return k * z


f_eta = signal_with_r2(eta, k_eta)
f_xi = signal_with_r2(xi, k_f)
say(f"  kappa = Var(x)/Var(N): closed {kappa:.4f}  simulated {np.var(x)/np.var(N):.4f};"
    f"  slope of N on raw view {slope(N, dview):.4f} (b = {b:.4f})")
cases = [
    ("research only (knows m, ignores pressure)", r * x, nu * r * kappa),
    ("research + pressure in place", r * x - d * Psi, nu * r * kappa + (1 - nu) * d / 2),
    ("all four cells", r * x + r * f_eta - d * Psi + f_xi,
     nu * (r * kappa + (1 - r) * k_eta) + (1 - nu) * (d / 2 + (1 - d / 2) * k_f)),
]
for name, f, ic2 in cases:
    say(f"  {name:<42}: IC^2 closed {ic2:.5f}  simulated {corr(f, R)**2:.5f}  "
        f"calibration slope {slope(R, f):.3f}")

# ------------------------------------------------------------------ CHECK 4
say("=" * 78)
say("CHECK 4. Theorem 2 (alpha of a position): the gap and its composition, h=12")
G = dview - Psi                               # raw gap: valuation less premium less price
VG = sQ ** 2 + sA ** 2 + sPsi ** 2
wQ, wA, wP = sQ ** 2 / VG, sA ** 2 / VG, sPsi ** 2 / VG
c = r * wQ + d * wP
say(f"  shares of the raw gap (truth found, own error, pressure): {wQ:.4f} {wA:.4f} {wP:.4f}")
say(f"  E[Q|G], E[eps|G], E[-Psi|G] slopes simulated: {slope(Q, G):.4f} {slope(epsA, G):.4f} {slope(-Psi, G):.4f}")
say(f"  closure coefficient c = rho*wQ + delta*wP: closed {c:.4f}  simulated slope of R on G {slope(R, G):.4f}")
ic2_gap = c * c * VG / tot
say(f"  IC^2 of the gap: closed {ic2_gap:.5f}  simulated {corr(G, R)**2:.5f}")
say(f"  dollar example: valuation 65, price 55, gap 10 -> truth {10*wQ:.2f}, own error {10*wA:.2f}, "
    f"pressure {10*wP:.2f}; alpha {10*c:.2f} = {100*10*c/P0:.1f}% of price")
say(f"  same gap, pressure identified at -3: view part {b*r*(10-3):.2f} + pressure part {d*3:.2f} "
    f"= {b*r*7 + d*3:.2f}")
# partial identification: noisy signal z of Psi with R^2 kP
for kP in (0.0, 0.5, 1.0):
    if kP == 0.0:
        Psi_hat = np.zeros(n)
    elif kP == 1.0:
        Psi_hat = Psi
    else:
        Psi_hat = signal_with_r2(Psi, kP)
    se2 = (1 - kP) * sPsi ** 2
    cc = (r * sQ ** 2 + d * se2) / (sQ ** 2 + sA ** 2 + se2)
    f = -d * Psi_hat + cc * (G + Psi_hat)
    ic2 = (d * d * kP * sPsi ** 2 + cc * cc * (sQ ** 2 + sA ** 2 + se2)) / tot
    say(f"  identified share of pressure {kP:.1f}: c = {cc:.4f}; IC^2 closed {ic2:.5f} simulated "
        f"{corr(f, R)**2:.5f}; slope {slope(R, f):.3f}")
# reference point = published consensus: W priced, pays nothing
sW = 5.0
W = rng.normal(0, sW, n)
raw_pub = dview + W
say(f"  published consensus as reference (sd of priced gap {sW}): slope of R on raw view closed "
    f"{r*sQ**2/(sQ**2+sA**2+sW**2):.4f} simulated {slope(R, raw_pub):.4f}")

# ------------------------------------------------------------------ CHECK 5
say("=" * 78)
say("CHECK 5. Recognition: binary example, profile, and the slope-by-horizon estimator")
# binary: claim pays 120 or 80; market at even odds; analyst at 65%; signal right 75% of the time
pm, pa, acc = 0.5, 0.65, 0.75
post_good = pm * acc / (pm * acc + (1 - pm) * (1 - acc))
post_bad = pm * (1 - acc) / (pm * (1 - acc) + (1 - pm) * acc)
price0 = 80 + 40 * pm
pg, pb = 80 + 40 * post_good, 80 + 40 * post_bad
prob_good_A = pa * acc + (1 - pa) * (1 - acc)
exp_price_A = prob_good_A * pg + (1 - prob_good_A) * pb
view = 80 + 40 * pa - price0
say(f"  binary: view {view:.2f}, expected price change {exp_price_A-price0:.2f}, share "
    f"{(exp_price_A-price0)/view:.4f}; (2*acc-1)^2 = {(2*acc-1)**2:.4f}")
# sequential public signals about a fixed fact
m_paths = 2_000_000
Hs = [1, 3, 6, 12, 24, 60]
Qs = rng.normal(0, sQ, m_paths)
Ns = Qs + rng.normal(0, math.sqrt(sN ** 2 - sQ ** 2), m_paths)
raw = Qs + rng.normal(0, sA, m_paths)
tau_m = 1 / sN ** 2
iota = tau_m / HL_REC
Hmax = max(Hs)
ysum = np.zeros(m_paths)
psi_t = rng.normal(0, sPsi, m_paths)
psi0 = psi_t.copy()
res = {}
for j in range(1, Hmax + 1):
    ysum += Ns + rng.normal(0, 1 / math.sqrt(iota), m_paths)     # public signal y_j - m = N + noise
    psi_t = phi * psi_t + rng.normal(0, sPsi * math.sqrt(1 - phi ** 2), m_paths)
    if j in Hs:
        dm = (iota * ysum) / (tau_m + iota * j)                  # m_{t+j} - m_t
        Rj = dm + psi_t - psi0
        res[j] = (slope(Rj, raw), np.var(Rj), slope(Rj, -psi0))
        if j == 12:
            comps = (rho(j) * Ns, dm - rho(j) * Ns, -delta(j) * psi0, psi_t - phi ** j * psi0)
            path_sh = np.array([np.var(c_) for c_ in comps]) / np.var(Rj)
            path_cc = max(abs(corr(comps[i_], comps[k_])) for i_ in range(4) for k_ in range(i_))
            R12, psi12 = Rj.copy(), psi_t.copy()
            ysum12 = ysum.copy()
    if j == 24:
        dm24 = (iota * ysum) / (tau_m + iota * j)
        dm12 = (iota * ysum12) / (tau_m + iota * 12)
        Rnext = (dm24 - dm12) + psi_t - psi12                    # return over months 12..24
        acov12 = float(np.cov(R12, Rnext)[0, 1])
for j in Hs:
    sl, vr, sp = res[j]
    say(f"  h={j:>2}: slope of R on raw view {sl:.4f} (b*rho_h = {b*rho(j):.4f});  "
        f"slope on -Psi {sp:.4f} (delta_h = {delta(j):.4f});  Var(R) {vr:.2f} vs {shares(j)[1]:.2f}")
say(f"  so rho_h = slope_h / slope at resolution, and b = slope at resolution ({b:.2f})")
say(f"  components built from the simulated paths, h=12: shares {path_sh.round(4)}; "
    f"largest correlation between components {path_cc:.4f}")
say(f"  autocovariance of adjacent 12-month returns: simulated {acov12:.3f}; "
    f"closed -delta^2 sigma_Psi^2 = {-(delta(12)**2)*sPsi**2:.3f}")

# ------------------------------------------------------------------ CHECK 6
say("=" * 78)
say("CHECK 6. Measuring kappa against a published consensus (release window: rho = 1)")
n6 = 4_000_000
sW6, sN6 = 5.0, math.sqrt(75.0)               # priced share omega = 25/100
N6 = rng.normal(0, sN6, n6)
W6 = rng.normal(0, sW6, n6)
S6 = W6 + N6
kap6 = 0.2
sa6 = sN6 * math.sqrt((1 - kap6) / kap6)
x6 = kap6 * (N6 + rng.normal(0, sa6, n6))
Y6 = N6 + rng.normal(0, math.sqrt(276.5625), n6)   # release return: news plus unrelated moves
omega = sW6 ** 2 / (sW6 ** 2 + sN6 ** 2)
bleg = corr(S6, Y6)
for name, F in (("priced gap only  F = W", W6), ("plug-in          F = W + x", W6 + x6), ("stripped         F = x", x6)):
    a_ = corr(F, S6)
    r_ = corr(F, Y6)
    tau = r_ / (a_ * bleg)
    load = np.cov(F, Y6)[0, 1] / np.cov(S6, Y6)[0, 1]
    say(f"  {name:<28}: a={a_:.3f} r={r_:.3f} tau={tau:.3f} tau*a^2={tau*a_*a_:.3f} "
        f"Cov(F,Y)/Cov(S,Y)={load:.3f}")
say(f"  b = corr(S,Y) = {bleg:.3f}; omega = {omega:.2f}; kappa = {kap6:.2f}; "
    f"closed forms: plug-in a^2 = {omega + kap6*(1-omega):.3f}, r = kappa*b/a = "
    f"{kap6*0.4/math.sqrt(omega + kap6*(1-omega)):.3f}; stripped r = b*sqrt(kappa/(1-omega)) = "
    f"{0.4*math.sqrt(kap6/(1-omega)):.3f}")
a_d, b_d, r_d = 0.435, 0.440, 0.016
tau_d = r_d / (a_d * b_d)
say(f"  reported sample: a={a_d}, b={b_d}, r={r_d}: product {a_d*b_d:.3f}, tau={tau_d:.3f}, "
    f"tau*a^2={tau_d*a_d**2:.4f}, a^2={a_d**2:.3f}")

# ------------------------------------------------------------------ CHECK 7
say("=" * 78)
say("CHECK 7. Proposition 4 (book): IR = TC* IR*, the overlay identity, attainable ratio")
J = 40
A_ = rng.normal(size=(J, J))
Sig = A_ @ A_.T / J + 0.5 * np.eye(J)
alpha = rng.normal(0, 0.05, J)
wstar = np.linalg.solve(Sig, alpha)
IRstar = math.sqrt(alpha @ wstar)


def IR(wv):
    return float(wv @ alpha / math.sqrt(wv @ Sig @ wv))


def cor_b(u_, v_):
    return float(u_ @ Sig @ v_ / math.sqrt((u_ @ Sig @ u_) * (v_ @ Sig @ v_)))


alpha_hat = alpha * rng.uniform(0.2, 1.8, J) + rng.normal(0, 0.03, J)     # her forecasts
what = np.linalg.solve(Sig, alpha_hat)                                     # paper book
wheld = np.clip(what, -0.6 * np.abs(what).max(), 0.3 * np.abs(what).max()) + rng.normal(0, 0.02, J)
TCs = cor_b(wheld, wstar)
TC = cor_b(wheld, what)
beta = (wheld @ Sig @ what) / (what @ Sig @ what)
dd = wheld - beta * what
say(f"  IR(held) {IR(wheld):.4f} = TC* x IR* = {TCs:.4f} x {IRstar:.4f} = {TCs*IRstar:.4f}")
say(f"  IR(held) {IR(wheld):.4f} = TC IR(paper) + sqrt(1-TC^2) IR(overlay) = "
    f"{TC:.4f} x {IR(what):.4f} + {math.sqrt(1-TC**2):.4f} x {IR(dd):.4f} = "
    f"{TC*IR(what) + math.sqrt(1-TC**2)*IR(dd):.4f};  product alone {TC*IR(what):.4f}")
say(f"  bound: IR(overlay)^2 {IR(dd)**2:.4f} <= IR*^2 - IR(paper)^2 = {IRstar**2 - IR(what)**2:.4f}")
# attainable ratio for independent bets with calibrated forecasts
J2, ic2, reps = 30, 0.0084, 200_000
f = rng.normal(0, math.sqrt(ic2), size=(reps, J2))
irs2 = (f ** 2).sum(axis=1) / (1 - ic2)
say(f"  E[IR*^2], {J2} independent bets with IC^2={ic2}: simulated {irs2.mean():.4f}, "
    f"closed J IC^2/(1-IC^2) = {J2*ic2/(1-ic2):.4f}; sqrt = {math.sqrt(J2*ic2/(1-ic2)):.3f}")
# research budget: sum over names of tau_a/tau_m is K/tau_m however K is split
K_over_tm = 0.05
for Jn in (1, 5, 50):
    kap = (K_over_tm / Jn) / (1 + K_over_tm / Jn)
    say(f"  budget K/tau_m = {K_over_tm} over {Jn:>2} names: sum kappa = {Jn*kap:.4f}, "
        f"sum kappa/(1-kappa) = {Jn*kap/(1-kap):.4f}")

# ------------------------------------------------------------------ CHECK 8
say("=" * 78)
say("CHECK 8. Value of a forecast to a risk-limited investor")
gam = 2.0
fq = r * x - d * Psi                          # forecast with research and pressure
V = np.var(R - fq)
pos = fq / (gam * V)
ce = np.mean(pos * R - 0.5 * gam * pos ** 2 * V)
ic2 = nu * r * kappa + (1 - nu) * d / 2      # closed form, Theorem 3.3
say(f"  certainty equivalent simulated {ce:.5f}; closed (1/2gamma) IC^2/(1-IC^2) = "
    f"{ic2/(1-ic2)/(2*gam):.5f};  expected P&L {np.mean(pos*R):.5f} against (1/gamma) IC^2/(1-IC^2) = "
    f"{ic2/(1-ic2)/gam:.5f}")
say(f"  realized alpha as a covariance: mean(pos*R) {np.mean(pos*R):.5f}  Cov(pos,R) {np.cov(pos,R)[0,1]:.5f}")

# ------------------------------------------------------------------ CHECK 9
say("=" * 78)
say("CHECK 9. Worked numbers quoted in the text")
sh12, tot12 = shares(12)
nu12 = sh12[0] + sh12[1]
say(f"  12 months: shares {np.round(100*sh12,1)} %, nu {nu12:.3f}, sd of R {math.sqrt(tot12):.2f} "
    f"({100*math.sqrt(tot12)/P0:.1f}% of price)")
say(f"  research IC^2 {nu12*rho(12)*kappa:.4f} (IC {math.sqrt(nu12*rho(12)*kappa):.3f}); "
    f"pressure in place {sh12[2]:.4f} (IC {math.sqrt(sh12[2]):.3f}); "
    f"both {nu12*rho(12)*kappa+sh12[2]:.4f} (IC {math.sqrt(nu12*rho(12)*kappa+sh12[2]):.3f})")
for kk in (0.05, 0.10):
    say(f"  knowing {int(100*kk)}% of the noise: {sh12[1]*kk:.4f}; of the flows: {sh12[3]*kk:.4f}")
for hh in (1, 12, 60):
    s_, t_ = shares(hh)
    say(f"  h={hh:>2}: truth {100*s_[0]:.1f}% noise {100*s_[1]:.1f}% decay {100*s_[2]:.1f}% flows {100*s_[3]:.1f}%;"
        f" research IC {math.sqrt(s_[0]*kappa):.3f}")
ic2r = nu12 * rho(12) * kappa
for Jn, tc in ((30, 1.0), (30, 0.6)):
    say(f"  book of {Jn} names, research only: attainable {math.sqrt(Jn*ic2r/(1-ic2r)):.3f} "
        f"({math.sqrt(Jn*0.0084/0.9916):.3f} from the rounded inputs printed in Example 3.3); "
        f"at TC*={tc}: {tc*math.sqrt(Jn*ic2r/(1-ic2r)):.2f}")
say(f"  at resolution (rho=nu=1): IC = sqrt(kappa) = {math.sqrt(kappa):.3f}; 30 names: "
    f"{math.sqrt(30*kappa/(1-kappa)):.2f}")
say(f"  overlay example: IR*=2, paper 0.8, TC 0.6: product {0.6*0.8:.2f}; overlay +-0.3 moves it by "
    f"{math.sqrt(1-0.36)*0.3:.2f}")

# ------------------------------------------------------------------ CHECK 10
say("=" * 78)
say("CHECK 10. Conditions and limits raised in review")
# (i) limits of the shares
def shares_gen(h_, sN_, sP_, H_, hl_):
    r_ = h_ / (H_ + h_); ph_ = 0.5 ** (1.0 / hl_); d_ = 1 - ph_ ** h_
    c_ = np.array([r_ * r_ * sN_**2, r_ * (1 - r_) * sN_**2, d_ * d_ * sP_**2, (1 - ph_**(2*h_)) * sP_**2])
    return c_ / c_.sum()
short = shares_gen(1e-4, sN, sPsi, HL_REC, HL_PSI)
lim_short = (sN**2 / HL_REC) / (sN**2 / HL_REC + 2 * abs(math.log(phi)) * sPsi**2)
long_ = shares_gen(1e6, sN, sPsi, HL_REC, HL_PSI)
say(f"  short horizon: noise share {short[1]:.4f}; limit (sN^2/H)/(sN^2/H + 2|ln phi| sPsi^2) = {lim_short:.4f}")
say(f"  long horizon: truth share {long_[0]:.4f}; limit sN^2/(sN^2 + 2 sPsi^2) = {sN**2/(sN**2+2*sPsi**2):.4f}")
say("  fast recognition, large persistent pressure (sN 10, sPsi 10, H 1, half-life 100): truth share "
    + " ".join(f"{shares_gen(h_, 10, 10, 1, 100)[0]:.3f}" for h_ in (1, 3, 12, 36, 120, 600))
    + "  at h = 1, 3, 12, 36, 120, 600")
say("  news share nu_h in the calibration: "
    + " ".join(f"{sum(shares(h_)[0][:2]):.4f}" for h_ in (1, 3, 12, 36, 120)) + "  at h = 1, 3, 12, 36, 120")
# (ii) a catalyst of her own: the part she has found is recognized at its own rate
nn = 2_000_000
Q2 = rng.normal(0, sQ, nn); Qp2 = rng.normal(0, math.sqrt(sN**2 - sQ**2), nn)
x2 = b * (Q2 + rng.normal(0, sA, nn))
dPsi2 = -delta(12) * rng.normal(0, sPsi, nn) + rng.normal(0, sPsi * math.sqrt(1 - phi**24), nn)
for rq in (0.5, 1.0, 0.1):
    rp = (0.5 * sN**2 - rq * sQ**2) / (sN**2 - sQ**2)            # keeps the overall share at 0.50
    eq = rng.normal(0, sQ * math.sqrt((1 - rq) / rq), nn) if rq < 1 else np.zeros(nn)
    ep = rng.normal(0, math.sqrt(sN**2 - sQ**2) * math.sqrt((1 - rp) / rp), nn)
    R2 = rq * (Q2 + eq) + rp * (Qp2 + ep) + dPsi2
    base = sum(shares(12)[0][:1]) * kappa
    say(f"  recognition of her part {rq:.2f}: IC^2 simulated {corr(x2, R2)**2:.4f}; "
        f"nu rho kappa (rho_Q/rho)^2 = {base*(rq/0.5)**2:.4f}; slope of R on x {slope(R2, x2):.3f}")
# (iii) a valuation anchored on the price has no pressure in its gap
Gp = Q + epsA                                   # valuation = price-implied value + what she found + error
say(f"  price-anchored valuation: slope of R on the gap {slope(R, Gp):.4f} (rho*beta = {r*b:.4f}); "
    f"slope of -Psi on the gap {slope(-Psi, Gp):.4f}")
# (iv) benchmark that conditions on pressure
Rb = R + d * Psi
vb = r * sN**2 + d * (2 - d) * sPsi**2
say(f"  benchmark conditioning on pressure: Var {np.var(Rb):.3f} vs {vb:.3f}; research IC^2 "
    f"{corr(r*x, Rb)**2:.5f} vs rho^2 kappa sN^2/Var = {r*r*kappa*sN**2/vb:.5f}")
# (v) resolution: all pressure in place decays and none arrives
Rres = N - Psi
say(f"  return to the payoff date: Var {np.var(Rres):.2f} vs sN^2 + sPsi^2 = {sN**2+sPsi**2:.2f}; "
    f"IC^2 of the view {corr(x, Rres)**2:.4f} vs kappa sN^2/(sN^2+sPsi^2) = {kappa*sN**2/(sN**2+sPsi**2):.4f}; "
    f"30 names: {math.sqrt(30*(kappa*sN**2/(sN**2+sPsi**2))/(1-kappa*sN**2/(sN**2+sPsi**2))):.3f} "
    f"(pressure aside {math.sqrt(30*kappa/(1-kappa)):.3f})")
# (vi) estimators when only the price is seen
say(f"  views against the price: slope at resolution {slope(Rres, G):.4f} (wQ+wPsi = {wQ+wP:.4f}); "
    f"slope ratio at 12 months {slope(R, G)/slope(Rres, G):.3f} (c_h/(wQ+wPsi) = {c/(wQ+wP):.3f}; rho = {r})")
say(f"  views against the market's belief: slope at resolution {slope(Rres, dview):.4f} (beta {b}); "
    f"ratio at 12 months {slope(R, dview)/slope(Rres, dview):.3f}")
# (vii) kappa-hat for a forecaster who cannot see what is priced
k0 = (sW6**2 + sN6**2) / (sW6**2 + sN6**2 + sa6**2)
Fblind = k0 * (S6 + rng.normal(0, sa6, n6))
say(f"  blind calibrated forecaster: Cov(F,Y)/Cov(S,Y) = {np.cov(Fblind, Y6)[0,1]/np.cov(S6, Y6)[0,1]:.3f} "
    f"against kappa = {kap6}; her R^2 about N is {corr(Fblind, N6)**2:.3f}")
psi_c = 0.4
Y6b = psi_c * N6 + rng.normal(0, 5.0, n6)
say(f"  reaction coefficient 0.4: Cov(S,Y) {np.cov(S6, Y6b)[0,1]:.2f} vs psi sN^2 = {psi_c*sN6**2:.2f}; "
    f"kappa-hat of the plug-in forecaster {np.cov(W6 + x6, Y6b)[0,1]/np.cov(S6, Y6b)[0,1]:.3f}")
# (viii) the noise share of her forecast of the announced surprise
surprise = N + eta
say(f"  R^2 of her forecast of the noise against the announced surprise: {corr(f_eta, surprise)**2:.4f} "
    f"vs (1-rho) kappa_eta = {(1-r)*k_eta:.4f}")
# (ix) a pressure estimate with classical measurement error
Pmeas = Psi + rng.normal(0, sPsi, n)
say(f"  slope of R on -Psi-hat: conditional expectation {slope(R, -signal_with_r2(Psi, 0.5)):.3f} "
    f"(delta {d}); truth plus measurement error of equal variance {slope(R, -Pmeas):.3f}")
# (x) reliability when her error shares the market's error
for sq_, sa_ in ((3.0, 6.0), (6.0, 3.0)):
    cq = -0.5 * sq_ * sa_
    say(f"  sigma_Q {sq_}, sigma_a {sa_}: beta {sq_**2/(sq_**2+sa_**2):.2f} -> "
        f"{(sq_**2+cq)/(sq_**2+sa_**2+2*cq):.2f} with correlation -0.5 between her error and what she found")
# (xi) research budget at twelve months, to first order
for Jn in (1, 50):
    ka = (0.05 / Jn) / (1 + 0.05 / Jn)
    i2 = nu * r * ka
    say(f"  budget over {Jn:>2} names at 12 months: sum IC^2/(1-IC^2) = {Jn*i2/(1-i2):.5f}")
# (xii) stated alphas overstated threefold
stated = 3 * (r * x - d * Psi)
say(f"  stated alphas three times too large: slope {slope(R, stated):.3f}, correlation^2 "
    f"{corr(stated, R)**2:.4f}, Var(stated)/Var(R) {np.var(stated)/np.var(R):.3f}")

# ------------------------------------------------------------------ CHECK 11
say("=" * 78)
say("CHECK 11. Statements added after the second review")
# (i) the news share rises throughout exactly when H_rho >= 2/|ln phi|
hgrid = np.exp(np.linspace(math.log(1e-3), math.log(1e4), 4000))
agree = 0
ndraw = 4000
mono_n = 0
worst_ratio = 0.0
for _ in range(ndraw):
    H_ = math.exp(rng.uniform(math.log(0.2), math.log(200)))
    hl_ = math.exp(rng.uniform(math.log(0.1), math.log(200)))
    sp2 = math.exp(rng.uniform(math.log(0.01), math.log(4)))          # sigma_Psi^2 / sigma_N^2
    ph_ = 0.5 ** (1 / hl_)
    r_ = hgrid / (H_ + hgrid); d_ = 1 - ph_ ** hgrid
    nu_ = r_ / (r_ + 2 * d_ * sp2)
    mono = bool(np.all(np.diff(nu_) >= -1e-12))
    crit = H_ * abs(math.log(ph_)) >= 2
    agree += (mono == crit); mono_n += mono
    best = hgrid[np.argmax(r_ * nu_ / hgrid)]
    worst_ratio = max(worst_ratio, best / H_)
say(f"  news share monotone in {mono_n} of {ndraw} random draws; criterion H|ln phi| >= 2 agrees in {agree}")
say(f"  calibration: H|ln phi| = {HL_REC*abs(math.log(phi)):.2f}; 2/|ln phi| = {2/abs(math.log(phi)):.1f} months")
say(f"  maximizer of rho nu / h, as a multiple of H: largest over the draws {worst_ratio:.3f}")
# (ii) conditioning benchmark with half the pressure identified
kP = 0.5
Psi_hat = signal_with_r2(Psi, kP)
se2 = (1 - kP) * sPsi ** 2
coef = r * sQ**2 / (sQ**2 + sA**2 + se2)
X = np.column_stack([G + Psi_hat, Psi_hat])
bhat = np.linalg.lstsq(X, R + d * Psi, rcond=None)[0]
say(f"  conditioning benchmark, half the pressure identified: coefficients {bhat.round(4)}; "
    f"rho sQ^2/(sQ^2+sA^2+se^2) = {coef:.4f}; c_h of (10) = {(r*sQ**2 + d*se2)/(sQ**2+sA**2+se2):.4f}")
# (iii) shares of truth and noise when her part is recognized in full
rq, rp = 1.0, (0.5 * sN**2 - sQ**2) / (sN**2 - sQ**2)
truth_v = rq**2 * sQ**2 + rp**2 * (sN**2 - sQ**2)
noise_v = rp * (1 - rp) * (sN**2 - sQ**2)
say(f"  her part recognized in full: truth share {truth_v/tot:.3f}, noise share {noise_v/tot:.3f} "
    f"(uniform recognition: {sh[0]:.3f} each)")
# (iv) the calibration slope corrects scale, not composition
wrong = r * dview - d * Psi                    # raw view used unshrunk
sl = slope(R, wrong)
say(f"  stated alpha with the raw view unshrunk: slope {sl:.3f}; correlation of the rescaled forecast with alpha "
    f"{corr(wrong, r*x - d*Psi):.3f}; IC^2 {corr(wrong, R)**2:.4f} against {corr(r*x - d*Psi, R)**2:.4f}")
# (v) autocorrelation of adjacent twelve-month returns in the calibration
v2 = (rho(24) - rho(12)) * sN**2 + 2 * delta(12) * sPsi**2
say(f"  autocorrelation of adjacent 12-month returns: {-(delta(12)**2)*sPsi**2/math.sqrt(tot*v2):.3f}")

with open(__file__.replace("verify_theory.py", "checks_output.txt"), "w") as fh:
    fh.write("\n".join(OUT) + "\n")
