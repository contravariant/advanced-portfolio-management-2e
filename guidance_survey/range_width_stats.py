import csv, sys, statistics as st
from math import erf, sqrt
d = sys.argv[1]
def q(x, p):
    x = sorted(x); n = len(x); h = (n-1)*p; i = int(h); f = h-i
    return x[i] if i+1 >= n else x[i]*(1-f)+x[i+1]*f
def desc(name, x):
    print(f"{name}: n={len(x)} min={min(x):.2f} q25={q(x,.25):.2f} median={q(x,.5):.2f} q75={q(x,.75):.2f} max={max(x):.2f} mean={st.mean(x):.2f}")
rows = list(csv.DictReader(open(d+'/large_cap_sample.csv')))
print("companies:", len(rows))
from collections import Counter
def kind(s):
    s = s.lower()
    for k in ['none','range $','range %','floor','verbal','point','qualitative']:
        if s.startswith(k): return k
    return s
print("EPS form:", Counter(kind(r['annual_eps_form']) for r in rows))
print("Revenue form:", Counter(kind(r['annual_revenue_form']) for r in rows))
w=[]; wc=[]
for r in rows:
    if r['eps_low'] and r['eps_high']:
        lo,hi=float(r['eps_low']),float(r['eps_high']); pct=100*(hi-lo)/((hi+lo)/2)
        init = 'update' not in r['fiscal_year']
        print(f"  {r['ticker']:5s} {lo:7.2f} {hi:7.2f} width ${hi-lo:.2f} = {pct:.2f}% {'(initial)' if init else '(late update)'}")
        if init: w.append(pct); wc.append(hi-lo)
desc("large-cap initial EPS width, % of midpoint", w)
desc("large-cap initial EPS width, $", wc)
rw=[]
for r in rows:
    if r['rev_unit']=='USD bn' and r['rev_low'] and r['rev_high'] and 'update' not in r['fiscal_year'] and r['annual_revenue_form'].startswith('range'):
        lo,hi=float(r['rev_low']),float(r['rev_high']); rw.append(100*(hi-lo)/((hi+lo)/2)); print(f"  rev {r['ticker']} {rw[-1]:.2f}%")
desc("large-cap initial revenue $ range width, % of midpoint", rw)
m = list(csv.DictReader(open(d+'/marketbeat_fy_eps_dec2026.csv')))
print("marketbeat FY EPS rows:", len(m), "points:", sum(1 for r in m if r['eps_low']==r['eps_high']))
for grp in ['early','late']:
    x=[];c=[]
    for r in m:
        lo,hi=float(r['eps_low']),float(r['eps_high'])
        if r['months_left']==grp and hi>lo:
            x.append(100*(hi-lo)/((hi+lo)/2)); c.append(hi-lo)
    desc(f"marketbeat {grp} width % of midpoint", x); desc(f"marketbeat {grp} width $", c)
allc=[round(float(r['eps_high'])-float(r['eps_low']),2) for r in m if float(r['eps_high'])>float(r['eps_low'])]+[round(x,2) for x in wc]
print("width in $ counts:", sorted(Counter(allc).items()))
# implied sigma if a range covers 30% of outcomes under a normal centred at midpoint
def cover(k): return erf(k/sqrt(2))
lo,hi=0,3
for _ in range(60):
    mid=(lo+hi)/2
    if cover(mid)<0.30: lo=mid
    else: hi=mid
print("half-width in sigmas for 30% coverage:", round(lo,3), " sigma = width x", round(1/(2*lo),3))
