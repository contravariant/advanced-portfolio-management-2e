"""Read-only checks for understandfactors-v3. Run from the book root with Python -B.
Needs git, pdftotext, NumPy, pandas, SciPy and the original local AXUS4 panels.
Use only the data and vector-plot readers from turn 1. Quote returns in percent.
"""
from math import log, sqrt
from pathlib import Path
import re
import runpy
from statistics import NormalDist
import subprocess

import numpy as np
import pandas as pd
from scipy.stats import t

m = runpy.run_path(str(Path(__file__).with_name("t01-critic-math-codex-check.py")))
src = subprocess.check_output(["git", "show", "understandfactors-v3:" + m["CHAPTER"]],
                              cwd=m["ROOT"], text=True).splitlines()
country, beta, vol, mom = (m[k] for k in ("MKT", "BETA", "VOL", "MOM"))
short = "Short-Term Momentum"
book = [country, beta, vol, mom, "Profitability", "Value"]


def row(n):
    cells = src[n - 1].split("&", 1)[1]
    return np.array([float(x) for x in re.findall(r"[+-]?\d+(?:\.\d+)?", cells)])


def scaled(x):
    return (x / x.rolling(63).std().shift(1)).dropna()


def snapshot(d, kind):
    with m["archive"](d[:4]) as archive:
        body = archive.read(m["member"](d, kind)).decode("latin1").splitlines()
    fields = next(s[10:].split("|") for s in body if s.startswith("#Columns: "))
    rows = [s.split("|") for s in body if s and not s.startswith("#")]
    return pd.DataFrame(rows, columns=fields).set_index(fields[0])


sh = pd.concat(pd.read_csv(p, parse_dates=["date"])
               for p in sorted(m["SH_DIR"].glob("factor_returns_????.csv")))
sh = sh.pivot(index="date", columns="FactorName", values="Return").sort_index()
sh = sh[book + ["Earnings Yield", short]]
mh = pd.read_csv(m["MH_CSV"], parse_dates=["Date"])
names, heat = m["pdf_matrix"]()
mh = mh.pivot(index="Date", columns="Factor", values="Return").sort_index()[names]
r = scaled(mh).corr().to_numpy()
np.testing.assert_array_equal(r.round(2), heat)
print("Figure 5.1, selected rectangles", r[9:12, 71:76].mean(), r[52:58, 78:82].mean())
z = scaled(sh)
assert len(z) == 5636 and z[book[:3]].gt(0).sum(axis=1).isin([1, 2]).sum() == 1668
print("Country from close Feb 19 to close Mar 23", sh.loc["20200220":"20200323", country].sum())
flags = np.stack([row(n) for n in range(159, 176)])
assert all(np.all(g.sum(axis=1) == 1) for g in (flags[:, :2], flags[:, 2:]))

# Keep the Jan 8 base level. Restrict dates before computing the close-to-close changes.
levels = pd.read_csv(m["FIG"] / "CIG_revised.csv")
levels.index = pd.to_datetime(levels.date, format="%m/%d/%Y")
levels = levels[["sint", "hfnd"]]
old = 100 * levels.pct_change(fill_method=None).loc[lambda x: x.index > "20070108"]
clean = levels.loc[~levels.index.duplicated() & levels.index.isin(sh.index)].loc["20070108":]
proxy = 100 * clean.pct_change(fill_method=None).dropna()
assert proxy.index.equals(sh.loc["20070109":"20200113"].index)
zp = scaled(proxy)
assert (len(old), len(proxy), len(zp)) == (3395, 3276, 3213)
proxy_corr = zp.join(z[mom]).corr()
np.testing.assert_array_equal(proxy_corr.to_numpy()[np.tril_indices(3, -1)].round(2),
                              [-.37, -.22, .18])
print("Proxy correlations from", zp.index[0].date(), proxy_corr.round(5))
print("One-sided counts, iid zero-mean Gaussian with lagged sample SD",
      t.sf(3, 62) * np.array([len(z), len(zp), len(scaled(mh))]))
for n, (col, stem, unit) in enumerate([("sint", "Short Interest", 1), ("hfnd", "13F", .01)]):
    x, y = proxy[col], zp[col]
    path = x.cumsum()
    dd = path - path.cummax().clip(lower=0)
    stats = [round(252*x.mean(), 2), round(sqrt(252)*x.std(), 2), round(y.skew(), 2),
             round(y.kurt(), 2), (y < -3).sum(), (y > 3).sum(), round(dd.min(), 1)]
    np.testing.assert_array_equal(stats, row(94+n))
    day = y.abs().idxmax()
    print(stem, row(94+n), "largest scaled move", y[day], day.date(),
          "drawdown", path.loc[:dd.idxmin()].idxmax().date(), dd.idxmin().date())
    # Match all vertices in the actual figure using tick coordinates, without fitting the data.
    original = old[col] - old[col].mean()
    m["compare"](f"5.{8+2*n}", stem, original * unit)
    delta = original.cumsum().loc[x.index] - (x - x.mean()).cumsum()
    print("Old vs trading-day means (bp)", old[col].mean()*100, x.mean()*100,
          "largest difference (points)", delta.abs().max(), delta.abs().idxmax().date())
si, ah = proxy.sint, proxy.hfnd
print("SI full, 2007–12, 2013–19, positive years", si.sum(), si.loc[:"2012"].sum(),
      si.loc["2013":"2019"].sum(), si.groupby(si.index.year).sum().loc[lambda x: x > 0])
print("Holdings 2008, 2009, 2010–19, 2018", ah.loc["2008"].sum(), ah.loc["2009"].sum(),
      ah.loc["2010":"2019"].sum(), ah.loc["2018"].sum())
aug = sh[[mom, "Profitability", "Value", "Earnings Yield"]].join(proxy)
for i, name in enumerate(aug):
    x = aug[name]
    np.testing.assert_array_equal(np.round([x.loc["20070806":"20070809"].sum(),
                                            x.loc[:"20070803"].tail(63).std()], 2), row(523+i))
print("Example 5.4, loss in millions", -(row(523)[0]*50 + row(524)[0]*30)/100,
      "SI on Aug 10", si.loc["20070810"])

# Distinguish the estimation universe from all names with published loadings.
opening = snapshot("20171229", "exp")
ids = snapshot("20180102", "idm").Ticker
pair = [ids[ids == symbol].index.item() for symbol in ("KO", "BAC")]
pred = snapshot("20171229", "bet")["Predicted Beta (Local, Hedged)"]
for x in (opening[beta], pred):
    a, b = x.loc[pair].astype(float)
    print("KO, BAC, net", a, b, a-b)
for d in ("20151231", "20171229"):
    est = snapshot(d, "rsk")["Estimation Universe"].eq("*")
    scores = snapshot(d, "exp")[[mom, beta]].astype(float)
    for universe, panel in (("estimation", scores.loc[est]), ("all", scores)):
        ranked = panel.sort_values(mom)[beta]
        n = len(ranked)//10
        top, bottom = ranked.tail(n).mean(), ranked.head(n).mean()
        print(d, universe, len(ranked), n, top, bottom, top-bottom)
w = m["flat"]("20171229", "AXUS4-SH", "fmp")[mom]
loadings = w @ opening.loc[w.index, [mom, beta]].astype(float)
print("Momentum portfolio", loadings.to_dict(), "per unit", loadings[beta]/loadings[mom])

# Annual correlations use raw daily returns, unlike Table 5.1.
for name in (beta, "Value"):
    by_year = sh.groupby(sh.index.year)
    prev = by_year[name].sum().shift().loc[1999:2019]
    corr = by_year[[name, mom]].corr().xs(mom, level=1)[name].loc[1999:2019]
    if name == beta:
        print("Example 5.5, correlation", prev.corr(corr))
        for n, yr in enumerate(sorted(prev.abs().nlargest(5).index), 591):
            assert src[n-1].strip().startswith(str(yr))
            np.testing.assert_array_equal([round(prev[yr], 1), round(corr[yr], 2)], row(n))
        print("Beta correlations", corr.loc[[1999, 2002, 2010, 2016]].to_dict())
    else:
        print("Value", corr.groupby(prev < 0).agg(["size", "mean"]))


def equity(v):
    d = (log(v/100) + .045)/.30
    return v*NormalDist().cdf(d) - 100*NormalDist().cdf(d-.30)


for v in (120, 80):
    print("Equity", equity(v), equity(1.01*v), 100*(equity(1.01*v)/equity(v)-1))
_, ret = m["quotes"]("20200224", "20200323", ["MSFT"])
ticker = snapshot("20200323", "idm").Ticker
msft = ticker[ticker == "MSFT"].index.item()
print("MSFT return and score", 100*((1+ret.MSFT.tail(20)).prod()-1),
      snapshot("20200323", "exp").loc[msft, short])
two = sh.loc["20200318":"20200319", short].to_numpy()
print("Two ST returns and dollar contributions", two, two @ [1e4, 1e4], two @ [3e4, 1e4])

# Episode returns are rounded to the printed precision before the multiplication.
episodes = [("20160212", "20160307"), ("20080902", "20081120"),
            ("20090310", "20090508"), ("20070806", "20070809")]
for j, (start, end) in enumerate(episodes):
    first, col = (680, 1) if j == 0 else (705, 2*j-1)
    table = np.stack([row(n) for n in range(first, first+6)])
    daily = sh.loc[start:end, book]
    np.testing.assert_array_equal(daily.sum().round(2), table[:, col])
    pnl = table[:, 0] * table[:, col] / 100
    np.testing.assert_allclose(pnl, table[:, col+1])
    np.testing.assert_allclose(pnl.sum(), row(first+7)[max(0, j-1)])
    print(start, end, len(daily), "days, factor contribution in millions", round(pnl.sum(), 3))
