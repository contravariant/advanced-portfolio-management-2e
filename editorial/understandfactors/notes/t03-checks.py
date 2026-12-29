"""Arithmetic for the understandfactors skeptic notes. No market data."""

import math


def geometric_age_sums(w, t_max=100000):
    """Partial sums of w^t and t*w^t for t = 1, 2, ..."""
    s0 = 0.0
    s1 = 0.0
    wt = 1.0
    for t in range(1, t_max + 1):
        wt *= w
        s0 += wt
        s1 += t * wt
    return s0, s1


w = 80 / 81
s0_closed = w / (1 - w)
s1_closed = w / (1 - w) ** 2
s0, s1 = geometric_age_sums(w)
print("weight w = 80/81 =", w)
print("closed sum w^t =", s0_closed)
print("closed sum t w^t =", s1_closed)
print("partial sum t w^t =", s1)
print("mean age = sum(t w^t)/sum(w^t) =", s1_closed / s0_closed)
print("w that sets the mean age 1/(1-w) equal to 80:", 1 - 1 / 80)
print("half-life in trading days of (80/81)^t:", math.log(2) / math.log(81 / 80))

# Cap-weighted benchmark beta is 1; equal-weighted z-score is not 0.
betas = (0.6, 1.0, 2.0)
weights = (0.5, 0.3, 0.2)
cw = sum(b * p for b, p in zip(betas, weights))
ew = sum(betas) / len(betas)
# Sample standard deviation, divide by n-1, as in the ten-stock example.
var = sum((b - ew) ** 2 for b in betas) / (len(betas) - 1)
sd = math.sqrt(var)
print("cap-weighted mean beta =", cw)
print("equal-weighted mean beta =", ew)
print("sample sd =", sd)
print("z-score of the benchmark beta 1 =", (1 - ew) / sd)

# Beta = correlation * stock vol / market vol. Raising every correlation
# toward 1 widens the cross-section when volatilities differ.
sig = (0.10, 0.40)
sig_m = 0.15
for rho in (0.5, 1.0):
    b = [rho * s / sig_m for s in sig]
    print("rho", rho, "betas", b, "range", b[1] - b[0])

returns = (43.5, 40.0, 20.7, 11.2, 8.2, 7.4)
printed = (1.0, 1.0, 0.5, 0.25, 0.125, 0.125)
top = returns[0]
print("trend-following weights proportional to the printed 1-year returns:")
for r, p in zip(returns, printed):
    print(f"  return {r:5.1f}  proportional {r / top:.3f}  printed {p:.3f}")
