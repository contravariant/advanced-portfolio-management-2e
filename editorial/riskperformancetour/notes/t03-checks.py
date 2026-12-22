"""Recomputations for the risk-and-performance tour, critic-skeptic turn 3.

Run from anywhere:
    python3 editorial/riskperformancetour/notes/t03-checks.py
"""
import math
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

ROOT = Path(__file__).resolve().parents[3]
CSV = ROOT / "output" / "BAC_KO_AXUS4_daily_returns.csv"

df = pd.read_csv(CSV, parse_dates=["date"]).sort_values("date").reset_index(drop=True)
for col in ["market_pct", "bac_pct", "ko_pct", "bac_total_pct", "ko_total_pct", "usd_cash_pct"]:
    df[col] = pd.to_numeric(df[col], errors="coerce")
df = df.dropna(subset=["market_pct", "bac_pct", "ko_pct"]).reset_index(drop=True)
print(f"rows {len(df)} {df.date.min().date()} .. {df.date.max().date()}")


def ols(y, x):
    """Intercept and slope, R^2, residual sample sd (n-1), 95% t intervals."""
    n = len(y)
    X = np.column_stack([np.ones(n), x])
    beta, *_ = np.linalg.lstsq(X, y, rcond=None)
    resid = y - X @ beta
    sse = float(resid @ resid)
    sigma2 = sse / (n - 2)
    xtx_inv = np.linalg.inv(X.T @ X)
    se = np.sqrt(np.diag(sigma2 * xtx_inv))
    tcrit = stats.t.ppf(0.975, n - 2)
    r2 = 1 - sse / float(((y - y.mean()) ** 2).sum())
    sample_sd = float(resid.std(ddof=1))
    return {
        "n": n,
        "alpha_ann": beta[0] * 252,
        "alpha_lo": (beta[0] - tcrit * se[0]) * 252,
        "alpha_hi": (beta[0] + tcrit * se[0]) * 252,
        "beta": beta[1],
        "beta_lo": beta[1] - tcrit * se[1],
        "beta_hi": beta[1] + tcrit * se[1],
        "r2": r2,
        "mkt_sd": float(x.std(ddof=1)),
        "resid_sd": sample_sd,
        "resid": resid,
    }


def window(year=None, start=None, end=None):
    out = df
    if year is not None:
        out = out[out.date.dt.year == year]
    if start is not None:
        out = out[out.date >= pd.Timestamp(start)]
    if end is not None:
        out = out[out.date <= pd.Timestamp(end)]
    return out


print("\n== calendar-year and 2018-2019 OLS (percent units) ==")
periods = [("2018-2019", "2018-01-02", "2019-12-31")] + [
    (str(y), f"{y}-01-01", f"{y}-12-31") for y in range(2016, 2021)
]
fits = {}
for name, start, end in periods:
    sub = window(start=start, end=end)
    for ticker, col in [("BAC", "bac_pct"), ("KO", "ko_pct")]:
        est = ols(sub[col].to_numpy(), sub.market_pct.to_numpy())
        fits[(name, ticker)] = (sub, est)
        print(
            f"{name:9} {ticker} n={est['n']:3d} "
            f"a={est['alpha_ann']:8.3f} [{est['alpha_lo']:8.3f}, {est['alpha_hi']:8.3f}] "
            f"b={est['beta']:.4f} [{est['beta_lo']:.4f}, {est['beta_hi']:.4f}] "
            f"R2={est['r2']:.4f} mkt={est['mkt_sd']:.4f} idio={est['resid_sd']:.4f}"
        )

print("\n== loss-quantile multipliers ==")
for p in (0.05, 0.01, 0.005, 0.001):
    normal = -stats.norm.ppf(p)
    laplace = -math.log(2 * p) / math.sqrt(2)
    t5 = -stats.t.ppf(p, 5) * math.sqrt(3 / 5)
    t4 = -stats.t.ppf(p, 4) * math.sqrt(2 / 4)
    print(f"p={p:6.3f}  N={normal:.3f}  L={laplace:.3f}  t5={t5:.3f}  t4={t4:.3f}")

one = 100 * ((1.05 / 1.06) - 1)
ten = 100 * ((1.05 / 1.06) ** 10 - 1)
print(f"\nduration loss 1y {one:.4f}%  10y {ten:.4f}%")
print(f"SBBI real {1.100 / 1.029 - 1:.6f}")
# Sales fall with volume. 90 - 0.9*variable cost - fixed cost.
print(f"DOL check plant A profit at 90% {90 - 70 * 0.9 - 10:.1f} plant B {90 - 40 * 0.9 - 40:.1f}")
print(f"equity beta {0.60 + 1.5 * (0.60 - 0.10):.2f}")

print("\n== 2016-2020 daily moments and tails ==")
sample = window(start="2016-01-01", end="2020-12-31")
print(f"days {len(sample)}")
for name, col in [("MKT", "market_pct"), ("BAC", "bac_pct"), ("KO", "ko_pct")]:
    x = sample[col].to_numpy()
    mu, sd = x.mean(), x.std(ddof=1)
    z = (x - mu) / sd
    n3 = int((z <= -3).sum())
    worst = x.min()
    worst_z = (worst - mu) / sd
    print(
        f"{name} mean={mu:.4f} vol={sd:.4f} n3={n3} "
        f"worst={worst:.4f} z={worst_z:.2f} "
        f"3sd loss={-(mu - 3 * sd):.4f} mean/vol={mu / sd:.4f}"
    )

bac = sample["bac_pct"].to_numpy()
print(
    f"BAC rounded mean/vol {bac.mean():.2f} {bac.std(ddof=1):.2f} "
    f"3sd from rounded {0.07 - 3 * 2.20:.2f}"
)

print("\n== 15-trading-day BAC excess, 1245 overlapping windows ==")
totals = sample.bac_total_pct.to_numpy() / 100
cash = sample.usd_cash_pct.to_numpy() / 100
excess = sample.bac_pct.to_numpy() / 100
n15 = len(sample) - 15 + 1
print(f"windows {n15}")


def roll_compound(r, width):
    out = np.empty(len(r) - width + 1)
    for i in range(len(out)):
        out[i] = np.prod(1 + r[i : i + width]) - 1
    return out


stock_c = roll_compound(totals, 15)
cash_c = roll_compound(cash, 15)
diff = 100 * (stock_c - cash_c)
ratio = 100 * ((1 + stock_c) / (1 + cash_c) - 1)
summed = 100 * np.convolve(excess, np.ones(15), mode="valid")
for label, series in [("subtract", diff), ("ratio", ratio), ("sum of excess", summed)]:
    print(
        f"  {label:14} mean={series.mean():.4f} vol={series.std(ddof=1):.4f} "
        f"mean/vol={series.mean() / series.std(ddof=1):.4f}"
    )

print("\n== 2019 unrounded portfolio vol ==")
_, bac19 = fits[("2019", "BAC")]
_, ko19 = fits[("2019", "KO")]
rho = float(np.corrcoef(bac19["resid"], ko19["resid"])[0, 1])
print(f"residual correlation 2019 {rho:.6f}")
_, bac20 = fits[("2020", "BAC")]
_, ko20 = fits[("2020", "KO")]
rho20 = float(np.corrcoef(bac20["resid"], ko20["resid"])[0, 1])
print(f"residual correlation 2020 {rho20:.6f}")

hb, hk, hm = 10e6, 5e6, 10e6
sb, sk = bac19["resid_sd"] / 100, ko19["resid_sd"] / 100
sm = bac19["mkt_sd"] / 100
bb, bk = bac19["beta"], ko19["beta"]
cov = rho * sb * sk
idio = math.sqrt((hb * sb) ** 2 + (hk * sk) ** 2 + 2 * hb * hk * cov)
B = hb * bb + hk * bk + hm * 1
mkt = abs(B) * sm
total = math.sqrt(mkt**2 + idio**2)
print(
    f"unrounded betas {bb:.4f} {bk:.4f} idio% {sb*100:.4f} {sk*100:.4f} mkt% {sm*100:.4f}"
)
print(
    f"dollar beta {B/1e6:.4f}M  mkt vol {mkt/1e3:.2f}K  idio {idio/1e3:.2f}K  "
    f"total {total/1e3:.2f}K  mkt share {100 * mkt**2 / total**2:.2f}%"
)

# Rounded zero-correlation example.
rb, rk, rm = 1.21, 0.41, 0.0081
rsb, rsk = 0.0108, 0.0102
rB = 10e6 * rb + 5e6 * rk + 10e6
rmkt = rB * rm
ridio = math.sqrt((10e6 * rsb) ** 2 + (5e6 * rsk) ** 2)
rtot = math.sqrt(rmkt**2 + ridio**2)
print(
    f"rounded B {rB/1e6:.2f} mkt {rmkt/1e3:.1f}K idio {ridio/1e3:.1f}K "
    f"total {rtot/1e3:.1f}K share {100 * rmkt**2 / rtot**2:.2f}%"
)
bac_only = math.sqrt((10e6 * rb * rm) ** 2 + (10e6 * rsb) ** 2)
print(f"BAC-only dollar vol {bac_only/1e3:.1f}K")
print(f"annualized idio {ridio * math.sqrt(252) / 1e6:.4f}M = {100 * ridio * math.sqrt(252) / 25e6:.4f}%")
beta_gap = rB / 25e6 - 1
te_daily_mkt = abs(beta_gap) * rm
te = math.sqrt((beta_gap * rm) ** 2 + (ridio / 25e6) ** 2) * math.sqrt(252)
print(f"beta {rB/25e6:.4f} gap daily {100*te_daily_mkt:.4f}%  ann TE {100*te:.4f}%")

print("\n== diversification table ==")
for n in (1, 10, 100, 1000):
    resid = 1e6 / math.sqrt(n)
    print(f"N={n:4d} resid ${resid/1e3:.1f}K  share {100 / (n + 1):.4f}%")

print("\n== performance, prior-year betas, daily reset ==")
b17 = fits[("2017", "BAC")][1]["beta"]
k17 = fits[("2017", "KO")][1]["beta"]
b18 = fits[("2018", "BAC")][1]["beta"]
k18 = fits[("2018", "KO")][1]["beta"]
print(f"betas 2017 KO {k17:.4f} BAC {b17:.4f}; 2018 KO {k18:.4f} BAC {b18:.4f}")


def pnl_year(year, beta_ko, beta_bac):
    sub = window(year=year)
    B = 1e6 * beta_ko - 1e6 * beta_bac
    market = B * sub.market_pct.to_numpy() / 100
    total = 1e6 * sub.ko_pct.to_numpy() / 100 - 1e6 * sub.bac_pct.to_numpy() / 100
    idio = total - market
    return sub, B, market, idio, total


for year, bk, bb_ in [(2018, k17, b17), (2019, k18, b18)]:
    sub, B, market, idio, total = pnl_year(year, bk, bb_)
    print(
        f"{year} B={B/1e6:.4f}M  mkt {market.sum()/1e3:.2f}K  "
        f"idio {idio.sum()/1e3:.2f}K  total {total.sum()/1e3:.2f}K  n={len(sub)}"
    )

sub18, B18, m18, i18, t18 = pnl_year(2018, k17, b17)
row = sub18.iloc[0]
print(
    f"first day {row.date.date()} mkt {row.market_pct:.6f} "
    f"BAC {row.bac_pct:.6f} KO {row.ko_pct:.6f}"
)
print(
    f"  market pnl {m18[0]:.2f}  total {t18[0]:.2f}  idio {i18[0]:.2f}  "
    f"opening dollar beta {B18:.2f}"
)

print("\n== betas in hand before the 2020 drawdown ==")
for end in ("2020-01-02", "2020-02-18", "2020-02-19"):
    sub = df[df.date <= end].tail(252)
    betas = {}
    for ticker, col in [("BAC", "bac_pct"), ("KO", "ko_pct")]:
        est = ols(sub[col].to_numpy(), sub.market_pct.to_numpy())
        betas[ticker] = est["beta"]
        print(
            f"  trail252 through {end} {ticker} n={est['n']} "
            f"beta={est['beta']:.4f} [{est['beta_lo']:.4f}, {est['beta_hi']:.4f}]"
        )
    dollar = 10 * betas["BAC"] + 5 * betas["KO"] - 14.15
    print(f"    dollar beta vs the 2019 hedge {dollar:.3f}M")
for end in ("2020-02-18", "2020-03-23"):
    sub = window(start="2020-01-01", end=end)
    for ticker, col in [("BAC", "bac_pct"), ("KO", "ko_pct")]:
        est = ols(sub[col].to_numpy(), sub.market_pct.to_numpy())
        print(f"  ytd through {end} {ticker} n={est['n']} beta={est['beta']:.4f}")

print("\n== stress days and the 24-day buy-and-hold ==")
for day in ("2020-03-09", "2020-03-16"):
    row = df.loc[df.date == day].iloc[0]
    print(
        f"{day} mkt {row.market_pct:.4f} BAC excess {row.bac_pct:.4f} "
        f"total {row.bac_total_pct:.4f} KO excess {row.ko_pct:.4f} "
        f"total {row.ko_total_pct:.4f} cash {row.usd_cash_pct:.4f}"
    )


def holding_period(start, end):
    """Inclusive dates. Compound from the close before `start` through `end`."""
    sub = df[(df.date >= start) & (df.date <= end)]
    def compound(col):
        return 100 * (np.prod(1 + sub[col].to_numpy() / 100) - 1)
    return sub, compound


crash, compound = holding_period("2020-02-19", "2020-03-23")
print(f"crash days {len(crash)} {crash.date.min().date()} .. {crash.date.max().date()}")
for col in ["market_pct", "bac_pct", "ko_pct", "bac_total_pct", "ko_total_pct", "usd_cash_pct"]:
    print(f"  compound {col:16} {compound(col):8.3f}   sum {crash[col].sum():8.3f}")
bac_bh = compound("bac_total_pct") - compound("usd_cash_pct")
ko_bh = compound("ko_total_pct") - compound("usd_cash_pct")
print(f"  total minus cash BAC {bac_bh:.3f} KO {ko_bh:.3f}")

# Apply printed and actual cumulative moves to the two books.
def books(m, b, k, label):
    unh = 10e6 * b + 5e6 * k + 10e6 * m
    hed = 10e6 * b + 5e6 * k - 14.15e6 * m
    print(
        f"{label:22} unh {unh/1e6:8.4f}M ({unh/229.2e3:6.2f} sig)  "
        f"hed {hed/1e6:8.4f}M ({hed/119.4e3:6.2f} sig)"
    )
    # Residual split at the 2019 betas, market move m.
    bac_sys, ko_sys = 1.21 * m, 0.41 * m
    print(
        f"  2019-beta residuals BAC {10e6*(b-bac_sys)/1e3:8.1f}K  "
        f"KO {5e6*(k-ko_sys)/1e3:8.1f}K  "
        f"sum {(10e6*(b-bac_sys)+5e6*(k-ko_sys))/1e3:8.1f}K"
    )
    bac_sys20, ko_sys20 = 1.36 * m, 0.78 * m
    print(
        f"  2020-beta residuals BAC {10e6*(b-bac_sys20)/1e3:8.1f}K  "
        f"KO {5e6*(k-ko_sys20)/1e3:8.1f}K"
    )


# Single days use excess returns in decimal.
for day in ("2020-03-09", "2020-03-16"):
    row = df.loc[df.date == day].iloc[0]
    books(row.market_pct / 100, row.bac_pct / 100, row.ko_pct / 100, day + " excess")

m_c = compound("market_pct") / 100
b_c = compound("bac_pct") / 100
k_c = compound("ko_pct") / 100
books(m_c, b_c, k_c, "24d compound excess")
books(-0.355, -0.469, -0.364, "printed percentages")

# Hypothetical -10% shocks.
print("\n== hypothetical shocks ==")
for label, bb_, bk_ in [("2019", 1.21, 0.41), ("2020", 1.36, 0.78)]:
    Bunh = 10e6 * bb_ + 5e6 * bk_ + 10e6
    Bhed = 10e6 * bb_ + 5e6 * bk_ - 14.15e6
    print(f"{label} unh {-0.10*Bunh/1e6:.4f}  hed {-0.10*Bhed/1e6:.4f}  drift B {Bhed/1e6:.4f}")

print(f"\nhedged GMV {10+5+14.15:.2f}  stock GMV unchanged {10+5:.2f}  ratio {29.15/15:.4f}")
print(f"retained loss share {1.50/10.07:.4f}  eliminated {1-1.50/10.07:.4f}")
# March 16 hedged loss is -0.1030M, which is -0.863 sigma of $119.4K.
# Rounded to the table's precision that is -$0.10M and -0.9 sigma. Not a discrepancy.
print(f"Mar 16 unrounded hedged {-0.1030e6/119.4e3:.3f} sig; prints as -0.10 and -0.9")
