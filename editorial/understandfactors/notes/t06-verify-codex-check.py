"""Reproduce numerical checks for understandfactors-v2. No files are written.

Run with a Python environment containing NumPy and pandas, with git and pdftotext
on PATH. The original local AXUS4 files are needed. Reuse the turn-one readers
for the vendor files and PDF streams, never its transcription of the old tables.
All return calculations below are in percent and all dollar calculations in $M.
"""
from math import atan, cos, log, pi, sqrt
from pathlib import Path
from statistics import NormalDist
import re
import runpy
import subprocess

import numpy as np
import pandas as pd

here = Path(__file__).resolve().parent
data = runpy.run_path(str(here / "t01-critic-math-codex-check.py"))
src = subprocess.check_output(
    ["git", "show", "understandfactors-v2:" + data["CHAPTER"]],
    cwd=data["ROOT"], text=True
).splitlines()
assert len(src) == 806


def row(line):
    fields = src[line - 1].split("&", 1)[1]
    return np.array([float(x) for x in re.findall(r"[+-]?\d+(?:\.\d+)?", fields)])


def scaled(r):
    return (r / r.rolling(63).std().shift()).dropna()


def stats(r):
    z = scaled(r)
    path = r.cumsum()
    # Zero before the first observation is also a possible peak.
    fall = (path - path.cummax().clip(lower=0)).min()
    return np.array([round(r.mean() * 252, 2), round(r.std() * np.sqrt(252), 2),
                     round(z.skew(), 2), round(z.kurt(), 2),
                     (z < -3).sum(), (z > 3).sum(), round(fall, 1)])


country, beta, vol, mom = [data[k] for k in ("MKT", "BETA", "VOL", "MOM")]
factors = [country, beta, vol, "Size", "Liquidity", "Value", "Earnings Yield",
           "Dividend Yield", "Profitability", "Growth", mom, "Short-Term Momentum"]
sh = pd.concat([pd.read_csv(p, parse_dates=["date"])
                for p in sorted(data["SH_DIR"].glob("factor_returns_????.csv"))])
sh = sh.pivot(index="date", columns="FactorName", values="Return").sort_index()[factors]
assert sh.shape == (5699, 12) and sh.notna().all().all()
levels = pd.read_csv(data["FIG"] / "CIG_revised.csv", parse_dates=["date"])
levels = levels.set_index("date")[["sint", "hfnd"]]
changes = 100 * levels.pct_change()
proxy = changes[changes.index > "2007-01-08"]
assert proxy.shape == (3395, 2)

# Tables 5.1, 5.2, 5.3 and 5.5.
zs = scaled(sh)
corr = zs.drop(columns=["Liquidity", "Dividend Yield"]).corr()
for i in range(1, 10):
    np.testing.assert_array_equal(corr.iloc[i, :i].round(2), row(52 + i))
for r, first in [(sh, 81), (proxy, 94)]:
    for line, name in enumerate(r.columns, first):
        np.testing.assert_array_equal(stats(r[name]), row(line))
flags = np.array([row(i) for i in range(161, 179)])
assert np.isin(flags, [0, 1]).all()
assert (flags[:, :2].sum(axis=1) == 1).all() and (flags[:, 2:].sum(axis=1) == 1).all()
toy = np.array([row(i) for i in range(564, 570)])
np.testing.assert_array_equal(np.round(3 * toy[:, 0] / toy[:, 0].sum(), 3), toy[:, 1])
np.testing.assert_array_equal(toy[:, 2], [1, 1, 0, 0, -1, -1])

# Figure 5.1. The names and geometry come from the PDF, not the prose.
names, heat = data["pdf_matrix"]()
mh = pd.read_csv(data["MH_CSV"], parse_dates=["Date"])
mh = mh.pivot(index="Date", columns="Factor", values="Return").sort_index()[names]
r = scaled(mh).corr().to_numpy()
np.testing.assert_array_equal(r.round(2), heat)
print("Group 4, 6 by 4", r[52:58, 78:82].mean(), names[52:58], names[78:82])
print("Group 4, named 3 by 3", r[np.ix_([54, 55, 56], [78, 79, 81])].mean())
print("Groups 1 and 2", names[71:78], names[71:76], r[9:12, 71:76].mean())
print("Country peak to trough, Feb 19 close to Mar 23 close, 2020",
      sh[country].loc["20200220":"20200323"].sum())
print("Country, beta and volatility, days with different signs",
      zs[[country, beta, vol]].gt(0).sum(axis=1).isin([1, 2]).sum())
# If iid zero-mean normal returns are scaled by 63 previous observations'
# sample SD, the result has the t(62) distribution. Substitute x = sqrt(62)
# times tan(theta) in its density. The normalizing constant cancels.
def t62_tail(x):
    a = atan(x / sqrt(62))
    n = 20000
    def integral(start):
        step = (pi / 2 - start) / n
        return step * sum(cos(start + (i + .5) * step)**61 for i in range(n))
    return integral(a) / (2 * integral(0))


for count in (len(zs), len(proxy)-63, len(mh)-63):
    print("Expected count on one side", count,
          "standard normal", count * NormalDist().cdf(-3), "rolling SD", count * t62_tail(3))
print("Beta and momentum, entire period raw and scaled",
      sh[beta].corr(sh[mom]), zs[beta].corr(zs[mom]))
for series in [sh, zs]:
    pairs = []
    for y in range(1999, 2021):
        this = series.loc[str(y)]
        prev = sh.loc[str(y - 1)].sum()
        pairs.append([y, prev[beta], this[beta].corr(this[mom]), prev.Value,
                      this.Value.corr(this[mom])])
    t = pd.DataFrame(pairs, columns=["year", "prev_b", "bm", "prev_v", "vm"]).set_index("year")
    print("Raw" if series is sh else "Scaled", t.bm.loc[[1999, 2001, 2002, 2003, 2009, 2010, 2016]].round(4).to_dict())
    print("Including 2020 YTD vs complete years", t.prev_b.corr(t.bm),
          t.prev_b.iloc[:-1].corr(t.bm.iloc[:-1]), t.vm.groupby(t.prev_v > 0).mean().to_dict())

# Tables 5.6 and 5.7 use rounded factor returns and constant dollar exposures.
book = [country, beta, vol, mom, "Profitability", "Value"]
for j, (a, b) in enumerate([("20160212", "20160307"), ("20080902", "20081120"),
                             ("20090310", "20090508"), ("20070806", "20070809")]):
    first, col = (685, 1) if j == 0 else (741, 2*j-1)
    table = np.array([row(line) for line in range(first, first+6)])
    daily = sh.loc[a:b, book]
    np.testing.assert_array_equal(daily.sum().round(2), table[:, col])
    pnl = table[:, 0] * table[:, col] / 100
    np.testing.assert_allclose(pnl, table[:, col+1])
    np.testing.assert_allclose(pnl.sum(), row(first + 7)[max(0, j-1)])
    print(a, b, len(daily), "sessions, replay", round(pnl.sum(), 3))
legs = np.array([row(520)[0] * 50, row(521)[0] * 30]) / 100
print("Example 5.4", legs, legs.sum())
for start, end in [("20090310", "20090508"), ("20200324", "20200608")]:
    print("Rebound", start, sh.loc[start:end, [vol, "Profitability"]].sum().to_dict())

# Proxy calendars. Reproduce each convention separately before comparing them.
common = proxy.index.intersection(sh.index)
print("Proxy observations and overlapping sessions", len(proxy), len(common))
print("AMH 2010-19 and 2010 to end", proxy.hfnd.loc["2010":"2019"].sum(),
      proxy.hfnd.loc["2010":].sum())
print("AMH in 2018", proxy.hfnd.loc["2018"].sum())
for window in [proxy, proxy.loc[common]]:
    scaled_window = scaled(window)
    print("First scaled date", scaled_window.index[0].date(),
          "tail counts", (scaled_window < -3).sum().tolist(), (scaled_window > 3).sum().tolist())
    print(scaled_window.join(zs[mom], how="inner").corr().round(6))

# The two existing Q-Q assets use the initial rows of CIG, including repeats.
qq = scaled(changes[changes.index < "2017-01-01"])
clean = levels[~levels.index.duplicated(keep="first")]
clean_qq = scaled(clean.loc[:"2016"].pct_change())
print("Q-Q with and without duplicate dates", len(qq), qq.index[0].date(),
      len(clean_qq), clean_qq.index[0].date())
# Recompute close-to-close changes after removing holidays. Keep the
# January 8 baseline so the first return is the one in Table 5.2.
on_market = clean.loc[clean.index.isin(sh.index)].loc["20070108":]
aligned = scaled(on_market.pct_change() * 100).join(zs[[mom, vol]], how="inner")
print("Common-session panel", len(aligned), aligned.index[0], aligned.index[-1],
      (aligned < -3).sum().to_dict(), (aligned > 3).sum().to_dict())
for stem, name, y0, yunit, x0, xunit in [
        ("13F", "hfnd", 290.28, (476.97-103.58)/10, 395.88, (577.77-213.99)/4),
        ("Short Interest", "sint", 200.38, (360.04-40.72)/10, 392.125, (575.94-208.31)/4)]:
    stream = " ".join(data["content"](stem + "_hist").split())
    # The page stream stores each circle's ordinate and abscissa. Convert
    # both to quantiles using the labelled tick coordinates on that page.
    pts = np.array(re.findall(r"cm [\d.]+ ([\d.]+) m (?:[\d.]+ ){4}([\d.]+) [\d.]+ c ", stream), float)
    np.testing.assert_allclose((pts[:, 0]-y0)/yunit, qq[name], atol=.0003, rtol=0)
    # Sorted order avoids any dependence on how ties at zero are assigned ranks.
    theoretical = [NormalDist().inv_cdf((i+.5)/len(qq)) for i in range(len(qq))]
    np.testing.assert_allclose(np.sort((pts[:, 1]-x0)/xunit), theoretical, atol=.00012, rtol=0)

# Exposure timing. AXUS4-SH returns are in percentage points. Reconcile each
# name's total return less its reported specific and fitted factor returns.
def snapshot(d, kind):
    with data["archive"](d[:4]) as archive:
        body = archive.read(data["member"](d, kind))
    hdr = next(s for s in body.splitlines() if s.startswith(b"#Columns: "))
    fields = hdr[10:].decode("latin1").split("|")
    values = [s.decode("latin1").split("|") for s in body.splitlines() if s and s[0] != 35]
    return pd.DataFrame(values, columns=fields).set_index(fields[0])


now = "20180102"
tickers = snapshot(now, "idm").Ticker
pair = [tickers[tickers == ticker].index.item() for ticker in ("KO", "BAC")]
actual = snapshot(now, "att")["1-Day Return"].loc[pair].astype(float)
specific = snapshot(now, "rsk")["Specific Return"].loc[pair].astype(float)
returns = snapshot(now, "ret").Return.astype(float)
for d in ("20171229", now):
    E = snapshot(d, "exp").loc[pair].replace("", "0").astype(float)
    betas = snapshot(d, "bet")["Predicted Beta (Local, Hedged)"].loc[pair].astype(float)
    residual = actual - specific - E @ returns.loc[E.columns]
    print(d, "KO, BAC loadings", E[beta].to_list(), "predicted betas", betas.to_list(),
          "net dollar exposures", E[beta].iloc[0] - E[beta].iloc[1], betas.iloc[0] - betas.iloc[1],
          "unexplained (cash)", residual.to_list())

# Compare an equal-dollar sort on each date with the published factor weights.
for d in ("20151231", "20171229"):
    est = snapshot(d, "rsk")["Estimation Universe"].eq("*")
    ranks = snapshot(d, "exp").loc[est, [mom, beta]].astype(float).sort_values(mom)
    n = len(ranks) // 10
    top, bottom = ranks[beta].iloc[-n:].mean(), ranks[beta].iloc[:n].mean()
    print(d, len(ranks), "stocks, extreme groups of", n, "Market Sensitivity",
          top, bottom, "difference", top - bottom)

# A negative loading need not mean a short holding in a controlled portfolio.
weights = data["flat"]("20171229", "AXUS4-SH", "fmp")
expo = data["flat"]("20171229", "AXUS4-SH", "exp").loc[weights.index].fillna(0)
print("Published nonzero weights", weights.ne(0).sum().to_dict())
print("Cross-sectional beta loading mean, SD and correlation with Volatility",
      expo[beta].mean(), expo[beta].std(), expo[beta].corr(expo[vol]))
print("Long despite negative momentum loading", ((expo[mom] < 0) & (weights[mom] > 0)).sum())
print("Momentum portfolio's own and Market Sensitivity loadings",
      (weights[mom] @ expo[[mom, beta]]).to_dict())
cvx = data["flat"]("20171229", "AXUS4-SH", "idm").Ticker
ix = cvx[cvx == "CVX"].index.item()
print("CVX momentum loading, weight", expo.loc[ix, mom], weights.loc[ix, mom])
p, ret = data["quotes"]("20200224", "20200323", ["MSFT"])
ids = snapshot("20200323", "idm").Ticker
ex = snapshot("20200323", "exp")
print("MSFT 20-day total return, short-term loading",
      100 * ((1 + ret.MSFT.iloc[-20:]).prod() - 1),
      ex.loc[ids[ids == "MSFT"].index.item(), "Short-Term Momentum"])


def equity(v):
    d = (log(v/100) + .045)/.30
    return v * NormalDist().cdf(d) - 100 * NormalDist().cdf(d-.30)


for value in (120, 80):
    print("Assets, original equity, shocked equity, percentage change",
          value, equity(value), equity(value * 1.01), 100 * (equity(value * 1.01)/equity(value) - 1))
print("Daniel and Moskowitz, Table 3, column 3", -.032-.661, -.032-.661-.815)
