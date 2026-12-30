#!/usr/bin/env python3
"""Arithmetic for the hedging critic-skeptic notes. Run from anywhere.

Prints one line per check. Exits 1 if a check that the notes treat as
settled does not hold.
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd

FAILS = 0


def check(name: str, got, expected, tol=1e-6) -> None:
    global FAILS
    ok = abs(float(got) - float(expected)) <= tol
    mark = "ok" if ok else "FAIL"
    if not ok:
        FAILS += 1
    print(f"{mark:4} {name}: got {got} expected {expected}")


def main() -> int:
    # --- Table tab:riskdecomposition ---
    total, idio, factor = 14.1, 13.0, 5.5
    style_vol, ind_vol = 3.8, 392.0
    check("idio+factor vol", np.sqrt(idio**2 + factor**2), total, tol=0.02)
    # sd(X+Y) >= |sd X - sd Y|
    floor = abs(ind_vol - style_vol)
    print(f"info industry/style vol floor |392-3.8|={floor:.1f} > factor vol {factor}")
    if floor <= factor:
        global FAILS
        FAILS += 1
        print("FAIL industry vol is compatible with factor vol")
    else:
        print("ok   industry vol 392 cannot sit in a factor vol of 5.5")
    ind_from_share = np.sqrt(0.074 * total**2)
    check("industry vol implied by 7.4% of total var", ind_from_share, 3.836, tol=0.01)
    style_pct = [0, 5.05, 0.75, 0.16, 0.13, 0.06, 0.12, 0.23, 0.30, 0.50]
    ind_pct = [0.88, 1.32, 5.38, 0.12]
    check("style rows sum", sum(style_pct), 7.30, tol=1e-9)
    check("industry rows sum", sum(ind_pct), 7.70, tol=1e-9)
    check("rows sum to factor share", sum(style_pct) + sum(ind_pct), 15.0, tol=1e-9)

    exposures = {
        "mom": 320, "ms": 124, "vol": 56, "ey": 40, "value": 25,
        "growth": 52, "prof": 63, "si": 81, "hf": 85,
        "soft": 131, "comm": 154, "ehw": 329,
    }
    vols = {
        "mom": 3.11, "ms": 1.24, "vol": 0.57, "ey": 0.40, "value": 0.25,
        "growth": 0.52, "prof": 0.63, "si": 0.81, "hf": 0.86,
        "soft": 1.31, "comm": 1.54, "ehw": 3.25,
    }
    for k in exposures:
        check(f"one-percent rule {k}", vols[k] / exposures[k], 0.01, tol=0.0005)
    print(f"info Semi HW vol/|exposure| = {3.36/33:.4f} (not 0.01)")

    # --- Stock actions: momentum exposure change per $1M in the stated direction ---
    # loading * sign of the trade. BUY/COVER = +1, SELL/REDUCE = -1.
    trades = {
        "ADBE buy": -0.32,
        "MSFT sell short": -1.0,
        "CSCO reduce": -0.5,
        "IBM sell short": -0.25,
        "INTC cover": -0.52,
    }
    for name, delta in trades.items():
        print(f"info momentum dExp per $1M {name}: {delta:+.2f}")
        if delta >= 0:
            FAILS += 1
            print(f"FAIL {name} does not make the momentum short larger")

    # --- Sharpe decay: (IR-SR)/IR = 1-sqrt(p) ---
    for p, printed in [(0.95, 2.5), (0.90, 5.1), (0.85, 7.8), (0.80, 10.6), (0.75, 13.4)]:
        check(f"sharpe decay p={p}", 100 * (1 - np.sqrt(p)), printed, tol=0.06)

    # --- Market GMV, appendix ssc:mvo ---
    def share(sp, sm, sig_p, sig_m):
        return 1 / (1 + (sig_m * sp) / (sig_p * sm))

    def printed_second(sp, sm, sig_p, sig_m):
        return (sig_p / sig_m) * (sp / sm)

    def gmv_ratio(sp, sm, sig_p, sig_m):
        # g_m/g_p from the appendix
        return (sig_p / sig_m) * (sm / sp)

    check("example 1 share", 100 * share(1.5, 0.5, 0.03, 0.15), 6.25, tol=0.01)
    check("example 2 share", 100 * share(2.0, 0.5, 0.006, 0.15), 0.990, tol=0.01)
    check("example 1 second display", 100 * printed_second(1.5, 0.5, 0.03, 0.15), 60.0, tol=0.01)
    check("example 2 second display", 100 * printed_second(2.0, 0.5, 0.006, 0.15), 16.0, tol=0.01)
    check("example 1 g_m/g_p", 100 * gmv_ratio(1.5, 0.5, 0.03, 0.15), 6.6667, tol=0.01)

    # --- Single-stock limit ---
    # max percentage = (ah/al)^2 / N. Table is in percent.
    rows = [(1.0, 50, 2.0), (1.5, 50, 4.5), (2.0, 50, 8.0),
            (1.0, 100, 1.0), (1.5, 100, 2.25), (2.0, 100, 4.0),
            (1.0, 150, 2 / 3), (1.5, 150, 1.5), (2.0, 150, 8 / 3)]
    for ratio, n, pct in rows:
        check(f"cpr {ratio} n={n}", 100 * ratio**2 / n, pct, tol=0.06)
    check("cpr 2 on 20 names", 100 * 4 / 20, 20.0, tol=1e-9)
    check("cpr for a 50% cap on 20 names", np.sqrt(0.5 * 20), np.sqrt(10), tol=1e-9)
    check("four and a half", np.sqrt(100 / 5), 4.472, tol=0.01)
    # broken display: sqrt(N) * max percentage
    check("broken display at the example", np.sqrt(100) * 0.20, 2.0, tol=1e-9)

    # --- Hedge correlation ---
    check("rho 0.9 variance removed", 0.9**2, 0.81, tol=1e-12)
    check("rho 0.9 vol remaining", np.sqrt(1 - 0.81), np.sqrt(0.19), tol=1e-12)
    check("rho 0.9 vol removed", 1 - np.sqrt(0.19), 0.564, tol=0.001)
    check("rho 0.5 vol removed", 1 - np.sqrt(0.75), 0.134, tol=0.001)
    check("ten-stock value share", 0.4**2 / (0.4**2 + 0.57**2), 0.330, tol=0.002)

    # --- Theme and IPO arithmetic ---
    nmv = np.array([123.3, -13.2, 38.2, -83.5, 5.0, -51.9])
    beta = np.array([-0.20, 0.30, 0.25, 0.10, 1.20, 0.40])
    expo = nmv * beta
    check("theme exposure", expo.sum(), -42.18, tol=0.02)
    check("theme 5% pnl", 0.05 * expo.sum(), -2.109, tol=0.01)
    check("theme vol", abs(expo.sum()) * 0.12, 5.0616, tol=0.01)
    ss = np.sum(nmv**2)
    check("sum of squared NMV", ss, 26527.23, tol=0.1)
    se = 0.15 * np.sqrt(ss)
    check("theme exposure se", se, 24.43, tol=0.02)
    tstat = abs(expo.sum()) / se
    check("t stat", tstat, 1.727, tol=0.01)
    frac = 1 - 1 / tstat**2
    check("hedge fraction", frac, 0.665, tol=0.002)
    check("hedge dollars", frac * abs(expo.sum()), 28.05, tol=0.05)
    check("ipo mcfr", -0.37 * 10 - 2.20 * 8 - 1.03 * 10 + 2.46 * 10, -7.0, tol=0.02)
    check("ipo idio vol", np.sqrt(13**2 + 6**2), 14.318, tol=0.02)
    check("ipo idio share", 36 / 205, 0.1756, tol=0.001)
    check("ipo shrink beta", 0.625 * 1.6 + 0.375 * 1.0, 1.375, tol=1e-9)

    # --- Scenario PnL from the printed returns ---
    exp = {"ms": -20, "vol": -20, "mtm": 40, "prof": 20, "value": -10}
    windows = {
        "2016": {"ms": 5.87, "vol": 3.34, "mtm": -2.93, "prof": 0.70, "value": 1.16},
        "derisk": {"ms": -13.61, "vol": -12.54, "mtm": 6.37, "prof": 5.13, "value": -4.76},
        "rebound": {"ms": 15.50, "vol": 12.34, "mtm": -11.94, "prof": 1.24, "value": 8.09},
        "unwind": {"ms": 2.09, "vol": 0.51, "mtm": -2.51, "prof": -1.59, "value": -1.42},
        "worstcol": {"ms": 13.31, "vol": 8.59, "mtm": -7.69, "prof": -2.17, "value": 5.32},
        "bookworst": {"ms": 8.97, "vol": 8.20, "mtm": -4.44, "prof": 0.03, "value": 3.29},
    }
    expected_pnl = {
        "2016": -2.990, "derisk": 9.280, "rebound": -10.905,
        "unwind": -1.700, "worstcol": -8.422, "bookworst": -5.533,
    }
    for name, rets in windows.items():
        pnl = sum(exp[k] * rets[k] / 100 for k in exp)
        check(f"printed pnl {name}", pnl, expected_pnl[name], tol=0.008)
    check("daily to 20-day", 0.1914 * np.sqrt(20), 0.856, tol=0.005)
    check("worst over daily", 5.533 / (0.1914 * np.sqrt(20)), 6.46, tol=0.02)
    check("scaled rebound", 0.5025 * -10.905, -5.48, tol=0.02)

    # --- Leverage direction, table tab:leverage, n=100, min return 15, max dd 10 ---
    # Lmin = sqrt(n)/sigma * min_return / sharpe, sigma=0.20
    for sharpe, printed_min in [(1.0, 7.50), (1.5, 5.00), (2.0, 3.75), (2.5, 3.00)]:
        check(f"Lmin sharpe {sharpe}", np.sqrt(100) / 0.20 * 0.15 / sharpe, printed_min, tol=0.01)

    # --- Factor files. Country in the chapter is Market Intercept in the files. ---
    data = Path(__file__).resolve().parents[5] / "factordata"
    frames = [pd.read_csv(f) for f in sorted(data.glob("factor_returns_*.csv"))]
    raw = pd.concat(frames, ignore_index=True)
    raw["date"] = pd.to_datetime(raw["date"])
    names = [
        "Market Intercept", "Market Sensitivity", "Volatility",
        "Medium-Term Momentum", "Profitability", "Value",
    ]
    wide = (raw[raw.FactorName.isin(names)]
            .pivot(index="date", columns="FactorName", values="Return")
            .sort_index())
    claim = {
        ("2016-02-12", "2016-03-07"): {
            "Market Intercept": 10.31, "Market Sensitivity": 5.87, "Volatility": 3.34,
            "Medium-Term Momentum": -2.93, "Profitability": 0.70, "Value": 1.16,
        },
        ("2008-09-02", "2008-11-20"): {
            "Market Intercept": -52.05, "Market Sensitivity": -13.61, "Volatility": -12.54,
            "Medium-Term Momentum": 6.37, "Profitability": 5.13, "Value": -4.76,
        },
        ("2009-03-10", "2009-05-08"): {
            "Market Intercept": 33.01, "Market Sensitivity": 15.50, "Volatility": 12.34,
            "Medium-Term Momentum": -11.94, "Profitability": 1.24, "Value": 8.09,
        },
        ("2007-08-06", "2007-08-09"): {
            "Market Intercept": 1.43, "Market Sensitivity": 2.09, "Volatility": 0.51,
            "Medium-Term Momentum": -2.51, "Profitability": -1.59, "Value": -1.42,
        },
        ("2009-03-09", "2009-04-03"): {
            "Market Sensitivity": 8.97, "Volatility": 8.20,
            "Medium-Term Momentum": -4.44, "Profitability": 0.03, "Value": 3.29,
        },
    }
    for (a, b), targets in claim.items():
        sl = wide.loc[a:b]
        for fac, expv in targets.items():
            check(f"{a} {fac}", sl[fac].sum(), expv, tol=0.02)

    ends = {
        "Market Sensitivity": ("2001-05-03", 13.31),
        "Volatility": ("2020-06-15", 8.59),
        "Medium-Term Momentum": ("2000-04-14", -7.69),
        "Profitability": ("2000-01-25", -2.17),
        "Value": ("2001-01-29", 5.32),
    }
    sub = wide.loc["1998-01-02":"2020-08-25"]
    for fac, (end, expv) in ends.items():
        loc = sub.index.get_loc(pd.Timestamp(end))
        check(f"worst window {fac}", sub[fac].iloc[loc - 19:loc + 1].sum(), expv, tol=0.02)
        roll = sub[fac].rolling(20).sum()
        extreme = roll.max() if expv > 0 else roll.min()
        check(f"window is the sample extreme {fac}", extreme, sub[fac].iloc[loc - 19:loc + 1].sum(), tol=1e-6)

    book_exp = {
        "Market Sensitivity": -20, "Volatility": -20, "Medium-Term Momentum": 40,
        "Profitability": 20, "Value": -10,
    }
    pnl = sum(book_exp[f] * sub[f] / 100 for f in book_exp)
    check("book daily std", pnl.std(ddof=1), 0.1914, tol=0.00015)
    roll_pnl = pnl.rolling(20).sum()
    check("book worst 20-day pnl", roll_pnl.min(), -5.533, tol=0.002)
    check("2015 market sensitivity", wide.loc["2015", "Market Sensitivity"].sum(), -4.3, tol=0.05)
    y2016 = wide.loc["2016", ["Market Sensitivity", "Medium-Term Momentum"]]
    check("2016 raw correlation", y2016.corr().iloc[0, 1], -0.48, tol=0.01)

    print(f"\n{FAILS} failed")
    return 1 if FAILS else 0


if __name__ == "__main__":
    sys.exit(main())
