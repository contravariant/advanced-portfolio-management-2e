"""Reproduce and verify the hypothetical examples in the long-only companion.

Run with Python 3, NumPy, and SciPy. No files or external data are modified.
All rates are decimals; weights are fractions of beginning-of-period capital.
"""

import itertools
import json

import numpy as np
from numpy.testing import assert_allclose
from scipy.optimize import minimize


B = np.array([.30, .20, .20, .15, .10, .05])
W = np.array([.35, .10, .30, .15, .10, 0.])
R = np.array([.10, .04, .08, -.02, -.06, .20])
BETA = np.array([1.2, .9, 1.1, .8, 1., 1.4])
SIGMA = np.array([.20, .15, .25, .20, .18, .30])
ALPHA = np.array([.06, .02, .05, .03, 0., -.04])
GROUPS = [[0, 1], [2, 3], [4, 5]]
G = np.array([[int(i in group) for i in range(6)] for group in GROUPS])
D = np.diag(SIGMA ** 2)
COV = .15 ** 2 * np.outer(BETA, BETA) + D


def close(x, y, atol=1e-10):
    assert_allclose(x, y, atol=atol, rtol=1e-9)


def bf_attribution(w, b, r, groups):
    """Brinson-Fachler; explicit absent-sector conventions used in the text."""
    rb = b @ r
    rows = []
    for ids in groups:
        wb, wp = b[ids].sum(), w[ids].sum()
        sector_b = b[ids] @ r[ids] / wb if wb > 0 else rb
        sector_p = w[ids] @ r[ids] / wp if wp > 0 else sector_b
        rows.append([(wp-wb)*(sector_b-rb),
                     wb*(sector_p-sector_b),
                     (wp-wb)*(sector_p-sector_b)])
    rows = np.array(rows)
    close(rows.sum(), (w-b) @ r)
    return rows


def stats(a):
    q = np.abs(a) * SIGMA
    te = float(np.sqrt(a @ COV @ a))
    return dict(weights=(B+a).tolist(), active_weights=a.tolist(),
                active_share=float(np.abs(a).sum()/2),
                expected_active=float(a @ ALPHA), te=te,
                residual_te=float(np.sqrt(a @ D @ a)),
                total_vol=float(np.sqrt((B+a) @ COV @ (B+a))),
                active_beta=float(a @ BETA),
                ir=None if te < 1e-12 else float(a @ ALPHA / te),
                effective_active_risk=None if q @ q < 1e-24 else float(q.sum()**2/(q@q)),
                largest_residual_variance_share=None if q @ q < 1e-24 else float((q*q).max()/(q@q)))


def feasible(a):
    close(a.sum(), 0, atol=1e-8)
    assert np.min(B+a) >= -1e-8
    assert np.max(B+a) <= .40+1e-8
    assert abs(BETA @ a) <= .05+1e-8
    assert np.max(np.abs(G @ a)) <= .15+1e-8
    assert a @ COV @ a <= .04**2+1e-8


def equalized(a, scale):
    positive, negative = a > 1e-10, a < -1e-10
    budget = np.abs(a).sum()/2
    target = np.zeros_like(a)
    if budget == 0:
        return target, target
    for mask, sign in [(positive, 1), (negative, -1)]:
        target[mask] = sign*budget/scale[mask]/np.sum(1/scale[mask])
    bounds = [(0, .4-bi) if pos else (-bi, 0) if neg else (0, 0)
              for bi, pos, neg in zip(B, positive, negative)]
    constraints = [
        {'type': 'eq', 'fun': lambda z: z[positive].sum()-budget},
        {'type': 'eq', 'fun': lambda z: z[negative].sum()+budget},
    ]
    result = minimize(lambda z: np.sum((scale*(z-target))**2), a,
                      jac=lambda z: 2*scale**2*(z-target), method='SLSQP',
                      bounds=bounds, constraints=constraints,
                      options={'ftol': 1e-14, 'maxiter': 2000})
    assert result.success, result.message
    z = result.x
    feasible(z)
    close(z[positive].sum(), budget)
    close(z[negative].sum(), -budget)
    assert np.all(z[positive] >= -1e-10) and np.all(z[negative] <= 1e-10)
    return target, z


def optimize(mu, gamma=10.):
    constraints = [
        {'type': 'eq', 'fun': lambda a: a.sum(), 'jac': lambda a: np.ones(6)},
        {'type': 'ineq', 'fun': lambda a: .05-BETA@a, 'jac': lambda a: -BETA},
        {'type': 'ineq', 'fun': lambda a: .05+BETA@a, 'jac': lambda a: BETA},
        {'type': 'ineq', 'fun': lambda a: .15-G@a, 'jac': lambda a: -G},
        {'type': 'ineq', 'fun': lambda a: .15+G@a, 'jac': lambda a: G},
        {'type': 'ineq', 'fun': lambda a: .04**2-a@COV@a,
         'jac': lambda a: -2*COV@a},
    ]
    result = minimize(lambda a: -a@mu+gamma/2*a@COV@a, np.zeros(6),
                      jac=lambda a: -mu+gamma*COV@a, method='SLSQP',
                      bounds=[(-bi, .4-bi) for bi in B], constraints=constraints,
                      options={'ftol': 1e-14, 'maxiter': 2000})
    assert result.success, result.message
    feasible(result.x)
    return result.x


def independent_box_solution(mu, gamma=10.):
    """Enumerate all box faces and solve their linear KKT equations.

    Independent check of the optimizer. In the examples, the resulting box
    solution also satisfies the additional risk and exposure constraints.
    """
    best, best_value = None, float('inf')
    lo, hi, h = -B, .4-B, gamma*COV
    for state in itertools.product([-1, 0, 1], repeat=6):
        state = np.array(state)
        free, fixed = np.flatnonzero(state == 0), np.flatnonzero(state != 0)
        a = np.where(state == -1, lo, np.where(state == 1, hi, 0.))
        if len(free):
            matrix = np.block([[h[np.ix_(free, free)], np.ones((len(free), 1))],
                               [np.ones((1, len(free))), np.zeros((1, 1))]])
            rhs = np.r_[mu[free]-h[np.ix_(free, fixed)]@a[fixed], -a[fixed].sum()]
            solution = np.linalg.solve(matrix, rhs)
            a[free] = solution[:-1]
        elif abs(a.sum()) > 1e-10:
            continue
        if np.min(a-lo) < -1e-9 or np.min(hi-a) < -1e-9:
            continue
        objective = -a@mu+.5*a@h@a
        if objective < best_value:
            best, best_value = a.copy(), objective
    assert best is not None
    feasible(best)
    return best


def main():
    a = W-B
    close(B.sum(), 1); close(W.sum(), 1)
    feasible(a)
    rp, rb = W@R, B@R
    close(rp, .054); close(rb, .055)
    close(np.sum(a*(R-rb)), rp-rb)
    sectors = bf_attribution(W, B, R, GROUPS)
    close(sectors.sum(axis=0), [-.001419047619047619, -.004333333333333333, .004752380952380952])
    rf, f = .01, .04
    residual = R-rf-BETA*f
    close(rf+(W@BETA)*f+W@residual, rp)
    close((a@BETA)*f+a@residual, rp-rb)
    close((a@BETA)*f, .0004); close(a@residual, -.0014)
    close(rp-.0012-rb, -.0022)
    close(W@COV@W, B@COV@B+a@COV@a+2*B@COV@a)
    close(np.sum(W*(COV@W)), W@COV@W)
    close(np.sum(a*(COV@a)), a@COV@a)
    ed_target, ed = equalized(a, np.ones(6))
    er_target, er = equalized(a, SIGMA)
    assert np.min(B+ed_target) < 0  # Mechanical equalization creates a short.
    close(B+ed, [.375, .10, .275, .15, .10, 0], atol=1e-8)
    close(B+er, [.383333333333, .10, .266666666667, .15, .10, 0], atol=1e-8)
    active = {'actual': a, 'equal_active_dollar': ed, 'equal_active_risk': er}
    target_te = min(np.sqrt(z@COV@z) for z in active.values())
    risk_matched = {}
    for name, z in active.items():
        scaled = z*target_te/np.sqrt(z@COV@z)
        feasible(scaled); close(scaled@COV@scaled, target_te**2)
        risk_matched[name] = stats(scaled)
    centered = ALPHA-ALPHA.mean()
    distorted = centered**3*np.linalg.norm(centered)/np.linalg.norm(centered**3)
    close(np.linalg.norm(distorted), np.linalg.norm(centered))
    assert np.array_equal(np.argsort(distorted), np.argsort(ALPHA))
    optimal, exaggerated = optimize(ALPHA), optimize(distorted)
    close(optimal, independent_box_solution(ALPHA), atol=1e-6)
    close(exaggerated, independent_box_solution(distorted), atol=1e-6)
    close(optimize(np.zeros(6)), np.zeros(6), atol=1e-9)
    zero = np.zeros(6)
    close((B-B) @ R, 0)
    close(stats(zero)['te'], 0)
    assert stats(zero)['ir'] is None
    close(equalized(zero, np.ones(6)), (zero, zero))
    close(equalized(zero, SIGMA), (zero, zero))
    assert stats(optimal)['ir'] > stats(exaggerated)['ir']
    assert stats(exaggerated)['largest_residual_variance_share'] > stats(optimal)['largest_residual_variance_share']
    # Absent portfolio sector, off-benchmark stock and zero benchmark sector.
    bf_attribution(np.array([1., 0., 0.]), np.array([.5, .5, 0.]),
                   np.array([.1, -.1, .2]), [[0], [1], [2]])
    bf_attribution(np.array([.4, .4, .2]), np.array([.5, .5, 0.]),
                   np.array([.1, -.1, .2]), [[0], [1], [2]])
    # Active residual selection-breadth-sizing identity, conditional and realized.
    for z in active.values():
        mask = np.abs(z) > 1e-10
        q = np.abs(z[mask])*SIGMA[mask]
        for values in [ALPHA, residual]:
            s = np.sign(z[mask])*values[mask]/SIGMA[mask]
            covariance = np.mean((q-q.mean())*(s-s.mean()))
            direct = z@values/np.sqrt(z@D@z)
            close(direct, s.mean()*q.sum()/np.linalg.norm(q)+len(q)*covariance/np.linalg.norm(q))
    # Exact wealth-difference linking and an example where arithmetic sums fail.
    p = np.array([.054, -.10]); bench = np.array([.055, -.08])
    link = np.array([np.prod(1+p[:t])*np.prod(1+bench[t+1:]) for t in range(len(p))])
    close(np.sum(link*(p-bench)), np.prod(1+p)-np.prod(1+bench))
    close(np.sum(link*(p-bench)), -.022)
    # Long-only clipping/renormalization counterexample on a quadratic objective.
    unconstrained = np.array([.8, .4, -.2])
    clipped = np.maximum(unconstrained, 0); clipped /= clipped.sum()
    projected = np.array([.7, .3, 0.])
    assert np.sum((projected-unconstrained)**2) < np.sum((clipped-unconstrained)**2)
    # Same tracking error, different total risk; cash and relative-loss scenarios.
    same_te = [np.sqrt(.20**2+.05**2+2*rho*.20*.05) for rho in [.6, -.6]]
    close(.8*(-.30)+.2*.01, -.238)
    close(.8*.20+.2*.01, .162)
    assert -.24-(-.25) > 0
    # Reproducible randomized checks of attribution and multiperiod identities.
    rng = np.random.default_rng(1729)
    for _ in range(100):
        bp, wp = rng.dirichlet(np.ones(6)), rng.dirichlet(np.ones(6))
        rr = rng.normal(0, .15, 6)
        bf_attribution(wp, bp, rr, GROUPS)
        pp, bb = rng.uniform(-.4, .4, (2, 8))
        ll = np.array([np.prod(1+pp[:t])*np.prod(1+bb[t+1:]) for t in range(8)])
        close(ll@(pp-bb), np.prod(1+pp)-np.prod(1+bb))
    print(json.dumps({
        'status': 'all checks passed',
        'observed_security_active_bp': (a*(R-rb)*1e4).tolist(),
        'sector_attribution_bp': (sectors*1e4).tolist(),
        'benchmark_vol': float(np.sqrt(B@COV@B)),
        'portfolios': {name: stats(z) for name, z in active.items()},
        'risk_matched': risk_matched,
        'calibrated': stats(optimal), 'distorted_same_rank': stats(exaggerated),
        'same_te_total_vols': same_te,
        'multiperiod_active_wealth_difference': float(link@(p-bench))
    }, indent=2))


if __name__ == '__main__':
    main()
