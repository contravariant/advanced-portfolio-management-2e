"""Read-only audit of Chapter 10 at hedging-v1.

Run python3 -B editorial/hedging/notes/t02-critic-math-codex-check.py
with git, NumPy, pandas and ../../factordata/factor_returns_YYYY.csv.
Optional AXUS4-SH archives test the sort and the two stocks. --quality also
checks the Profitability comparison on 26 quarter ends and the final date.
Money in millions unless stated, vendor returns in percent. The two .tex
sources have embedded CRs. Here row indices count TeX lines (splitlines).
Reported inputs and diagnostics are distinct from independent observations.
"""
from math import sqrt, ceil
from pathlib import Path
import re
import subprocess
import sys
from zipfile import ZipFile
import zlib

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[3]


def tagged(name):
    return subprocess.check_output(["git", "show", "hedging-v1:" + name], cwd=ROOT)


def chapter(name):
    return tagged("chapter_" + name + "_wiley.tex").decode().splitlines()


def cells(src, n):
    return [s.replace("$", "").replace(r"\%", "").strip()
            for s in src[n-1].split(r"\\")[0].split("&")]


def rows(src, numbers, start=1, stop=None):
    return np.array([[float(s) for s in cells(src, n)[start:stop] if s] for n in numbers])


def check(actual, expected, tol=1.e-9):
    np.testing.assert_allclose(actual, expected, rtol=0, atol=tol)


H, L, F = map(chapter, ("hedging", "limits", "factorintro"))
print("§10.1  Table 10.1. Input sensitivities and marginal risks lack a source covariance.")
risk_rows = [*range(64, 74), *range(77, 81)]
pct, exposure, dollar_vol, mcfr = rows(H, risk_rows).T
total, idio, factor = [float(cells(H, n)[4]) for n in [58, 59, 60]]
print("Total SD, idio and factor shares from rounded SDs",
      np.hypot(idio, factor), 100*np.array([idio**2, factor**2])/(idio**2+factor**2))
print("Totals vs subrows, with Country in first block")
for n, block in ((62, slice(0, 10)), (75, slice(10, None))):
    print(cells(H, n)[0], "header % and SD", cells(H, n)[1], cells(H, n)[4],
          "rows %", pct[block].sum(), "SD upper bound", dollar_vol[block].sum())
print("Country vs sum of industries", exposure[0], exposure[10:].sum())
components = exposure * mcfr / 1000  # $M times $K per $M, converted to $M
print("Euler SD from rounded exposures and marginal risks", components.sum())
print("Normalized style (including Country), industry shares",
      15*np.array([components[:10].sum(), components[10:].sum()])/components.sum())
print("Missing industry exposure for a partition", exposure[0]-exposure[10:].sum())
print("Name / printed % / standalone % / Euler % normalized to 15 / implied annual vol %")
for i, n in enumerate(risk_rows):
    print(cells(H, n)[0], pct[i], round(100*(dollar_vol[i]/total)**2, 4),
          round(15*components[i]/components.sum(), 4),
          round(100*dollar_vol[i]/abs(exposure[i]), 4))
print("Monthly, weekly, daily divisors", np.sqrt([12, 52, 252]))
# V(b+d)^2 = V(b)^2 + 2 V(b) gradient(b)'d + V(d)^2.
d = 10.0  # covering a negative exposure
linear = mcfr[1]*d/1000
finite = sqrt(factor**2 + 2*factor*linear + (d*dollar_vol[1]/exposure[1])**2) - factor
print("Half Momentum SD, marginal and finite changes ($K)", dollar_vol[1]/2, 1000*linear, 1000*finite)

hold, marginal, loading = rows(H, range(115, 121), stop=4).T
print("Table 10.2. Six positions only. NMV / GMV / Momentum",
      hold.sum(), abs(hold).sum(), hold@loading)
print("Stock, action, printed signed $1M trade, marginal change ($K), Momentum change ($M)")
directions = {"BUY": 1, "COVER": 1, "SELL SHORT": -1, "REDUCE": -1, "DO NOT TRADE": 0}
for i in range(6):
    action = cells(H, 115+i)
    trade = directions[action[-1]]
    print(action[0], action[-1], trade, trade*marginal[i], trade*loading[i])
print("Trades reducing both (zero means no direction)", np.where(marginal*loading < 0,
      -np.sign(marginal), 0))
print("Six stocks' signed factor risk contributions, $K", hold*marginal)
print("Illust. equal and opposite exposures to identical returns: summed vs actual variance",
      1**2+(-1)**2, (1-1)**2)

print("\n§10.2  Variance budget", .2*10**2, "and volatility", sqrt(.2*10**2))
p, loss = rows(L, range(40, 45), start=0).T
check(100*(1-np.sqrt(p/100)), loss, .05)
print("Table 10.3, relative SR shortfall, %", 100*(1-np.sqrt(p/100)))
print("Relative loss going from 80 to 75", 100*(1-sqrt(.75/.80)))
print("Unchanged risk budget and risk per GMV give the same leverage for two different SRs",
      [(.10/.02, sr*.10) for sr in (1, 2)])


def audit_curve():
    """Recover the chart axes from tick marks, independently of the curve."""
    raw = tagged("figures/sharpedecay.pdf")
    streams = []
    for a in re.finditer(rb"\bstream\r?\n", raw):
        try:
            streams.append(zlib.decompress(raw[a.end():]).decode("latin1"))
        except zlib.error:
            continue
    s = max(streams, key=len)
    curve = max(s.split("\nS\n"), key=len)
    points = np.array(re.findall(r"(?m)^([\d.]+) ([\d.]+) [ml]$", curve), float)
    ticks = np.array(re.findall(r"(?m)^([\d.]+) ([\d.]+) m\n([\d.]+) ([\d.]+) l\nS$", s), float)[-10:]
    labels = np.array(re.findall(r"Tm \((\d+)\) Tj", s), float)
    fy = np.polyfit(labels[:5], ticks[:5, 1], 1)
    fx = np.polyfit(labels[5:], ticks[5:, 0], 1)
    x = np.linspace(0, 1, 1000)
    expect = np.column_stack([np.polyval(fx, 100*x), np.polyval(fy, 100*(1-np.sqrt(x)))])
    check(points, expect, .01)
    marks = np.array(re.findall(r"(?m)^([\d.]+) ([\d.]+) m ([\d.]+) ([\d.]+) l S$", s), float)
    guides = [(marks[0, 0]-fx[1])/fx[0], (marks[1, 1]-fy[1])/fy[0]]
    check(guides, [75, 100*(1-sqrt(.75))], .002)
    print("Figure 10.1 vertices, max error (pt), dashed guides",
          len(points), np.max(abs(points-expect)), guides)


audit_curve()
for sr, sd in [(1.5, .03), (2, .20/sqrt(1000)), (3, None)]:
    print("Core SR", sr, "market variance share %", 100*.5**2/(.5**2+sr**2))
    if sd is not None:
        ratio = sd*.5/(.15*sr)
        print("Core SD %, market GMV / core, / total, second printed formula",
              100*sd, ratio, ratio/(1+ratio), sd*sr/(.15*.5))
print("Volume days and liquidation days", 20/10, 20/(.04*10))
print("Minimum holdings and break-even return ratio", ceil(1/.20), sqrt(100/5))
print("Sharpe multipliers, five versus 100 equal positions",
      [1/np.linalg.norm(np.ones(k)/k) for k in (5, 100)])
print("Alpha ratio to remaining 95 if denominator excludes top five", 1+sqrt(100/5))
cpr, count, max_size = rows(L, range(136, 145), start=0).T
limits = 100*cpr**2/count
check(limits, max_size, .050001)  # 2.25 is a halfway case
print("Table 10.4, continuous capacity %", limits)
print("50% of GMV would require ratios for 20, 200", np.sqrt(.50*np.array([20, 200])))
print("Limits at ratio 2, 20/100/200 names, minimum count at a 4.5% limit",
      4/np.array([20, 100, 200]), ceil(1/.045))
print("Maximum capacity at CPR 0.8, 100 stocks", 100*(.8**2/100))
print("Free directions if 15 independent constraints on 80 stocks", 80-15)
print("Illustration of signed single-factor caps. A 1% budget, down 5%, up 10%",
      -.01/.10, .01/.05)
print("Illustrative 1% annual SD into 1% one-week shock, in scaled weekly SDs", sqrt(52))

print("\n§10.3  Theme example. Betas and volatilities are assumptions.")
a, beta, x = rows(L, range(192, 198)).T
check(a, hold)
check(a*beta, x)
check(x.sum(), rows(L, [199])[0, 0])
sd_theme = .12
single = abs(x)*sd_theme
diag = single @ single
common = (x.sum()*sd_theme)**2
parts = np.array([factor**2, common, idio**2-diag])
print("Exposures, total, +5% contribution, annual SD", x, x.sum(), .05*x.sum(), sqrt(common))
print("Six SDs and diagonal variance, full vs printed precision",
      single, diag, single.round(2) @ single.round(2))
print("Components, variance, SD, %", parts, parts.sum(), sqrt(parts.sum()), 100*parts/parts.sum())
check(100*parts/parts.sum(), [14.6, 12.4, 73.0], .05)
print("Using printed intermediate values", 5.06**2, 13**2-18, 30.25+25.60+151)
print("Equal theme exposures, diagonal share with six", 6/6**2)
for rho in [.9, .5]:
    print("Correlation / variance removed / SD removed / SD left",
          rho, rho**2, 1-sqrt(1-rho**2), sqrt(1-rho**2))
print("Long basket Country exposure assuming $30M net and all listed in same country", 30*1)
print("Illustrative raw vs stripped unit theme with extra orthogonal unit variance", 1/(1+1), 1/1)
cross = np.array([[1., .5], [.5, 1.]])
target = np.array([1., 0.])
print("One pass leaves", target + cross@[-1., .5], "joint trade", np.linalg.solve(cross, -target))

# Chapter 4, episodes 1, 2, 4 and 5. Volatilities in daily percentage points.
B = rows(F, range(125, 135))[:, -3:]
w = rows(F, range(156, 166))[:, 0]
ols = rows(F, range(408, 418))[:, 1:]/[1, 24, 24]
D = np.diag(np.repeat([2., 1.5, 1.], [3, 4, 3])**2)
vols = np.array([1., .3, .4])
corr = np.array([[1, 0, -.25], [0, 1, .5], [-.25, .5, 1]])
cov = B @ (corr*np.outer(vols, vols)) @ B.T + D
gls = np.linalg.solve(D, B) @ np.linalg.inv(B.T @ np.linalg.solve(D, B))
noise = sqrt(ols[:, 2] @ D @ ols[:, 2])
print("Value noise, isolated share with exact and rounded inputs", noise,
      .4**2/(.4**2+noise**2), .4**2/(.4**2+.57**2))
print("Initial exposures", B.T@w)
for construction, W in (("OLS", ols), ("inverse specific variance", gls)):
    check(B.T @ W, np.eye(3))
    sell = np.linalg.solve(W.T @ cov @ W, W.T @ cov @ w)
    print(construction, "minimum-variance sales vs full offset", sell, B.T@w)
    if construction == "inverse specific variance":
        check(sell, B.T@w)
print("Two names with common variance 1 and independent specific variances 1 and 9",
      (1+1/2)/(1+(1+9)/4))

days = 400
se_beta = .36/sd_theme/sqrt(days)
print("Regression SE if 36% residual, squared NMVs and root", se_beta, a@a, np.linalg.norm(a))
print("If applied to same book, six residual SD, full min SD before stripping theme, max exposure SE",
      .36*np.linalg.norm(a), sqrt(diag+.36**2*(a@a)), sqrt(idio**2-diag)/(sd_theme*sqrt(days)))
print("Max common beta SE in this setup", sqrt(idio**2-diag)/(sd_theme*sqrt(days)*np.linalg.norm(a)))
se_cap = sqrt(idio**2-diag)/(sd_theme*sqrt(days))
print("Minimum plug-in purchase using the same volatility budget and 400 days",
      -x.sum()*(1-(se_cap/x.sum())**2))


def fraction(t):
    return 0. if abs(t) <= 1 else 1-1/t**2


for t in [0, 1, 2, 4, -4]:
    print("t and rule", t, fraction(t))
print("b=s=1: optimal fixed fraction, risk at y=0,.5,1 in units of theme variance",
      1/(1+1), [(1-y)**2+y**2 for y in (0, .5, 1)])
errors, probs = np.array([-2., 0., 2.]), np.array([.125, .75, .125])
print("b=0, s=1: error mean, second moment, expected squared exposure after plug-in",
      probs@errors, probs@(errors**2), probs@np.square([t*fraction(t) for t in errors]))
for keep in [1., .5, 0.]:
    u = a.copy()
    u[[0, 5]] *= keep
    b = u @ beta
    se = se_beta*np.linalg.norm(u)
    t = b/se
    y = fraction(t)
    print("ADBE and INTC remaining, exposure, SE, t, fraction, purchase, net",
          keep, b, se, t, y, -y*b, (1-y)*b)
buy = -x.sum()*fraction(x.sum()/(se_beta*np.linalg.norm(a)))
print("Number of single factors under 1% of total variance", (pct < 1).sum(), "of", len(pct))

print("\n§10.4  Hypothetical IPO. Factor risk needs the covariance for a finite change.")
before, added, after, grad = rows(L, range(275, 279)).T
which = [0, 2, 3, 10]
check(before, exposure[which])
check(added, 10*np.array([1, .8, 1, 1]))
check(after, before+added)
check(grad, mcfr[which])
first = added @ grad / 1000
check(first, -.007)
print("Before, additions, after, marginal $K by line and total",
      before, added, after, grad*added, 1000*first)
print("Break-even added factor SD, finite change ($K) if added SD is $300K",
      sqrt(-2*factor*first), 1000*(sqrt(factor**2 + 2*factor*first + .30**2)-factor))
ipo = 10*.60
new = np.hypot(idio, ipo)
print("Specific SD, total specific variance and SD, share, limit ratio",
      ipo, idio**2+ipo**2, new, ipo**2/new**2, .30/.60)
peer_weights = np.array([.75, .25])
peer_betas = peer_weights/(peer_weights@peer_weights)  # iid, unit-variance returns
print("Peer betas, arithmetic and basket-weighted mean",
      peer_betas, peer_betas.mean(), peer_betas@peer_weights)
k = .60/.25
lag = (k/.40)**2
for n in [36, 60, 250]:
    weight = .40**2/(.40**2+k**2/n)
    check(weight, n/(n+36))
    print("Days, SE, prior-equivalent days, weight", n, k/sqrt(n), lag, weight)
blended = (60*1.6+lag*1.)/(60+lag)
print("Beta, short at unchanged NMV day one, day 60, adjustment", blended, 10, 10*blended, 10*(blended-1))
print("If 60% peer residual and fitted beta 1.6 describe the same moments, stock SD",
      np.hypot(.60, 1.6*.25))
print("If 60% model residual also applies, required model factor SD",
      sqrt(np.hypot(.60, 1.6*.25)**2-.60**2))
print("Loss and SD comparison. Daily pre, post, pre multiple with rounded divisor, exact multiples",
      .30*10, idio/sqrt(252), new/sqrt(252), 3/(idio/16), 3*sqrt(252)/idio, 3*sqrt(252)/new)
print("Day-one exposures if peer basket matches, then if hedged twice", added-added, added-added-added)

print("\n§10.6  AXUS4-SH, inclusive trading dates, fixed dollar exposures")
fac = ["Market Intercept", "Market Sensitivity", "Volatility",
       "Medium-Term Momentum", "Profitability", "Value"]
names = ["C", "B", "V", "M", "P", "Val"]
folder = ROOT/"../../factordata"
raw = pd.concat(pd.read_csv(f, parse_dates=["date"])
                for f in sorted(folder.glob("factor_returns_????.csv"))
                if "1998" <= f.stem[-4:] <= "2020")
r = raw.pivot(index="date", columns="FactorName", values="Return").sort_index()
r = r.loc["19980102":"20200825", fac].set_axis(names, axis=1)
assert len(r) == 5699 and r.notna().all().all()
print(len(r), r.index[[0, -1]], names)
t5, t6 = rows(L, range(368, 374)), rows(L, range(394, 400))
pos = t5[:, 0]
check(t6[:, 0], pos)
check(pos[0], 100-100)
pnl = r@pos/100
periods = [("20160212", "20160307"), ("20080902", "20081120"),
           ("20090310", "20090508"), ("20070806", "20070809")]
totals = np.r_[rows(L, [375])[0], rows(L, [401])[0]]
for j, (start, end) in enumerate(periods):
    sample = r.loc[start:end]
    actual = sample.sum().values
    shown = t5[:, 1:3] if not j else t6[:, 2*j-1:2*j+1]
    check(actual.round(2), shown[:, 0])
    check(pos*shown[:, 0]/100, shown[:, 1])
    check(shown[:, 1].sum(), totals[j])
    print("Tables 10.5/6", start, end, "days", len(sample), "returns", actual.round(4),
          "printed lines", shown[:, 1], "sums printed / raw", totals[j], actual@pos/100)
print("2016 compounded Country (vs summed model returns)", 100*((1+r.loc["20160212":"20160307", "C"]/100).prod()-1))
print("Rebound / Momentum-only loss ratio", totals[2]/t6[3, 4])
print("2015 Market Sensitivity sum and compounded, %",
      r.loc["2015", "B"].sum(), 100*((1+r.loc["2015", "B"]/100).prod()-1))
scaled = (r/r.shift().rolling(63).std()).dropna()
for desc, s in [("raw", r), ("raw matched", r.loc[scaled.index]), ("scaled", scaled)]:
    print(desc, len(s), "B,M correlation full and 2016", s.B.corr(s.M),
          s.loc["2016", "B"].corr(s.loc["2016", "M"]))
print("§10.1. Dates are calendar bounds. These are factor returns, not PM outcomes.")
for start, end in [("20070808", "20070811"), ("20080801", "20081231"),
                   ("20160222", "20160304"), ("20181008", "20181201"),
                   ("20200222", "20200319"), ("20081001", "20081231"),
                   ("20090101", "20090630")]:
    sub = r.loc[start:end]
    print(start, end, len(sub), sub.index[0].date(), sub.index[-1].date(),
          "C B V M P Val %", sub.sum().values.round(4), "fixed book $M", sub.sum().values@pos/100)

sums = r.rolling(20).sum().dropna()
windows = sums.mul(pos, axis=1)/100
book = windows.sum(axis=1)
check(book, pnl.rolling(20).sum().dropna())
joint = book.idxmin()
joint_start = r.index[r.index.get_loc(joint)-19]
assert (joint_start.strftime("%Y%m%d"), joint.strftime("%Y%m%d")) == ("20090309", "20090403")
print("Table 10.7 windows, joint minimum dates", len(sums), joint_start.date(), joint.date())
printed_sum = np.zeros(2)
for j, name in enumerate(names[1:], 1):
    line = cells(L, 442+j)
    end = windows[name].idxmin()
    start = r.index[r.index.get_loc(end)-19]
    date = line[3].replace(r"\ ", " ").replace(".", "")
    assert date == f"{end:%b} {end.day}, {end.year}"
    ret = np.array([sums.loc[end, name], sums.loc[joint, name]])
    shown = np.array([line[2], line[5]], float)
    check(float(line[1]), pos[j])
    check(ret.round(2), shown)
    check(shown*pos[j]/100, np.array([line[4], line[6]], float))
    printed_sum += shown*pos[j]/100
    print(name, start.date(), end.date(), "separate, joint", ret, "pnl", shown*pos[j]/100)
check(printed_sum, rows(L, [449])[0])
print("Worst sums printed vs unrounded", printed_sum, windows.min().sum(), book.min())
iid = pnl.std()*sqrt(20)
print("Daily SD, lag 1 corr, scaled SD, rolling SD, multiples, centered signed z",
      pnl.std(), pnl.autocorr(), iid, book.std(), -book.min()/iid, -book.min()/book.std(),
      (book.min()-book.mean())/book.std())
# A check on the effect of overlapping windows and a separate covariance calculation.
offset_sd = [book.iloc[j::20].std() for j in range(20)]
centered = (pnl-pnl.mean()).to_numpy()
acov = [centered[:-j] @ centered[j:]/(len(centered)-j) for j in range(1, 20)]
print("Non-overlapping SD range over 20 alignments and SD from daily autocovariances",
      min(offset_sd), max(offset_sd), sqrt(20*pnl.var()+2*np.arange(19, 0, -1)@acov))
five = pnl.rolling(5).sum()
print("Five sessions (changelog)", r.index[r.index.get_loc(five.idxmin())-4].date(),
      five.idxmin().date(), five.min())
portion = -6/t6[3, 3]
print("Scale, shifted returns, sum on printed inputs, Momentum alone",
      portion, portion*t6[:, 3], portion*totals[2], -.06*pos[3])
print("Technology scenario $M pre- and post-hedge, IPO", .15*x.sum(), .15*(x.sum()+buy), -.30*10)
print("Example Country +10%, IPO total -30%: double count vs correct $M",
      .10*10-.30*10, .10*10+(-.30-.10)*10)

# Local research archives. No observations are downloaded or saved.
archives = ROOT/"../../../Axioma AXUS4/Axioma USE4S"


def snapshot(archive, d, kind):
    path = f"{d[:4]}/{d[4:6]}/AXUS4-SH.{d}.{kind}"
    raw_s = archive.read(path).decode("latin1").splitlines()
    fields = next(z[10:].split("|") for z in raw_s if z.startswith("#Columns: "))
    return pd.DataFrame([z.split("|") for z in raw_s if z and not z.startswith("#")],
                        columns=fields).set_index(fields[0])


def universe(archive, d):
    keep = snapshot(archive, d, "rsk")["Estimation Universe"].eq("*")
    panel = snapshot(archive, d, "exp")[fac[1:5]].astype(float)
    return panel.loc[keep]


def spread(panel, column, outputs):
    sorted_panel = panel.sort_values(column)
    n = len(panel)//10
    return n, sorted_panel.tail(n)[outputs].mean()-sorted_panel.head(n)[outputs].mean()


def check_archives():
    if not all((archives/f"{y}.zip").exists() for y in [2014, 2015, 2016]):
        print("Skipped local files. Cannot check stocks, December sort or optional quality test.")
        return
    tickers = ["CHK", "SDRL"]
    prices = {}
    for d in ["20141231", "20151231", "20160210", "20160211", "20160212", "20160307"]:
        with ZipFile(archives/(d[:4]+".zip")) as archive:
            ids = snapshot(archive, d, "idm").Ticker
            ids = ids[ids.isin(tickers)]
            quotes = snapshot(archive, d, "att").loc[ids.index, "Price"].astype(float)
            prices[d] = quotes.rename(index=ids.to_dict()).loc[tickers].to_numpy()
            print(d, "closes in ticker order", tickers, prices[d])
            if d == "20151231":
                panel = universe(archive, d)
                n, difference = spread(panel, fac[3], [fac[1]])
                print("Estimation universe, names per leg, Market Sensitivity spread",
                      len(panel), n, difference.iloc[0])
                check(n, 317)
                check(difference.iloc[0], -.83, .005)
                print("Momentum percentile", panel[fac[3]].rank(pct=True).reindex(ids.index).rename(index=ids.to_dict()))
    print("2015 price changes %, replay price changes %, chapter 5 dates %",
          100*(prices["20151231"]/prices["20141231"]-1),
          100*(prices["20160307"]/prices["20160211"]-1),
          100*(prices["20160307"]/[prices["20160212"][0], prices["20160210"][1]]-1))
    if "--quality" in sys.argv:
        base = r.loc["2014":]
        diagnostic = []
        for stamp in base.groupby(base.index.to_period("Q")).tail(1).index:
            d = stamp.strftime("%Y%m%d")
            file = archives/(d[:4]+".zip")
            if not file.is_file():
                print("Quality diagnostic incomplete. Missing", file.name)
                return
            with ZipFile(file) as archive:
                n, difference = spread(universe(archive, d), fac[4], fac[1:3])
                diagnostic.append(difference.to_numpy())
        results = np.stack(diagnostic)
        print("Profitability top-minus-bottom decile B,V, equal weight, sampled dates, means, negative counts",
              len(results), results.mean(axis=0), (results < 0).sum(axis=0))


check_archives()
