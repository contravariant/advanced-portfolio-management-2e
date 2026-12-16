#!/usr/bin/env python3
"""Recomputes every number in the revised section 14.2.7 ("Duration-Induced
Beauty Contests, Catalysts, and Reflexivity", version of 2026-12-12 written
after the editorial review) and in the converted table of "Bogle's
Decomposition".  Formulas in the text are also checked against direct
recursions that do not use them.  Run: python3 -I check_numbers.py"""
ok = True; n = 0
def chk(name, value, target, tol):
    global ok, n
    good = abs(value - target) <= tol
    ok &= good; n += 1
    print(f"{'ok  ' if good else 'FAIL'} {name:66s} {value:.6g}  (text: {target})")

# ---- the example stock: P/E 20, payout 1/2, g 4%, m 6.6% -------------------
kappa, g, m, cash = 0.5, 0.04, 0.066, 0.03
q = kappa*(1+g)/(m-g)
rho = (1+g)/(1+m)
DG = 1/(1-rho)
chk("P/E from Gordon formula", q, 20, 1e-9)
chk("rho = q/(q+kappa) = 20/20.5", rho, q/(q+kappa), 1e-12)
chk("D_G = (1+m)/(m-g)", DG, (1+m)/(m-g), 1e-9)
chk("D_G = 1 + q/kappa = 41", DG, 41, 1e-9)
chk("sensitivity q/kappa = D_G - 1", q/kappa, DG-1, 1e-9)
chk("sale share, 1 year", rho, 0.976, 5e-4)
chk("sale share, 5 years", rho**5, 0.88, 5e-3)
chk("sale share, 10 years", rho**10, 0.78, 5e-3)
chk("sum of rho^(j-1), j=1..10, equals (1-rho^10) D_G", sum(rho**(j-1) for j in range(1,11)), (1-rho**10)*DG, 1e-9)
chk("revision that lasts one year: (1-rho) D_G = 1", (1-rho)*DG, 1, 1e-12)
# cash paid from date t+j on, as a fraction of the price, by direct summation
def tail_share(j, N=20000):
    return sum((1-rho)*rho**(s-1) for s in range(j, N))
chk("cash from date t+3 on is rho^2 of the price", tail_share(3), rho**2, 1e-9)

# ---- Bogle table (14.2.2) ---------------------------------------------------
chk("forward dividend yield m-g", m-g, 0.026, 1e-12)
chk("baseline excess return", (m-g)+g-cash, 0.036, 1e-12)
chk("growth above cash", g-cash, 0.01, 1e-12)
chk("EPS 5% instead of 4%, return change (pts)", (1+m)/(1+g), 1.025, 5e-4)
chk("P/E after growth 4.25%", kappa*1.0425/(m-0.0425), 22.2, 0.05)
chk("P/E after required return 6.85%", kappa*(1+g)/(0.0685-g), 18.2, 0.05)

# ---- the weight of the price on public information -------------------------
ty = tx = 1.0
k = tx/(ty+tx)
def wpub(theta, ty=ty, tx=tx): return ty/(ty+(1-theta)*tx)
def fixed_point(groups, k, omega=0.0):
    """coefficient on g in the price; groups = [(capacity share, theta)];
    omega = weight each investor puts on the average bid of her peers"""
    a = 0.0
    for _ in range(200000):
        a = sum(c*((1-omega)*((1-th)*k + th*k*a) + omega*k*a) for c, th in groups)
    return a
for H, w_t in ((1,0.976),(10,0.82)):
    th = rho**H
    chk(f"w_pub, holders sell after {H} year(s)", wpub(th), w_t, 6e-4)
    chk(f"  fixed point of the best bid = 1-w_pub, H={H}", fixed_point([(1,th)],k), 1-wpub(th), 1e-9)
    series = (1-th)*sum(th**(j-1)*k**j for j in range(1,20000))
    chk(f"  weights (1-theta)theta^(j-1) on k^j sum to 1-w_pub, H={H}", series, 1-wpub(th), 1e-9)
chk("each investor's own weight on the public estimate", 1-k, 0.5, 1e-12)
chk("average order 1/(1-theta) = D_G/H at H=1", 1/(1-rho), DG, 1e-9)
th_mix = 0.7*rho
chk("30% never sell: fixed point with two groups", fixed_point([(0.7,rho),(0.3,0.0)],k), 1-wpub(th_mix), 1e-9)
chk("30% never sell: w_pub", wpub(th_mix), 0.76, 5e-3)
om = 0.3
chk("peer weight omega: 1-theta becomes (1-theta)(1-omega)", fixed_point([(1,rho)],k,om),
    1-wpub(1-(1-rho)*(1-om)), 1e-9)
chk("price above the average forecast when y>g: w_pub-(1-k)>0", wpub(rho)-(1-k), 0.476, 1e-3)

# ---- the return to a forecast ----------------------------------------------
w = 1/(1+4)                       # independent errors, hers with twice the market's s.d.
chk("weight on her estimate", w, 0.2, 1e-12)
U = w*0.20
chk("gap U", U, 0.04, 1e-12)
def alpha(U, p, phi, HA=1.0, rho=rho):
    thA = rho**HA
    return U*((1-thA) + thA*p*phi)
chk("carry on a gap of 4%, bp a year", alpha(U,0,0)*1e4, 10, 0.3)
chk("carry = U/D_G for one period", alpha(U,0,0), U/DG, 1e-12)
chk("carry, gap 20%, duration 40", 0.20/40, 0.005, 1e-12)
chk("carry, gap 20%, duration 10", 0.20/10, 0.02, 1e-12)
chk("1/D_G = (m-g)/(1+m), close to the dividend yield m-g", 1/DG, (m-g)/(1+m), 1e-12)
chk("even odds of a disclosure that removes half the gap", rho*0.5*0.5*U, 0.01, 3e-4)
chk("  ratio to the carry", rho*0.5*0.5*U/(U*(1-rho)), 10, 1e-9)
chk("break-even p for costs of 0.3%", (0.003-U*(1-rho))/(rho*0.5*U), 0.10, 5e-3)
# exact Gordon calculation of the carry (no first-order step): price embeds z, truth is g
def exact_gain(gtrue, z, H):
    P = kappa*(1+z)/(m-z)                      # per dollar of current earnings
    divs = sum(kappa*(1+gtrue)**s/(1+m)**s for s in range(1,H+1))
    sale = P*(1+gtrue)**H/(1+m)**H             # same embedded growth at the sale
    V = kappa*(1+gtrue)/(m-gtrue)
    return (divs+sale-P)/P, (V-P)/P
G1, U1 = exact_gain(0.0401, 0.04, 1)
chk("exact carry over one year / (U/D_G), gap of ~4%", G1/(U1/DG), 1, 0.06)
G5, U5 = exact_gain(0.0401, 0.04, 5)
chk("exact carry over five years / U(1-rho^5)", G5/(U5*(1-rho**5)), 1, 0.06)
# the model's gap when the public estimate is 10 bp too low, one-year holders
chk("gap when y is 10 bp too low (%)", DG*wpub(rho)*10/100, 4, 0.05)

# ---- the table of three positions ------------------------------------------
rows = {"A": (0.10,0.10,0.5,0.30,0.0073,0.20),
        "B": (0.04,0.80,0.5,0.20,0.0166,1.00),
        "C": (0.16,0.05,0.5,0.40,0.0078,0.12)}
aB = alpha(0.04,0.80,0.5); posB = aB/0.20**2
for name,(Ui,p,phi,sig,a_t,pos_t) in rows.items():
    a = alpha(Ui,p,phi)
    chk(f"stock {name}: alpha", a, a_t, 5e-5)
    chk(f"stock {name}: position relative to B", (a/sig**2)/posB, pos_t, 5e-3)

# ---- before a scheduled disclosure -----------------------------------------
def disclosure_path(theta, ty, tx, tc, T):
    """coefficient on g in the price paid by cohort T, by direct recursion"""
    k = tx/(ty+tx)
    a0 = (1-theta)*tx/(ty+tc+(1-theta)*tx)               # after the disclosure
    a = (1-theta)*k + theta*k*(tc + a0*ty)/(ty+tc)        # cohort 1
    out = [a]
    for _ in range(T-1):
        a = (1-theta)*k + theta*k*a; out.append(a)
    return out
for theta, tc in ((rho, 2.0), (rho, 1.0), (rho**0.25, 5.0)):
    xi = tc/(ty+(1-theta)*tx+tc)
    for T, a in enumerate(disclosure_path(theta, ty, tx, tc, 6), 1):
        formula = (1-wpub(theta)) + xi*(theta*k)**T*wpub(theta)
        chk(f"path: recursion = formula, theta={theta:.3f}, tau_c={tc}, T={T}", a, formula, 1e-12)
for th, lab in ((rho,"one-year holders"),(rho**0.25,"quarterly holders")):
    chk(f"share in the last period, {lab} (about half)", 1-(th*k), 0.5, 0.015)
    chk(f"share in the last two, {lab} (three quarters)", 1-(th*k)**2, 0.75, 0.015)
    chk(f"share in the last four, {lab}", 1-(th*k)**4, 0.94, 5e-3)
chk("buying more than two periods early adds at most", (rho*k)**2, 0.25, 0.015)
# phi for a late buyer, formula against the recursion
tc = 1.0; xi = tc/(ty+(1-rho)*tx+tc)
chk("xi, disclosure as precise as what is public (about half)", xi, 0.5, 0.01)
for nper in (1,2,3,5):
    a = (rho*k)**nper
    path = disclosure_path(rho, ty, tx, tc, nper)
    a_after = (1-rho)*tx/(ty+tc+(1-rho)*tx)
    dist_after = 1 - (a_after + (1-a_after)*tc/(ty+tc))   # expected distance from g afterwards, per unit of g-y
    dist_now = 1 - path[-1]
    chk(f"phi = xi(1-a)/(1-xi a), n={nper}: recursion", (dist_now-dist_after)/dist_now, xi*(1-a)/(1-xi*a), 1e-12)
chk("phi is at most xi", max(xi*(1-(rho*k)**j)/(1-xi*(rho*k)**j) for j in range(1,30)), xi, 1e-6)
chk("run-up desks of 14.2.5 (lambda=1): k[1-(1-k)] = k^2 = (theta k)^2 at theta=1", k*(1-(1-k)), (1*k)**2, 1e-12)
te = 0.05
chk("low-precision report removes about tau_e/tau_y", te/(ty+(1-rho**0.25)*tx+te), te/ty, 3e-3)
chk("2% earnings surprise taken as 10 bp of growth: extra price change (%)", DG*0.10, 4, 0.15)

# ---- a company that sells shares at a high price ---------------------------
N, v, P, nn, B = 100.0, 100.0, 110.0, 25.0, 250.0      # millions of shares, dollars, $ millions
raised = nn*P
chk("cash raised ($ million)", raised, 2750, 1e-9)
v2 = (N*v + nn*P + B)/(N+nn)
chk("value per share after the sale", v2, 104, 1e-9)
chk("same from the second form", v + (nn*(P-v)+B)/(N+nn), 104, 1e-9)
chk("part due to the excess the new buyers paid", nn*(P-v)/(N+nn), 2, 1e-9)
chk("part due to the gain to the business", B/(N+nn), 2, 1e-9)
chk("short seller's expected gain afterwards", P-v2, 6, 1e-9)
chk("old holders' gain = new buyers' loss + B", N*(v2-v), nn*(P-v2)+B, 1e-9)
gam = 0.4                                               # a benefit that lasts only while the price is high
Pfix = 100.0
chk("reversible benefit: price equals value only at $100", Pfix-(100+gam*(Pfix-100)), 0, 1e-12)

print(f"\n{n} checks. " + ("ALL CHECKS PASS" if ok else "SOME CHECKS FAILED"))
