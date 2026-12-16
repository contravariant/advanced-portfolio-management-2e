"""Quarter-to-quarter and year-over-year change in EPS for the sample.
Usage: python3 -I eps_change_stats.py <folder>
Reads quarterly_eps_8q.csv (most recent quarter first per ticker), writes eps_change_by_company.csv."""
import csv, sys, statistics as st
from collections import defaultdict
d = sys.argv[1]
def q(x, p):
    x = sorted(x); n = len(x); h = (n-1)*p; i = int(h); f = h-i
    return x[i] if i+1 >= n else x[i]*(1-f)+x[i+1]*f
def desc(name, x):
    print(f"{name}: n={len(x)} q25={q(x,.25):.1f} median={q(x,.5):.1f} q75={q(x,.75):.1f} q90={q(x,.9):.1f} mean={st.mean(x):.1f}")
rows = defaultdict(list)
for r in csv.DictReader(open(d+'/quarterly_eps_8q.csv')):
    rows[r['ticker']].append(r)
def pct(new, old):
    return 100*(new-old)/old if (new > 0 and old > 0) else None
pool = defaultdict(list); out = []
for t, rs in rows.items():
    rs = sorted(rs, key=lambda r: r['report_date'])
    e = [float(r['reported_eps']) for r in rs]; g = [float(r['gaap_eps']) for r in rs]
    c = [float(r['consensus_eps']) for r in rs]; s = [r['segment'] for r in rs]
    seq = [pct(e[i], e[i-1]) for i in range(1, len(e)) if s[i] == s[i-1]]
    yoy = [pct(e[i], e[i-4]) for i in range(4, len(e)) if s[i] == s[i-4]]
    gseq = [pct(g[i], g[i-1]) for i in range(1, len(g)) if s[i] == s[i-1]]
    sur = [pct(e[i], c[i]) for i in range(len(e))]
    seq, yoy, gseq, sur = ([v for v in x if v is not None] for x in (seq, yoy, gseq, sur))
    pool['seq'] += seq; pool['yoy'] += yoy; pool['gseq'] += gseq; pool['sur'] += sur
    med = lambda x: (st.median([abs(v) for v in x]) if x else float('nan'))
    out.append(dict(ticker=t, quarters=len(e), eps_oldest=e[0], eps_latest=e[-1],
        median_abs_seq_pct=round(med(seq),1), median_abs_yoy_pct=round(med(yoy),1),
        median_yoy_pct=round(st.median(yoy),1) if yoy else '',
        median_abs_surprise_pct=round(med(sur),1), median_abs_seq_gaap_pct=round(med(gseq),1),
        eps_chronological=' '.join(f"{v:g}" for v in e)))
with open(d+'/eps_change_by_company.csv', 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(out[0].keys())); w.writeheader(); w.writerows(out)
print("companies:", len(out))
for k, name in [('seq','|change from previous quarter| %, adjusted EPS'), ('yoy','|change from same quarter a year earlier| %'),
                ('sur','|actual vs consensus| %'), ('gseq','|change from previous quarter| %, GAAP EPS')]:
    desc("pooled " + name, [abs(v) for v in pool[k]])
print(f"signed: seq median {st.median(pool['seq']):.1f}  yoy median {st.median(pool['yoy']):.1f}  surprise median {st.median(pool['sur']):.1f}")
print(f"share of yoy changes > 0: {100*sum(v>0 for v in pool['yoy'])/len(pool['yoy']):.0f}%   share of surprises > 0: {100*sum(v>0 for v in pool['sur'])/len(pool['sur']):.0f}%")
for k in ['median_abs_seq_pct','median_abs_yoy_pct','median_abs_surprise_pct']:
    desc("across companies, " + k, [o[k] for o in out if o[k] == o[k]])
for o in sorted(out, key=lambda o: o['median_abs_seq_pct']):
    print(f"  {o['ticker']:5s} seq {o['median_abs_seq_pct']:5.1f}  yoy {o['median_abs_yoy_pct']:5.1f}  surprise {o['median_abs_surprise_pct']:5.1f}   {o['eps_chronological']}")
