"""Read-only checks for hedging-v1 -> hedging-v2. Run with Python 3, NumPy and pandas.
Use --pdf to check the printed markers too (requires the v2 PDF and pdftotext).
Source line numbers count LF, as in git diff. Dollar quantities are in millions
unless marked K. Historical input returns are in percent.
"""
from collections import Counter
from pathlib import Path
import re
from subprocess import check_output
import sys

import numpy as np
from numpy.testing import assert_allclose as check
import pandas as pd

ROOT = Path(__file__).resolve().parents[3]
OLD, NEW = "hedging-v1", "hedging-v2"
FILES = ("chapter_hedging_wiley.tex", "chapter_limits_wiley.tex")


def read(path, rev=NEW):
    return check_output(["git", "show", f"{rev}:{path}"], cwd=ROOT).decode()


def source(path, rev=NEW):
    return [""] + read(path, rev).split("\n")


def cells(line):
    return [v.replace("$", "").replace(r"\%", "").strip()
            for v in line.split(r"\\")[0].split("&")]


def rows(lines, numbers, *columns):
    return np.array([[float(cells(lines[i])[j]) for j in columns] for i in numbers])


def markers(matches):
    pairs = [(item.strip(), decision) for group, decision in matches
             for item in group.split(",")]
    assert len(matches) == 54 and len(dict(pairs)) == len(pairs) == 67
    return dict(pairs)


def audit():
    unit = "editorial/hedging/"
    decisions = read(unit + "decisions.md").split("## Turn 5 - your decisions")[1]
    expected = dict(re.findall(
        r"^- (\d+\.\d+) .*?=> \[gemini\] (accept|modify\??|reject\??)", decisions, re.M))
    assert len(expected) == len(re.findall(r"^- \d+\.\d+ ", decisions, re.M)) == 67
    log = read(unit + "changelog.md").split("## Turn 7 - revise")[1]
    done = re.findall(r"^- (\d+\.\d+) (done|not done) -", log, re.M)
    assert len(done) == 67 and dict(done) == {
        k: "not done" if d.startswith("reject") else "done" for k, d in expected.items()}
    both = ["\n".join(read(p, rev) for p in FILES) for rev in (OLD, NEW)]
    assert markers(re.findall(r"\\deputy\{([^}]+)\}\{([^}]+)\}", both[1])) == expected
    for file in FILES:
        protected = [Counter(s for s in read(file, rev).split("\n")
                             if re.search(r"%\s*keep\s*$", s)) for rev in (OLD, NEW)]
        assert protected[0] == protected[1]
    for pattern in (r"\\label\{([^}]+)\}", r"\\index\{((?:[^{}]|\{[^{}]*\})+)\}"):
        assert Counter(re.findall(pattern, both[0])) == Counter(re.findall(pattern, both[1]))
    if "--pdf" in sys.argv:
        pdf = check_output(["pdftotext", "-layout", "-f", "217", "-l", "257",
                            "APC_2nd.pdf", "-"], cwd=ROOT).decode()
        assert markers(re.findall(
            r"\[\s*([\d,.\s]+):\s*(accept|modify\??|reject\??)\s*\]", pdf)) == expected
    print("Rulings and markers", Counter(expected.values()))
    print("Changelog", Counter(dict(done).values()))


def risk_report(h, l):
    old = source(FILES[0], OLD)
    f = rows(h, [*range(49, 59), 62, 63, 64, 66], 1, 2, 3, 4)
    share, exposure, vol, marginal = f.T
    blocks = np.array([share[:10].sum(), share[10:].sum()])
    check(blocks, rows(h, [47, 60], 1).ravel())
    euler = exposure * marginal / 1000
    given = np.array([euler[:10].sum(), euler[10:].sum()])
    check(np.round(15 * given / euler.sum(), 1), blocks)
    check([exposure[0] - exposure[10:].sum(), marginal[1] * 10], [-580, -57.6])
    total, style, industry = rows(h, [43, 47, 60], 3).ravel()
    # Equal covariance split. Subtracting the two contributions cancels the cross term.
    implied = np.sqrt(style**2 + (blocks[1] - blocks[0]) / 100 * total**2)
    check(round(implied, 1), industry)
    print("Displayed shares, exposures omitted, Euler total, normalized shares",
          blocks, exposure[0] - exposure[10:].sum(), euler.sum(), 15 * given / euler.sum())
    print("Industry from both contributions and style, Semi HW implied vol",
          implied, vol[-1] / abs(exposure[-1]))
    stock, mcfr, momentum = rows(h, range(101, 107), 1, 2, 3).T
    check(momentum, -rows(old, range(97, 103), 3).ravel())
    side = {"BUY": 1, "SELL SHORT": -1, "REDUCE": -1, "COVER": 1, "DO NOT TRADE": 0}
    order = np.array([side[cells(h[i])[4]] for i in range(101, 107)])
    check(order, [1, -1, -1, -1, 0, 1])
    assert ((mcfr * order < 0) & (momentum * order > 0)).sum() == 5
    assert order[4] == 0 and mcfr[4] < 0 and momentum[4] < 0
    print("Per $1M action, change in Momentum and local factor risk (K)",
          momentum * order, mcfr * order)
    ipo = rows(l, range(267, 271), 1, 2, 3, 4)
    check(ipo[:, [0, 3]], f[[0, 2, 3, 10]][:, [1, 3]])
    check(ipo[:, 0] + ipo[:, 1], ipo[:, 2])
    check(ipo[:, 1] @ ipo[:, 3], -7)
    check(stock, rows(l, range(184, 190), 1).ravel())


def limits(l):
    sharpe = np.array([1.5, 2, 3])
    check(np.round(100 / (1 + (sharpe / .5)**2), 1), [10, 5.9, 2.7])
    vol = np.array([.03, .20 / np.sqrt(1000)])
    allocation = 100 / (1 + .15 * sharpe[:2] / (vol * .5))
    check(allocation.round(2), [6.25, 1.04])
    # 10% and 40% independent names at equal dollars. 20M exit at 4% of actual volume.
    assert np.hypot(.10, .40) / 2 > .10
    check([20 / (.04 * 10), 20 / (.04 * 20)], [50, 25])
    print("Five-point relative losses, GMV shares %, two-name risk %",
          1 - np.sqrt(np.array([.95, .75 / .8])), allocation, np.hypot(10, 40) / 2)
    data = np.array([cells(row) for i in range(103, 107)
                     for row in l[i].split("\r") if "&" in row], dtype=float)
    cpr, n, cap = data.T
    assert len(cap) == 9
    check(np.round(100 * cpr**2 / n, 1), cap)
    check(100 * 2**2 / np.array([20, 100, 200]), [20, 4, 2])
    check(.01 / np.array([-.10, .05]), [-.10, .20])
    check(2**2 / np.array([100, 50]), [.04, .08])
    rates = np.array([.01, -.01])
    check([rates.mean(), (rates * [1, -1]).mean()], [0, .01])
    print("CPR bridge vs all 100, vs other 95, for half in 20",
          np.sqrt(100/5), 1 + np.sqrt(100/5), np.sqrt(.5 * 20))


def hedges(l):
    # Closing a position has tracking variance but reduces portfolio variance.
    start, trade = 1., -1.
    check([trade**2, (start + trade)**2 - start**2], [1, -1])
    # Ch. 4, episodes 1, 2, 4 and 5. Daily volatility in percentage points.
    ch4 = source("chapter_factorintro_wiley.tex")
    B = rows(ch4, range(125, 135), 4, 5, 6)
    core = rows(ch4, range(156, 166), 1).ravel()
    D = np.diag(np.repeat([2., 1.5, 1.], [3, 4, 3])**2)
    vol = np.array([1., .3, .4])
    F = [[1, 0, -.25], [0, 1, .50], [-.25, .50, 1]] * np.outer(vol, vol)
    cov = B @ F @ B.T + D
    V = np.linalg.solve(D, B)
    V = V @ np.linalg.inv(B.T @ V)
    check(B.T @ V, np.eye(3), atol=1e-12)
    gram, rhs = V.T @ cov @ V, V.T @ cov @ core
    joint = np.linalg.solve(gram, rhs)
    check(joint, B.T @ core)
    check(joint, [10, -25, 87.5])
    alone = rhs[2] / gram[2, 2]
    assert not np.isclose(alone, joint[2])
    ols = B @ np.linalg.inv(B.T @ B)
    noise = np.sqrt(ols[:, 2] @ D @ ols[:, 2])
    check([round(noise, 2), round(.4**2 / (.4**2 + noise**2), 2)], [.57, .33])
    print("Joint sales, Value-only numerator, denominator, sale, OLS noise",
          joint, rhs[2], gram[2, 2], alone, noise)
    # Full offset can be optimal for a particular book even with different weights.
    w, v = np.array([.6, 0, .4]), np.array([.5, .3, .2])
    check([w.sum(), v.sum(), w @ v, v @ v], [1, 1, .38, .38])

    nmv, beta, exposure = rows(l, range(184, 190), 1, 2, 3).T
    check(nmv * beta, exposure)
    b = exposure.sum()
    check(b, -42.18)
    model = (.12 * exposure) @ (.12 * exposure)
    risk = np.array([5.5**2, (.12*b)**2, 13.0**2 - model])
    check([round(model, 1), round(risk.sum(), 2)], [18., 206.85])
    check((100 * risk / risk.sum()).round(1), [14.6, 12.4, 73.0])
    check((.36 / .12) / np.sqrt(400), .15)
    print("Theme included stock by stock, revised variances, total", model, risk, risk.sum())

    def hedge(weights):
        balance = weights @ beta
        se = .15 * np.linalg.norm(weights)
        fraction = 0 if abs(balance) <= se else 1 - (se / balance)**2
        return np.array([balance, se, balance / se, fraction, -fraction * balance])

    base = hedge(nmv)
    after = hedge(nmv * [.5, 1, 1, 1, 1, .5])
    check(np.round([base[2], base[4], after[4]], 2), [-1.73, 28.03, 4.33])
    etf = .8 * 12/15
    check([etf, round(base[4] * etf), round(.665 * 42.18 * etf, 2)], [.64, 18, 17.95])
    print("Theme before, after example cuts (exposure, SE, t, fraction, buy), ETF",
          base, after, base[4] * etf)
    check([1 - 1/t**2 for t in [.5, -2, 4]], [-3, .75, .9375])
    # Basket T+F for independent T,F with unit variance, then offset F.
    package_sd = np.sqrt([2., 1.])
    rho = 1. / package_sd
    check(rho / package_sd, [.5, 1])
    check([10*(1-(8/10)**2), 9*(1-(3/9)**2)], [3.6, 8.])
    days = np.array([36, 60, 250])
    scale = (.60 / .25 / .4)**2
    weight = days / (days + scale)
    check(weight, [.5, .625, 250/286])
    target = 10 * (weight[1]*1.6 + 1-weight[1])
    check([.30/.60, target, target - 10, target - 12], [.5, 13.75, 3.75, 1.75])
    # A separate +10% theme line already includes this unit-beta IPO.
    total_return, theme_move = -.30, .10
    check(10 * np.array([theme_move + total_return,
                         theme_move + (total_return - theme_move)]), [-2, -3])
    print("IPO weights and target, unhedged theme and issuer scenarios",
          weight, target, .15*b, -.30*10)


def replays(l):
    titles = [cells(l[i])[0] for i in range(330, 336)]
    files = [ROOT / f"../../factordata/factor_returns_{year}.csv" for year in range(1998, 2021)]
    raw = pd.concat([pd.read_csv(p, parse_dates=["date"]) for p in files])
    r = raw.pivot(index="date", columns="FactorName", values="Return").sort_index()
    r = r.loc["1998-01-02":"2020-08-25", ["Market Intercept"] + titles[1:]]
    assert len(r) == 5699 and not r.isna().any().any()
    assert all(pd.Timestamp(d) in r.index for d in
               ["2007-08-06", "2007-08-09", "2018-10-08", "2018-11-30",
                "2020-02-24", "2020-03-19"])
    exp = rows(l, range(330, 336), 1).ravel()
    check(rows(l, range(356, 362), 1).ravel(), exp)
    check(rows(l, range(405, 410), 1).ravel(), exp[1:])
    pnl = r @ exp / 100
    scaled = (r / r.shift(1).rolling(63).std()).dropna()
    correlations = np.array([x.iloc[:, 1].corr(x.iloc[:, 3])
                             for x in [r, r.loc["2016"], scaled]])
    check(correlations.round(2), [-.08, -.48, .02])
    print("Correlation full, 2016, lagged 63-day vol scaled", correlations)

    def verify_table(start, col, total_row, actual, positions):
        # Like the tables, compute dollar PnL from returns printed to two decimals.
        reported, dollars = rows(l, range(start, start+len(positions)), col, col+1).T
        check(actual.round(2), reported)
        check(positions * reported / 100, dollars)
        total = float(cells(l[total_row])[col+1])
        check(dollars.sum(), total)
        print("Row, return column, displayed total, full precision", start, col,
              total, positions @ actual / 100)

    for start, col, total, a, b, count in [
            (330, 2, 337, "2016-02-12", "2016-03-07", 16),
            (356, 2, 363, "2008-09-02", "2008-11-20", 58),
            (356, 4, 363, "2009-03-10", "2009-05-08", 43),
            (356, 6, 363, "2007-08-06", "2007-08-09", 4)]:
        block = r.loc[a:b]
        assert len(block) == count
        verify_table(start, col, total, block.sum().to_numpy(), exp)

    windows = pnl.rolling(20).sum().dropna()
    assert len(windows) == 5680
    end = windows.idxmin()
    assert end == pd.Timestamp("2009-04-03") and r.loc[:end].index[-20] == pd.Timestamp("2009-03-09")
    w = r.iloc[:, 1:].rolling(20).sum().dropna()
    dates = (w * exp[1:]).idxmin()
    observed = [pd.Timestamp(cells(l[i])[3].replace(".\\", "")) for i in range(405, 410)]
    assert list(dates) == observed and len(set(dates)) == 5
    assert len({d.year for d in dates}) == 3 and end not in observed
    worst = np.array([w.loc[d, name] for name, d in dates.items()])
    # The date column interrupts the return/PnL pair in the separate-extrema block.
    display, dollars = rows(l, range(405, 410), 2, 4).T
    check(worst.round(2), display)
    check(display * exp[1:] / 100, dollars)
    check(dollars.sum(), float(cells(l[411])[4]))
    verify_table(405, 5, 411, w.loc[end].to_numpy(), exp[1:])
    check(windows, w @ exp[1:] / 100, atol=1e-12)
    multiple = -windows.min() / windows.std()
    check([round(pnl.std(), 4), round(pnl.std()*np.sqrt(20), 2),
           round(windows.std(), 2), round(multiple, 1)], [.1914, .86, 1.13, 4.9])
    check([round(-10.905*6/11.94, 1), 40*(-.06)], [-5.5, -2.4])
    print("Sessions, windows, daily SD, sqrt(20) estimate, window SD, minimum, multiple",
          len(pnl), len(windows), pnl.std(), pnl.std()*np.sqrt(20), windows.std(),
          windows.min(), multiple)


if __name__ == "__main__":
    audit()
    h, l = map(source, FILES)
    risk_report(h, l)
    limits(l)
    hedges(l)
    replays(l)
