#!/usr/bin/env python3
"""Optional AXUS4-SH source check for Chapter 3 (Python 3 + NumPy).
Run from the root with python3 -B editorial/riskperformancetour/notes/t01-axioma.py
An optional argument gives the directory of the author's licensed annual zip files.
Reads members in memory. Prints comparisons and aggregates only. Extracts no files.
A cloud-only archive can take time to read. The main R script needs no zip files.
"""
import csv
import errno
import sys
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from zipfile import ZipFile

import numpy as np

ROOT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("../../../Axioma AXUS4/Axioma USE4S")
with open("output/BAC_KO_AXUS4_daily_returns.csv", newline="") as src:
    saved = list(csv.DictReader(src))
daily = {r["date"].replace("-", ""): r for r in saved}
assert len(daily) == len(saved) == 1259
fields = ("market_pct", "bac_total_pct", "ko_total_pct", "usd_cash_pct", "bac_pct", "ko_pct")


def read(z, date, suffix, model="AXUS4-SH"):
    name = f"{date[:4]}/{date[4:6]}/{model}.{date}.{suffix}"
    # A partially cached cloud file can time out on first access to a member.
    for attempt in range(3):
        try:
            lines = z.read(name).splitlines()
            break
        except OSError as exc:
            if attempt == 2 or exc.errno not in (errno.ETIMEDOUT, errno.ECANCELED):
                raise
            print("Retrying", date, suffix, flush=True)
    stamp = f"#DataDate: {date[:4]}-{date[4:6]}-{date[6:]}".encode()
    assert lines[0].strip() == stamp, name
    return lines


def records(lines):
    return (s.split(b"|") for s in lines if s and not s.startswith(b"#"))


def column(lines, field):
    return next(s for s in lines if s.startswith(b"#Columns: "))[10:].split(b"|").index(field)


def cash_level(z, date):
    lines = read(z, date, "att", "Currencies")
    idx = column(lines, b"Cumulative RFR")
    return float(next(r[idx] for r in records(lines) if r[0] == b"USD"))


def snapshot(z, date):
    ids = read(z, date, "idm")
    tk = column(ids, b"Ticker")
    cls = column(ids, b"Asset Class")
    country = column(ids, b"Country")
    common = {r[0]: r[tk] for r in records(ids) if r[cls] == b"Common Stock-C" and r[country] == b"US"}
    risk = read(z, date, "rsk")
    est = column(risk, b"Estimation Universe")
    universe = {r[0] for r in records(risk) if r[est] == b"*"}
    exposure = read(z, date, "exp")
    types = next(s for s in exposure if s.startswith(b"#Type: "))[7:].split(b"|")
    names = next(s for s in exposure if s.startswith(b"#Columns: "))[10:].split(b"|")
    inds = [i for i, t in enumerate(types) if t == b"Industry"]
    assert inds and len(types) == len(names)
    group = {}
    for r in records(exposure):
        if r[0] in common and r[0] in universe:
            active = [names[i] for i in inds if r[i] and float(r[i]) == 1]
            if len(active) == 1:
                group[r[0]] = active[0]
    lookup = {name: key for key, name in common.items() if name in (b"BAC", b"KO", b"JPM")}
    assert len(lookup) == 3
    return lookup, group


def observe(z, date, names):
    factors = read(z, date, "ret")
    market = float(next(r[1] for r in records(factors) if r[0] == b"Market Intercept"))
    attributes = read(z, date, "att")
    ix = column(attributes, b"1-Day Return")
    cc = column(attributes, b"Currency")
    row = {r[0]: float(r[ix]) for r in records(attributes) if r[cc] == b"USD" and r[ix]}
    return market, cash_level(z, date), [row.get(k, np.nan) for k in names]


def sample(year):
    dates = [d for d in daily if d.startswith(str(year))]
    archive = ROOT / f"{year}.zip"
    with ZipFile(archive) as z:
        available = sorted(s.split(".")[-2] for s in z.namelist()
                           if "/AXUS4-SH." in s and s.endswith(".ret"))
        assert available == dates
        lookup, first = snapshot(z, dates[0])
        last_lookup, last = snapshot(z, dates[-1])
        assert lookup == last_lookup
        # Both endpoints in the estimation universe, same industry at both endpoints.
        names = sorted(k for k in first if first[k] == last.get(k))
        assert set(lookup.values()) <= set(names)
        obs = []
        for i, date in enumerate(dates, 1):
            obs.append(observe(z, date, names))
            if i == 1 or i % 50 == 0:
                print(year, "read", i, "of", len(dates), flush=True)
    return dates, lookup, first, names, obs


def average_pair_corr(centered):
    # The squared norm of the sum of unit vectors is n + 2 sum_{i<j} corr(i,j).
    unit = centered / np.linalg.norm(centered, axis=0)
    n = unit.shape[1]
    total = unit.sum(axis=1)
    return (total @ total - n) / (n * (n - 1))


def audit(data, previous):
    dates, lookup, first, names, obs = data
    market, levels, daily_total = map(np.array, zip(*obs))
    cash = 100 * (levels / np.r_[previous, levels[:-1]] - 1)
    bac, ko, jpm = [names.index(lookup[k]) for k in (b"BAC", b"KO", b"JPM")]
    a, b = daily_total[:, bac], daily_total[:, ko]
    raw = np.column_stack([market, a, b, cash, a - cash, b - cash])
    stored = np.array([[float(daily[d][k]) for k in fields] for d in dates])
    err = np.abs(raw - stored)
    print(dates[0], dates[-1], len(dates), "max errors (pp)", err.max(axis=0), flush=True)
    np.testing.assert_allclose(raw, stored, rtol=0, atol=1e-10)
    valid = np.isfinite(daily_total).all(axis=0)
    assert valid[[bac, ko, jpm]].all()
    ids = np.array(names)[valid].tolist()
    y = daily_total[:, valid] - cash[:, None]
    y -= y.mean(axis=0)
    m = market - market.mean()
    slope = m @ y / (m @ m)
    residual = y - np.outer(m, slope)
    np.testing.assert_allclose(residual.mean(axis=0), 0, atol=1e-10)
    np.testing.assert_allclose(m @ residual / (m @ m), 0, atol=1e-10)
    resid_sd = np.linalg.norm(residual, axis=0)
    assert np.all(resid_sd > 0)
    normalized = residual / resid_sd
    print("All pairs, mean correlation before and after the market fit:",
          round(average_pair_corr(y), 6), round(average_pair_corr(residual), 6))
    groups = defaultdict(list)
    for i, key in enumerate(ids):
        groups[first[key]].append(i)
    pairs = []
    for group in groups.values():
        if len(group) < 2:
            continue
        block = normalized[:, group]
        pairs.append((block.T @ block)[np.triu_indices(len(group), 1)])
    corr = np.concatenate(pairs)
    i, j = (ids.index(lookup[t]) for t in (b"BAC", b"JPM"))
    assert first[ids[i]] == first[ids[j]]
    np.testing.assert_allclose(normalized[:, i] @ normalized[:, j],
                               np.corrcoef(residual[:, i], residual[:, j])[0, 1])
    assert len(corr) == sum(len(g) * (len(g)-1) // 2 for g in groups.values())
    print(dates[0][:4], "eligible, complete, beta>0, beta>2, max beta:",
          len(names), len(ids), sum(slope > 0), sum(slope > 2), round(slope.max(), 4))
    print("Within-industry pairs, <=0, <.2, quartiles, BAC-JPM:",
          len(corr), sum(corr <= 0), sum(corr < .2), np.quantile(corr, [.25, .5, .75]),
          round(normalized[:, i] @ normalized[:, j], 6), flush=True)
    print(f"Within-industry percentages: <=0 {np.mean(corr <= 0):.1%}, <.2 {np.mean(corr < .2):.1%}")
    return levels[-1]


if __name__ == "__main__":
    with ZipFile(ROOT / "2015.zip") as previous_archive:
        prev = cash_level(previous_archive, "20151231")
    print("Checking", fields, flush=True)
    with ThreadPoolExecutor(max_workers=5) as pool:
        for result in pool.map(sample, range(2016, 2021)):
            prev = audit(result, prev)
    print("All 1,259 dates and six return columns checked.")
