#!/usr/bin/env python3
"""Deterministic checks of the integrated alpha chapter's illustrative algebra.

Requires NumPy. Run from any directory; writes calculation_results.json next to
this script. No random samples, market data, or original source files are changed.
Covariance regressions, exact finite-state backward induction, and numerical
quadrature are independent checks of the formulas, not empirical validation.
"""
from __future__ import annotations

import hashlib
import json
import math
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
CHECKS: list[dict] = []


def check(name, computed, formula, tolerance=1e-10):
    computed, formula = float(computed), float(formula)
    error = abs(computed - formula)
    passed = math.isfinite(error) and error <= tolerance
    CHECKS.append(dict(name=name, computed=computed, formula=formula,
                       absolute_error=error, tolerance=tolerance, passed=passed))
    if not passed:
        raise AssertionError(f"{name}: {computed} != {formula}; error {error}")


def project(target, observations, covariance):
    """Population least-squares projection, allowing zero-variance observables."""
    observations = np.atleast_2d(observations)
    cross = target @ covariance @ observations.T
    observed_cov = observations @ covariance @ observations.T
    coefficients = cross @ np.linalg.pinv(observed_cov, hermitian=True)
    prediction = coefficients @ observations
    return prediction, float(prediction @ covariance @ prediction)


def composition_case(q, b, p, recognition, decay, name):
    # Primitive order: found truth Q, analyst error, pressure, unfound truth,
    # the price contribution of noisy news, future pressure innovation.
    market_variance = 100.0
    covariance = np.diag([q, b, p, market_variance-q,
                          recognition*(1-recognition)*market_variance,
                          decay*(2-decay)*p])
    target = np.array([recognition, 0, -decay, recognition, 1, 1])
    gap = np.array([1., 1., -1., 0., 0., 0.])
    pressure = np.array([0., 0., 1., 0., 0., 0.])
    pred0, variance0 = project(target, gap, covariance)
    pred1, variance1 = project(target, [gap, pressure], covariance)
    formula0 = (recognition*q+decay*p)**2/(q+b+p)
    formula1 = recognition**2*q*q/(q+b)+decay**2*p
    gain = p*(q+b)/(q+b+p)*(decay-recognition*q/(q+b))**2
    check(name+": gap-only variance", variance0, formula0)
    check(name+": separated variance", variance1, formula1)
    check(name+": composition value", variance1-variance0, gain)
    increment = pred1-pred0
    check(name+": nested-projection gain", increment @ covariance @ increment, gain)
    return dict(q=q, b=b, p=p, recognition=recognition, decay=decay,
                gap_only_explained_variance=variance0,
                separated_explained_variance=variance1,
                incremental_explained_variance=variance1-variance0,
                theoretical_increment=gain,
                total_return_variance=float(target @ covariance @ target))


baseline = composition_case(9, 36, 2.25, .5, .75, "baseline")
boundary_cases = [
    composition_case(9, 36, 2.25, .5, .1, "equal realization coefficients"),
    composition_case(9, 36, 0, .5, .75, "no pressure variance"),
    composition_case(0, 36, 2.25, .5, .75, "no found truth"),
    composition_case(9, 0, 2.25, .5, .5, "no analyst error and equal coefficients"),
    composition_case(9, 36, 2.25, 0, .75, "no recognition"),
    composition_case(9, 36, 2.25, 1, 1, "complete recognition and decay"),
    composition_case(9, 36, 2.25, 0, 0, "zero horizon payoff"),
]

q, b, p, r, d = 9., 36., 2.25, .5, .75
gap = 10.
gap_parts = gap*np.array([q, b, p])/(q+b+p)
gap_alpha = r*gap_parts[0]+d*gap_parts[2]
known_pressure_alpha = r*q/(q+b)*(gap-3)+d*3
return_variance = r*100+2*d*p
component_variances = np.array([r*r*100, r*(1-r)*100, d*d*p, d*(2-d)*p])
check("component variances sum", component_variances.sum(), return_variance)
check("raw gap alpha", gap_alpha, 1.3095238095238095)
check("pressure -3 observed alpha", known_pressure_alpha, 2.95)
check("no pressure observed alpha", r*q/(q+b)*gap, 1.)
illustration = dict(gap=gap, expected_gap_parts=gap_parts.tolist(),
                    gap_alpha=gap_alpha, known_negative_three_pressure_alpha=known_pressure_alpha,
                    total_return_variance=return_variance,
                    component_variances=component_variances.tolist(),
                    component_variance_shares=(component_variances/return_variance).tolist(),
                    gap_only_ic_squared=baseline["gap_only_explained_variance"]/return_variance,
                    separated_ic_squared=baseline["separated_explained_variance"]/return_variance,
                    information_variance_gain=baseline["incremental_explained_variance"])

# Independent covariance regressions for partial pressure observation.
partial_results = []
for known_fraction in (0., .25, .5, 1.):
    pe = (1-known_fraction)*p
    # Latent order Q, error, pressure estimate, estimate error, other truth,
    # news-noise contribution, new pressure.
    covariance = np.diag([q, b, p-pe, pe, 100-q, r*(1-r)*100, d*(2-d)*p])
    target = np.array([r, 0, -d, -d, r, 1, 1])
    G = np.array([1., 1., -1., -1., 0., 0., 0.])
    Phat = np.array([0., 0., 1., 0., 0., 0., 0.])
    pred, explained = project(target, [G, Phat], covariance)
    c = (r*q+d*pe)/(q+b+pe)
    formula_prediction = c*(G+Phat)-d*Phat
    error_loading = pred-formula_prediction
    check(f"partial pressure {known_fraction}: prediction", error_loading @ covariance @ error_loading, 0.)
    expected_variance = d*d*(p-pe)+c*c*(q+b+pe)
    check(f"partial pressure {known_fraction}: variance", explained, expected_variance)
    partial_results.append(dict(known_fraction=known_fraction, coefficient=c,
                                explained_variance=explained, ic_squared=explained/return_variance))


def binary_catalyst(q, p, accuracy):
    # Rows: low/high state; columns: negative/positive signal.
    likelihood = np.array([[accuracy, 1-accuracy], [1-accuracy, accuracy]])
    market_joint = np.array([1-q, q])[:, None]*likelihood
    signal_probability = market_joint.sum(axis=0)
    posteriors = market_joint[1]/signal_probability
    analyst_signal_probability = np.array([1-p, p]) @ likelihood
    prices = 80+40*posteriors
    expected_exit = float(analyst_signal_probability @ prices)
    posterior_variance = float(signal_probability @ ((posteriors-q)**2))
    chi = posterior_variance/(q*(1-q))
    gain = expected_exit-(80+40*q)
    check(f"binary q={q}, p={p}, accuracy={accuracy}", gain, chi*40*(p-q))
    return dict(market_probability=q, analyst_probability=p, signal_accuracy=accuracy,
                posterior_probabilities=posteriors.tolist(), exit_prices=prices.tolist(),
                analyst_signal_probabilities=analyst_signal_probability.tolist(),
                recognition_coefficient=chi, expected_exit=expected_exit, expected_gain=gain)


binary = [binary_catalyst(q_, p_, acc) for q_, p_, acc in
          ((.5, .65, .75), (.5, .65, .5), (.5, .65, 1.),
           (.3, .7, .8), (.7, .2, .9), (.4, .4, .75))]
check("binary worked positive finding probability", binary[0]["analyst_signal_probabilities"][1], .575)
check("binary worked gain", binary[0]["expected_gain"], 1.5)

# Independent quadrature of actual dividends plus resale at exponential exit.
nodes, quadrature_weights = np.polynomial.laguerre.laggauss(96)
survival_results = []
for y, kappa, nu, loss in ((.04, 0, .05, .05), (.04, 0, .5, .05),
                          (.04, .08, .05, .05), (.04, .08, .5, .05),
                          (.04, .08, .05, 0)):
    discount, growth, value0 = .2, .025, 100.
    upside = discount/(1-discount)
    tau = nodes/nu
    price0 = (1-discount)*value0
    # Integrate dividends conditional on exit, then sum discounted exit receipts.
    dividend_pv = value0*(1-np.exp(-y*tau))/price0
    exit_pv = (1-loss)*value0*np.exp(-y*tau)*(1-discount*np.exp(-kappa*tau))/price0
    numerical = float(quadrature_weights @ (dividend_pv+exit_pv-1))
    formula = (y+kappa)/(y+kappa+nu)*upside-loss*nu/(nu+y)*(1+kappa*upside/(y+kappa+nu))
    check(f"survival y={y}, kappa={kappa}, nu={nu}, loss={loss}", numerical, formula)
    survival_results.append(dict(payout_yield=y, rerating=kappa, exit_hazard=nu,
                                 exit_slippage=loss, quadrature=numerical, formula=formula))
check("survival worked 20-year funding life", survival_results[0]["formula"], 1/12)
check("survival worked two-year funding life", survival_results[1]["formula"], -1/36)


def finite_tree(phi):
    """Exact Bayesian two-state payoff and Markov pressure, five trading dates."""
    T, prior, accuracy, lo, hi, lam, pi, uscale = 5, .4, .7, 80., 120., .37, .21, 1.3
    stay = (1+phi)/2

    def belief(t, good):
        high_likelihood = prior*accuracy**good*(1-accuracy)**(t-good)
        low_likelihood = (1-prior)*(1-accuracy)**good*accuracy**(t-good)
        return high_likelihood/(high_likelihood+low_likelihood)

    def c(n):
        return lam*sum(phi**j for j in range(n))

    def mean(t, good):
        return lo+(hi-lo)*belief(t, good)

    prices = {}
    for t in reversed(range(T)):
        for good in range(t+1):
            qp = belief(t, good)
            pr_good = qp*accuracy+(1-qp)*(1-accuracy)
            for u in (-1, 1):
                if t == T-1:
                    future = mean(t, good)
                else:
                    future = 0.
                    for plus, probability_signal in ((0, 1-pr_good), (1, pr_good)):
                        for unext in (-1, 1):
                            probability_flow = stay if unext == u else 1-stay
                            future += probability_signal*probability_flow*prices[(t+1, good+plus, unext)]
                prices[(t, good, u)] = future-pi+lam*uscale*u
    max_price_error = max(abs(price-(mean(t, good)-(T-t)*pi+c(T-t)*uscale*u))
                          for (t, good, u), price in prices.items())
    check(f"finite tree phi={phi}: backward prices", max_price_error, 0.)

    # Enumerate paths from each initial pressure sign; terminal news resolves v.
    largest_path_error, largest_expected_error, total_paths = 0., 0., 0
    for u0 in (-1, 1):
        states = [(1., 0, u0, mean(0, 0), 0.)]  # probability, good count, pressure sign, m, accumulated innovation
        initial_price = prices[(0, 0, u0)]
        for h in range(1, T+1):
            next_states = []
            expected_gain = 0.
            for prob, good, u, old_mean, accumulated in states:
                qp = belief(h-1, good)
                if h == T:
                    signals = [(0, 1-qp, lo), (1, qp, hi)]
                else:
                    pr_good = qp*accuracy+(1-qp)*(1-accuracy)
                    signals = [(plus, pr, mean(h, good+plus)) for plus, pr in ((0, 1-pr_good), (1, pr_good))]
                for plus, probability_signal, new_mean in signals:
                    for unext in (-1, 1):
                        probability_flow = stay if unext == u else 1-stay
                        probability = prob*probability_signal*probability_flow
                        if probability == 0:
                            continue
                        innovation = uscale*(unext-phi*u)
                        accumulated_new = phi*accumulated+innovation
                        actual_exit = new_mean if h == T else prices[(h, good+plus, unext)]
                        actual_gain = actual_exit-initial_price-h*pi
                        formula_gain = new_mean-mean(0, 0)-c(h)*uscale*u0+c(T-h)*accumulated_new
                        largest_path_error = max(largest_path_error, abs(actual_gain-formula_gain))
                        expected_gain += probability*actual_gain
                        next_states.append((probability, good+plus, unext, new_mean, accumulated_new))
            total_paths += len(next_states)
            largest_expected_error = max(largest_expected_error, abs(expected_gain+c(h)*uscale*u0))
            states = next_states
    check(f"finite tree phi={phi}: horizon path identity", largest_path_error, 0.)
    check(f"finite tree phi={phi}: expected carry", largest_expected_error, 0.)
    return dict(persistence=phi, backward_nodes=len(prices), enumerated_path_prefixes=total_paths,
                maximum_price_error=max_price_error, maximum_horizon_identity_error=largest_path_error,
                maximum_expected_carry_error=largest_expected_error,
                coefficients=[c(n) for n in range(T+1)])


finite_trees = [finite_tree(phi) for phi in (0., .6, .95, 1.)]

# Conditional covariance geometry, including negative transfer and zero overlay.
matrix = np.array([[1., .2, -.1, .3], [.1, .9, .25, -.2],
                   [.3, -.2, 1.1, .1], [-.1, .15, .2, .8]])
Sigma = matrix @ matrix.T+.2*np.eye(4)
mu = np.array([.04, -.02, .03, .01])
optimal = np.linalg.solve(Sigma, mu)
paper = np.linalg.solve(Sigma, np.array([.03, -.01, .015, .025]))


def ir(w):
    return float(w @ mu/math.sqrt(w @ Sigma @ w))


def correlation(w, z):
    return float(w @ Sigma @ z/math.sqrt((w @ Sigma @ w)*(z @ Sigma @ z)))


portfolio_results = []
held_base = np.array([.025, -.04, .06, .01])
for name, held in (("general", held_base), ("negative transfer", -held_base),
                   ("paper book", paper), ("negative paper book", -paper),
                   ("optimal", optimal)):
    transfer_optimal = correlation(held, optimal)
    optimal_ir = math.sqrt(mu @ optimal)
    check(f"portfolio {name}: optimal geometry", ir(held), transfer_optimal*optimal_ir)
    theta = float(held @ Sigma @ paper/(paper @ Sigma @ paper))
    overlay = held-theta*paper
    transfer_paper = correlation(held, paper)
    overlay_var = float(overlay @ Sigma @ overlay)
    overlay_ir = ir(overlay) if overlay_var > 1e-25 else 0.
    reconstructed = transfer_paper*ir(paper)+math.sqrt(max(0., 1-transfer_paper**2))*overlay_ir
    check(f"portfolio {name}: overlay orthogonality", overlay @ Sigma @ paper, 0.)
    check(f"portfolio {name}: overlay identity", ir(held), reconstructed)
    portfolio_results.append(dict(case=name, held_ir=ir(held), optimal_ir=optimal_ir,
                                  optimal_transfer=transfer_optimal, paper_transfer=transfer_paper,
                                  overlay_ir=overlay_ir, reconstructed_ir=reconstructed))

# Precision-budget identity is exact; its small-IC approximation is not identical.
budget_results = []
for count in (1, 5, 50):
    budget, market_precision = .05, 1.
    precision = budget/count
    ic2 = precision/(market_precision+precision)
    exact = count*ic2/(1-ic2)
    check(f"precision budget {count} names", exact, budget/market_precision)
    budget_results.append(dict(names=count, ic_squared=ic2, exact_squared_ceiling=exact,
                               small_ic_approximation=count*ic2))

source_files = [ROOT/"sections"/"chapter.tex", ROOT/"sections"/"appendix.tex"]
results = dict(
    purpose="Deterministic arithmetic and model-algebra checks; no empirical validation or market simulation.",
    source_sha256={str(path.relative_to(ROOT)): hashlib.sha256(path.read_bytes()).hexdigest()
                   for path in source_files if path.exists()},
    checks_passed=len(CHECKS), checks_failed=sum(not c["passed"] for c in CHECKS),
    maximum_absolute_error=max(c["absolute_error"] for c in CHECKS),
    illustration=illustration, composition_baseline=baseline,
    composition_boundaries=boundary_cases, partial_pressure=partial_results,
    binary_catalysts=binary, survival=survival_results, finite_trees=finite_trees,
    portfolios=portfolio_results, research_budget=budget_results, checks=CHECKS,
)
output = HERE/"calculation_results.json"
output.write_text(json.dumps(results, indent=2)+"\n")
print(f"Passed {len(CHECKS)} deterministic checks; maximum absolute error "
      f"{results['maximum_absolute_error']:.3g}. Results: {output}")
