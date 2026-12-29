"""Turn 1 arithmetic and figure audit of Understand Factors (understandfactors-v0).
Run from the book root with python3 -B editorial/understandfactors/notes/t01-critic-math-codex-check.py
Needs numpy, pandas and Poppler pdftotext. No network calls or output files.
External source data are read in place. Missing local data are reported as skips.
--full-mh also compares the historical panel with all 2,769 AXUS4-MH return files.
No backtest, holdings reconstruction or estimate of a population premium is implied.
"""

from concurrent.futures import ThreadPoolExecutor
from datetime import date, timedelta
from io import BytesIO
from pathlib import Path
from statistics import NormalDist
from zipfile import ZipFile
import math
import re
import subprocess
import sys
import zlib

import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parents[3]
FIG = ROOT / "figures"
AX = ROOT / "../../../Axioma AXUS4"
SH_DIR = ROOT / "../../factordata"
MH_CSV = ROOT / "../../Portfolio Management for Fundamental Investors/factorreturns.csv"
CHAPTER = "chapter_factoradvanced_wiley.tex"
BASE = "552644a144b0f44d8501dc3cb19913cc42231d5d"
MKT, BETA, VOL, MOM = "Market Intercept", "Market Sensitivity", "Volatility", "Medium-Term Momentum"
STYLES = [MKT, BETA, VOL, MOM, "Earnings Yield", "Profitability", "Value", "Dividend Yield"]
NORMAL = NormalDist()
TICKERS = ["FB", "MSFT", "GOOG", "IBM", "NFLX", "AMZN"]
ORIGIN = pd.Timestamp("1970-01-01")


def tables():
    try:
        src = subprocess.check_output(["git", "show", BASE + ":" + CHAPTER],
                                      cwd=ROOT, stderr=subprocess.DEVNULL).decode()
    except (FileNotFoundError, subprocess.CalledProcessError):
        print("Base unavailable, expecting the working source to be v0.")
        src = (ROOT / CHAPTER).read_text()
    # splitlines also handles the bare CRs in the commented xtable input.
    inputs, country, momentum = {}, {}, {}
    for line in src.splitlines():
        line = line.strip()
        m = re.match(r"^%'(\w+)'\s*,(.*)", line)
        if m:
            inputs[m[1]] = [int(x) for x in re.findall("[01]", m[2])]
        if re.match(r"^[A-Z]+ *&", line):
            name, *cells = [c.strip() for c in line.split("\\\\")[0].split("&")]
            if len(cells) == 6:
                country[name] = list(map(int, cells))
            elif len(cells) == 3:
                momentum[name] = list(map(float, cells))
    assert len(country) == 18 and inputs == country and list(momentum) == TICKERS
    x = pd.DataFrame.from_dict(country, orient="index")
    assert x.shape == (18, 6) and x.isin([0, 1]).all().all()
    print("5.1 matched 108/108 by ticker. Column sums", x.sum().tolist())
    for label, v in [("countries", x.iloc[:, :2]), ("sectors", x.iloc[:, 2:])]:
        print("Non-unit sums", label, v.sum(axis=1).loc[lambda s: s != 1].to_dict())
    r, tf, mo = np.array(list(momentum.values())).T
    expected_mo = np.zeros_like(mo)
    expected_mo[r.argsort()[:2]] = -1
    expected_mo[r.argsort()[-2:]] = 1
    np.testing.assert_array_equal(mo, expected_mo)
    print("5.2", TICKERS, "sum of printed percentages", r.sum())
    for label, w in [("TF", tf), ("MO", mo), ("proportional TF", tf.sum()*r/r.sum())]:
        print(label, w.round(6), "net/gross ($m)", w.sum(), abs(w).sum())
    print("TF in $m per percentage point", (tf/r).round(6))
    # Check the fund-flow diagram as a graph. It has no quantitative observations.
    edges = re.findall(r"\\draw\[apm arrow\] \((\w+)\.\w+\).*?\((\w+)\.\w+\)", src)
    assert len(edges) == 5 and len(set(sum(map(list, edges), []))) == 5
    print("5.7", edges)
    return r


def displays():
    print("Country, two equal sectors (%)", np.mean([.70, .40]), np.array([.70, .40])-.55)
    nmv = np.array([2., -2.])
    print("Country exposure", nmv @ np.ones(2), "individual countries", nmv @ np.eye(2))
    for w in [.5, 80/81, 79/80]:
        age = np.arange(10000)
        weight = w**age
        print("decay", w, "first weights", weight[:3], "sum(t*w^t)", age @ weight,
              "normalized ages starting at 0 and 1", np.average(age, weights=weight),
              np.average(age+1, weights=weight))
        assert np.isclose(age @ weight, w/(1-w)**2)
    beta, a = np.array([.8, 1.8]), np.array([.8, .2])
    scale = beta.std(ddof=1)  # same sample convention as Chapter 4
    z = (beta-beta.mean())/scale
    print("benchmark raw, EW-centered, benchmark-centered",
          a @ beta, a @ z, a @ ((beta-a @ beta)/scale))
    print("upper normal tails (%)", [100*NORMAL.cdf(-i) for i in (1, 2, 3)])
    market = np.array([-1., 0., 1.])
    for stock in [market, 2*market]:
        slope = np.cov(stock, market)[0, 1]/market.var(ddof=1)
        rho = np.corrcoef(stock, market)[0, 1]
        np.testing.assert_allclose(slope, rho*stock.std()/market.std())
        print("rho, beta", rho, slope)
    # Hypothetical F&P security market line with financing wedge psi.
    lo, hi = .5, 1.5
    premium, psi = .06, .02
    el, eh = [beta*premium + psi*(1-beta) for beta in (lo, hi)]
    print("expected excess L,H, equal-dollar L-H, BAB", el, eh, el-eh, el/lo-eh/hi)
    print("short skew example: two equiprobable outcomes, third central moment",
          np.mean(np.array([-.2, .2])**3))
    print("age of prior 13F snapshot on nominal deadline",
          (date(2019, 9, 30)+timedelta(days=45)-date(2019, 6, 30)).days)
    # Unit long appreciates against an unchanged short. Starting scores are lagged.
    print("long-short gain, ending exposure at unchanged scores", 1.1-1, 1.1*(-1)-1*(+1))
    for assets in (80., 120.):
        # Zero rates and dividends, unit time, face 100, 30% asset volatility.
        d1 = (math.log(assets/100)+.5*.30**2)/.30
        delta = NORMAL.cdf(d1)
        equity = assets*delta - 100*NORMAL.cdf(d1-.30)
        print("Merton A, equity, dollar delta, elasticity", assets, equity, delta, assets*delta/equity)
    k, m, g = .5, .066, .04
    next_payout = k*(1+g)  # current earnings are 1
    price = next_payout/(m-g)
    pv = sum(k*((1+g)/(1+m))**t for t in range(1, 3000))
    np.testing.assert_allclose([pv, price, (1+g)/price, 1/price], [20, 20, .052, .05])
    print("Gordon trailing/forward P/E, trailing/forward earnings yield",
          price, price/(1+g), 1/price, (1+g)/price)
    print("implied g at forward yields 4% and 6%", [m-k*y for y in (.04, .06)])


def content(stem):
    """Inflate just the vector page stream of a one-page PDF used in v0."""
    data = (FIG / (stem + ".pdf")).read_bytes()
    streams = []
    for m in re.finditer(rb"\bstream\r?\n", data):
        try:
            stream = zlib.decompress(data[m.end():])
        except zlib.error:
            continue
        if stream.startswith((b"q", b"1 J")):
            streams.append(stream)
    return max(streams, key=len).decode("latin-1")


def curve(stem):
    s = content(stem)
    path = max(s.split("\nS\n"), key=len)
    points = np.array(re.findall(r"(?m)^([\d.]+) ([\d.]+) [ml]$", path), float)
    # Use short ticks and their numeric labels. No fitting to the series.
    labels = re.findall(r"Tm \(([-0-9.]+)\) Tj", s)
    ticks = np.array(re.findall(r"(?m)^([\d.]+) ([\d.]+) m\n([\d.]+) ([\d.]+) l\nS$", s), float)
    ticks = ticks[-len(labels):]
    xt = ticks[ticks[:, 0] == ticks[:, 2], 0]
    yt = ticks[ticks[:, 1] == ticks[:, 3], 1]
    years = pd.to_datetime(labels[-len(xt):], format="%Y")
    fx = np.polyfit((years-ORIGIN).days, xt, 1)
    fy = np.polyfit(np.array(labels[:-len(xt)], float), yt, 1)
    return points, fx, fy


def compare(figure, stem, r):
    xy, fx, fy = curve(stem + "_ts")
    assert r.index.is_unique and r.index.is_monotonic_increasing
    fitted = np.column_stack([np.polyval(fx, (r.index-ORIGIN).days), np.polyval(fy, r.cumsum())])
    assert xy.shape == fitted.shape
    err = np.max(np.abs(fitted-xy))
    print(figure, stem, len(r), r.index[0].date(), r.index[-1].date(),
          "end in graph units", round(r.sum(), 7), "max point error (pt)", round(err, 5))
    assert err < .012


def drawdowns(r):
    s = r.cumsum()
    return s-s.cummax().clip(lower=0)


def style_series():
    # figures/factorplots.R, lines 68-90. Returns in the CSV are in percent.
    df = pd.concat([pd.read_csv(p, parse_dates=["date"])
                    for p in sorted(SH_DIR.glob("factor_returns_????.csv"))])
    sh = df.pivot(index="date", columns="FactorName", values="Return").sort_index()/100
    assert sh.shape == (5699, 82) and sh.notna().all().all()
    for fig, name in zip(["5.2", "5.3", "5.5", "5.9", "5.11a", "5.11b", "5.11c", "5.11d"], STYLES):
        compare(fig, "Beta" if name == BETA else name, sh[name])
    r = sh[STYLES]
    print("Daily sums, annualized mean and SD (252), additive trough from high, run from low, sample skew")
    print(pd.DataFrame({"sum": r.sum(), "mean": 252*r.mean(), "sd": np.sqrt(252)*r.std(),
                        "DD": drawdowns(r).min(), "run": -drawdowns(-r).min(),
                        "skew": r.skew()}).round(5).to_string())
    print("Negative market days, beta positive on market down, beta negative on market up",
          (r[MKT] < 0).sum(), ((r[MKT] < 0) & (r[BETA] > 0)).sum(),
          ((r[MKT] > 0) & (r[BETA] < 0)).sum())
    print("Return correlations\n", r[[MKT, BETA, VOL, "Profitability"]].corr().round(4).to_string())
    for name in [MKT, MOM, "Short-Term Momentum"]:
        print(name, "lag 5 autocorrelation for returns and absolute returns",
              sh[name].autocorr(5), sh[name].abs().autocorr(5))
    print("2007-17 only", r.loc["2007":"2017"].sum().round(5).to_dict())
    print("positive calendar sums", (r.loc[:"2019"].groupby(lambda d: d.year).sum() > 0).sum().to_dict())
    for year in ["2007", "2008", "2009", "2016"]:
        y = r.loc[year]
        print(year, "MOM sum, annualized SD, min DD", y[MOM].sum(), y[MOM].std()*252**.5,
              drawdowns(y[MOM]).min(), "beta, vol sums", y[BETA].sum(), y[VOL].sum())
    print("Feb-Mar 2016 SH momentum sum", r.loc["2016-02":"2016-03", MOM].sum())
    return sh


def crowding():
    # figures/factorplots.R lines 15-30. Work in file order through the initial duplicates.
    c = pd.read_csv(FIG / "CIG_revised.csv")
    c.index = pd.to_datetime(c.date, format="%m/%d/%Y")
    raw = c[["sint", "hfnd"]].pct_change(fill_method=None).dropna()
    raw = raw.loc[raw.index > "2007-01-08"].set_axis(["Short Interest", "13F"], axis=1)
    centered = raw-raw.mean()
    compare("5.6", "Short Interest", centered["Short Interest"]*100)
    compare("5.8", "13F", centered["13F"])
    print("SI, 13F raw sums", raw.sum().to_numpy(), "raw compounded", ((1+raw).prod()-1).to_numpy())
    for label, f in [("raw", raw), ("demeaned", centered)]:
        for start, end in [("2008", "2008"), ("2009", "2020"), ("2015-07", "2016-03")]:
            y = f.loc[start:end]
            dd = drawdowns(y["13F"])
            trough = dd.idxmin()
            peak = y.loc[:trough, "13F"].cumsum().idxmax()
            print(label, start, end, "sums in decimals", y.sum().round(6).tolist(),
                  "13F DD", round(dd.min(), 6), peak.date(), trough.date())


def flat(d, model, kind):
    path = AX / d[:4] / d[4:6] / f"{model}.{d}.{kind}"
    raw = path.read_bytes()
    head = next(row[10:] for row in raw.splitlines() if row.startswith(b"#Columns: "))
    return pd.read_csv(BytesIO(raw), comment="#", sep="|", names=head.decode().split("|"),
                       index_col=0, encoding="latin1", quoting=3, low_memory=False)


def compression():
    # Read the curve independently of the proxy test. This recovers plotted values only.
    points, fx, fy = curve("beta_compression")
    lines = re.findall(r"(?m)^([\d.]+) 31.91 m [\d.]+ 498.52 l S$", content("beta_compression"))
    dates = pd.to_datetime(np.rint((np.array(lines, float)-fx[1])/fx[0]), unit="D")
    assert dates.strftime("%Y-%m-%d").tolist() == ["2008-09-01", "2009-01-01"]
    print("5.4 dashed markers", dates.date)
    days = (points[:, 0]-fx[1])/fx[0]
    assert np.abs(days-np.rint(days)).max() < .05
    b = pd.Series((points[:, 1]-fy[1])/fy[0], index=pd.to_datetime(np.rint(days), unit="D"))
    assert b.index.is_unique and len(b) == 752
    fall = b.loc["2008-09":"2008-12"]
    print("5.4 decoded", len(b), b.index[0].date(), b.index[-1].date(),
          "first, lowest, last in Sep-Dec 2008", fall.iloc[0], fall.min(), fall.iloc[-1],
          fall.idxmin().date(), "changes vs Sep 2", fall.min()/fall.iloc[0]-1, fall.iloc[-1]/fall.iloc[0]-1)
    # An ETF's holdings and a vendor's historical beta are only a diagnostic proxy.
    for day in [fall.index[0], fall.idxmin(), fall.index[-1]]:
        d = day.strftime("%Y%m%d")
        etfs = flat(d, "Composite-ETF-US", "idm")
        iwv, = etfs.index[etfs.Ticker == "IWV"]
        ids = flat(d, "Composite-ETF-US", "cst").loc[iwv, "Constituent AxiomaID"]
        bet = flat(d, "AXUS4-MH", "bet")["Historical Beta"].reindex(ids).dropna()
        print(day.date(), "plot vs IWV proxy", b[day], bet.quantile(.75)-bet.quantile(.25),
              "coverage", len(bet), "/", len(ids))


def pdf_matrix():
    # Horizontal axis names repeat the left labels. Read the latter bottom to top.
    doc = subprocess.check_output(["pdftotext", "-layout", str(FIG / "allfactors3b_cor.pdf"), "-"],
                                  text=True)
    labels = [s[:66].strip().replace("−", "-") for s in doc.splitlines() if s[:66].strip()]
    names = [MKT if s == "Market" else s for s in labels[:82][::-1]]
    assert len(set(names)) == 82
    s = " ".join(content("allfactors3b_cor").split())
    colors = []
    for m in re.finditer(r"([\d.]+ [\d.]+ [\d.]+) sc |12\.89 12\.89 re B", s):
        if m[1]:
            color = list(map(float, m[1].split()))
        else:
            colors.append(color)
    rgb = np.array(colors).reshape((82, 82, 3))
    # ggplot2 gradient: blue-white-red with piecewise linear interpolation in CIE Lab.
    # The Lab transform is affine in the three cube roots for these endpoint colors.
    mat = np.array([[.4124564, .3575761, .1804375], [.2126729, .7151522, .0721750],
                    [.0193339, .1191920, .9503041]])
    white = mat.sum(axis=1)
    endpoints = np.array([[0., 0, 1], [1, 1, 1], [1, 0, 0]])
    roots = np.cbrt(endpoints @ mat.T/white)
    grid = np.arange(-100, 101)/100
    q = np.column_stack([np.interp(grid, [-1, 0, 1], v) for v in roots.T])
    xyz = np.where(q > 6/29, q**3, 3*(6/29)**2*(q-4/29))*white
    lin = np.maximum(0, xyz @ np.linalg.inv(mat.T))
    srgb = np.where(lin < .0031308, 12.92*lin, 1.055*lin**(1/2.4)-.055)
    palette = np.rint(255*srgb.clip(0, 1))/255
    dist = np.abs(rgb[:, :, None, :]-palette).max(axis=3)
    assert dist.min(axis=2).max() < .0045  # within one 8-bit step + PDF decimal rounding
    return names, grid[dist.argmin(axis=2)]


def heat_and_qq(mh):
    # The two transformations in figures/factor_return_plot.R (not its stale paths).
    z = (mh/mh.rolling(63).std(ddof=1).shift(1)).dropna()
    print("5.1 and 5.10", len(z), z.index[0].date(), z.index[-1].date())
    names, observed = pdf_matrix()
    assert set(mh.columns) == set(names)
    q = z[names].corr().to_numpy()
    np.testing.assert_array_equal(q.round(2), observed)
    as_captioned = mh.loc["2008":"2017", names].corr().to_numpy().round(2)
    print("5.1 cells matched", q.size, "raw 2008-17 mismatches", (observed != as_captioned).sum())
    # Half-open row/column ranges of the six outlined regions, ordered from lower left.
    blocks = [(2, 5, 71, 78), (9, 12, 71, 76), (9, 12, 60, 66),
              (52, 58, 78, 82), (9, 12, 33, 38), (9, 12, 23, 28)]
    for i, (a, b, c, d) in enumerate(blocks, 1):
        v = q[a:b, c:d]
        print(i, names[a], "to", names[b-1], "x", names[c], "to", names[d-1],
              v.size, "min/mean/max", np.round([v.min(), v.mean(), v.max()], 5))
    for a, b in [(9, 12), (14, 20), (51, 58), (60, 66)]:
        v = q[a:b, a:b][np.triu_indices(b-a, 1)]
        print("cluster starting at", names[a], np.round([v.min(), v.mean(), v.max()], 5))
    i, j = np.unravel_index(np.triu(q, 1).argmax(), q.shape)
    print("highest individual pair", names[i], names[j], q[i, j])
    print("vol, market, sensitivity\n", q[9:12, 9:12])
    # Each circle starts at its leftmost point. Its first cubic ends at the top center.
    s = " ".join(content("Medium-Term Momentum_hist").split())
    pts = np.array(re.findall(r"cm [\d.]+ ([\d.]+) m (?:[\d.]+ ){4}([\d.]+) [\d.]+ c ", s), float)
    y = (pts[:, 0]-337.70)*5/(337.70-174.99)  # labeled ticks -5 and 0
    x = (pts[:, 1]-392.125)*4/(575.12-209.13)  # ticks -2, 0, +2
    r = z[MOM]
    expected = np.array([NORMAL.inv_cdf((rank-.5)/len(r)) for rank in r.rank()])
    np.testing.assert_allclose(x, expected, rtol=0, atol=.00008)
    np.testing.assert_allclose(y, r, rtol=0, atol=.00023)
    print("5.10 matched x/y pairs", len(x), "max errors", abs(x-expected).max(), abs(y-r).max())
    print("5.10 quantiles", r.quantile([0, .01, .05, .95, .99, 1]).round(6).to_dict(),
          "min date", r.idxmin().date(), "normal .05", NORMAL.inv_cdf(.05),
          "SD, sample skew, excess kurtosis", r.std(), r.skew(), r.kurt(),
          "below -3, above +3", (r < -3).sum(), (r > 3).sum())


def medium_horizon():
    panel = pd.read_csv(MH_CSV, parse_dates=["Date"]).pivot(index="Date", columns="Factor",
                                                          values="Return").sort_index()
    assert panel.shape == (2769, 82) and panel.notna().all().all()
    heat_and_qq(panel)
    if "--full-mh" in sys.argv:
        def read(path):
            lines = (l.split("|") for l in path.read_text().splitlines() if l and l[0] != "#")
            return {r[0]: float(r[1]) for r in lines}
        files = sorted(AX.glob("20??/??/AXUS4-MH.*.ret"))
        if not files:
            raise FileNotFoundError("No MH daily archive")
        dates = pd.to_datetime([p.name.split(".")[1] for p in files])
        with ThreadPoolExecutor(6) as pool:
            daily = pd.DataFrame(list(pool.map(read, files)), index=dates)
        assert panel.index.equals(dates) and set(daily) == set(panel)
        np.testing.assert_allclose(panel, daily[panel.columns], atol=1e-11, rtol=0)
        print("MH panel verified against daily files", panel.size)
    return panel


def archive(year):
    return ZipFile(AX / "Axioma USE4S" / f"{year}.zip")


def member(d, kind):
    return f"{d[:4]}/{d[4:6]}/AXUS4-SH.{d}.{kind}"


def records(z, d, kind):
    return (s.split(b"|") for s in z.read(member(d, kind)).splitlines() if s and not s.startswith(b"#"))


def identify(z, d, names):
    return {r[0]: r[4].decode() for r in records(z, d, "idm") if r[4].decode() in names}


def quotes(start, end, names):
    data = {}
    for year in range(int(start[:4]), int(end[:4])+1):
        with archive(year) as z:
            days = sorted(m[1] for f in z.namelist() if (m := re.search(r'AXUS4-SH\.(\d{8})\.att$', f))
                          and start <= m[1] <= end)
            ids = identify(z, days[0], names)
            assert ids == identify(z, days[-1], names) and set(ids.values()) == set(names)
            for d in days:
                found = {ids[r[0]]: (float(r[3]), float(r[6])/100)
                         for r in records(z, d, "att") if r[0] in ids}
                data[d] = [found[n] for n in names]
    vals = np.array(list(data.values()))
    return [pd.DataFrame(v, index=list(data), columns=names) for v in (vals[:, :, 0], vals[:, :, 1])]


def stock_table(printed):
    with archive(2019) as z:
        for r in records(z, "20191127", "idm"):
            if r[4] in (b"WMT", b"F", b"MGI", b"BBD", b"L"):
                print("5.1 US file only", *(a.decode() for a in r[4:7]))
    p, r = quotes("20181123", "20191129", TICKERS)
    assert "20191128" not in p.index
    for a, b in [("20181127", "20191127"), ("20181128", "20191127"),
                 ("20181128", "20191129"), ("20181129", "20191126")]:
        tr = 100*((1+r.loc[a:b].iloc[1:]).prod()-1)
        pr = 100*(p.loc[b]/p.loc[a]-1)
        print(a, b, len(p.loc[a:b])-1, "sessions")
        for kind, y in [("price", pr), ("total", tr)]:
            print(kind, y.round(4).tolist(), "matches to 0.1%",
                  list(y.index[np.isclose(y.round(1), printed)]))
        print("$3m proportional to unrounded total returns", (3*tr/tr.sum()).round(5).tolist())
    fb = pd.read_csv(FIG / "FB.csv", index_col=0)["Close"]
    print("FB independent price check", fb["2019-11-26"]/fb["2018-11-29"]-1)


def energy():
    syms = ["CHK", "SDRL"]
    p, r = quotes("20160129", "20160331", syms)
    with archive(2016) as z:
        ids = identify(z, p.index[0], syms)
        # Use exposures fixed before each subsequent trading day.
        values = {n: [] for n in syms}
        for day in p.index[:-1]:
            head = next(l[10:] for l in z.read(member(day, "exp")).splitlines()
                        if l.startswith(b"#Columns: "))
            j = head.split(b"|").index(MOM.encode())
            for row in records(z, day, "exp"):
                if row[0] in ids:
                    values[ids[row[0]]].append(float(row[j]))
        for sym in syms:
            y = p[sym].iloc[1:]
            b = (y/y.cummin()).idxmax()
            a = y.loc[:b].idxmin()
            gain = y[b]/y[a]-1
            np.testing.assert_allclose(gain, (1+r.loc[a:b, sym].iloc[1:]).prod()-1, atol=1e-6)
            assert len(values[sym]) == len(y)
            print(sym, "Feb-Mar close run", a, y[a], b, y[b], gain, "two months", y.iloc[-1]/p[sym].iloc[0]-1,
                  "range of prior SH loadings", min(values[sym]), max(values[sym]))
    for d in ["20140102", "20140701", "20141231", "20151231"]:
        by_symbol = {v: k.decode() for k, v in ids.items()}
        print(d, "CHK, SDRL prices", flat(d, "AXUS4-MH", "att").loc[
            [by_symbol[s] for s in syms], "Price"].tolist())


def variants(sh):
    for d in ["20160229", "20161110", "20181128", "20191127"]:
        with archive(d[:4]) as z:
            ret = pd.Series({r[0].decode(): float(r[1])/100 for r in records(z, d, "ret")})
            np.testing.assert_allclose(ret.loc[sh.columns], sh.loc[d], atol=1e-12, rtol=0)
            print("SH return file check", d, len(sh.columns), "matched columns")


def local_data(fn, *args):
    try:
        return fn(*args)
    except FileNotFoundError as exc:
        print("SKIP", fn.__name__, exc)


if __name__ == "__main__":
    printed = tables()
    displays()
    crowding()
    sh = local_data(style_series)
    mh = local_data(medium_horizon)
    if sh is not None and mh is not None:
        print("SH vs MH raw daily MOM correlation", sh[MOM].corr(mh[MOM]))
    if sh is not None:
        local_data(variants, sh)
    local_data(compression)
    local_data(stock_table, printed)
    local_data(energy)
