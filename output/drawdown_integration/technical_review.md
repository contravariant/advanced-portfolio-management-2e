# Independent technical audit of optimal_drawdown_policy.tex

Read the full 2,860-line source, including inactive `iffalse` sections and proof appendix. Manuscript files were not edited. The notes below distinguish algebra verified from the supplied model, demonstrated errors, and assumptions/proof gaps.

## Verified core results

Let alpha=1-L, M be the running maximum of discounted self-financing wealth x, C=x-alpha M, theta=mu/sigma>0, and wK=mu/sigma^2. The frictionless Brownian model has continuous paths, known constant coefficients, unconstrained leverage, continuous costless rebalancing, and an infinite-horizon expected-log-growth objective.

- Optimal dollar risky exposure: psi*=wK C. Dollar volatility: nu*=theta C. Risky fraction w*=wK(L-d)/(1-d), where d=1-x/M.
- Long-run log growth: g*=L theta^2/2. This is a reduction to L times Kelly growth, even though the fine-time arithmetic Sharpe falls at most 13.3975%.
- Drawdown transform: x=alpha Vbar^L+L Vbar^(L-1)V, M=Vbar^L, with auxiliary Kelly dV/V=theta^2 dt+theta dW.
- Q=V/Vbar has stationary density 1 on (0,1), so R=x/M=alpha+LQ and current drawdown D=L(1-Q) are uniform on their respective intervals.
- A=1-alpha/R has moments A1=1-(alpha/L)log(1/alpha), A2=2-L-(2alpha/L)log(1/alpha), and 2A1-A2=L. Therefore sigma_RMS=theta sqrt(A2), SR_ret=theta A1/sqrt(A2), and SR_log=theta L/(2 sqrt(A2)). The tabulated stationary skewness moments agree with these formulas.
- Recovery from D in (0,L): E_D tau=(2/theta^2)log[L/(L-D)]. It is a first-passage result for log cushion with positive drift theta^2/2. Recovery is to the *existing* high-water mark, which stays fixed until recovery.
- The Hamiltonian with H0(r)=L log(r-alpha)-log r has A(r)=1+r H0'=Lr/(r-alpha), and curvature C(r)=sigma^2 Lr^2/(r-alpha)^2. Its maximizer is y(r)=wK(1-alpha/r), and its optimal value is L theta^2/2. This checks the formal frictionless HJB algebra.

## Material qualifications for the book

### 1. Sharpe and volatility horizons must be explicit

The displayed sigma_RMS is sqrt(lim T^-1 integral s_t^2 dt), i.e. long-run realized *increment* volatility. It is not sqrt(lim Var(log x_T)/T), despite the source's occasional phrase "long-run variance rate" (around line2157) and the use of terminal-log variance in its Kelly benchmark (around lines130-150).

Indeed log x_T = L log V_T + f(Q_T), where f(q)=log(alpha+Lq)-L log q. The reflected drawdown -log Q_T has uniformly bounded second moments, hence Var(f(Q_T))=O(1). Cauchy-Schwarz gives Cov(log V_T,f(Q_T))/T -> 0. Therefore

    lim Var(log x_T)/T = L^2 theta^2,

and the terminal-horizon growth/log-vol ratio is theta/2, rather than the increasing tight-stop ratio based on realized increment volatility. Keep the source's occupation-defined ratios, but name the denominator correctly and do not claim a universal terminal-horizon Sharpe improvement. The 13.4% bound is a stationary, fine-time, gross-of-cost arithmetic return result, not a general bound on the cost of protection. At L=0 the policy is flat and Sharpe is undefined; sqrt(3)/2 is the L downarrow0 limit.

### 2. Quadratic costs: formal local result, not proved hard-floor optimum

Source lines2259ff explicitly admit the feedback need not preserve the hard floor. The manuscript does not construct an admissible boundary modification or bound its contribution, yet lines1179ff call its growth coefficient "exact at order sqrt(kappa)." Algebraically the local LQ calculations are consistent:

    lambda(r) = sigma/sqrt(kappa) * sqrt(r/(r-alpha)),
    Bg = theta^4/(3 sigma) * alpha L^(3/2),
    g_kappa approx g* - Bg sqrt(kappa),
    average (w-y)^2 approx theta^4/(7 sigma^3) * alpha L^(5/2) sqrt(kappa).

The integral reductions and factors 1/3 and 1/7 are correct. But the envelope argument alone does not establish exact admissibility or boundary-layer negligibility. Present as the source's formal interior small-cost asymptotic, contingent on a suitable boundary treatment, not as a globally verified policy with a pathwise guarantee. Its Sharpe correction is explicitly heuristic even within this convention: the occupation-measure shift is omitted. The notes should preserve that warning beside the formula/plot.

The convention dw=u dt penalizes adjustments of the risky *fraction*. It is not ordinary self-financing turnover. Without trading, a risky fraction evolves with diffusion sigma w(1-w)dW and drift w(1-w)(mu-sigma^2w)dt. Keeping w constant normally requires trading. This explains why this source's cost correction vanishes as L->1: the target becomes constant under its convention. It is a valid stylized control model if explicitly described as such, but cannot automatically be sold as a literal market-impact/turnover formula. Kappa has time units under the stated annualized convention.

### 3. Percentage wealth drawdown, dollar budget, and GMV differ

The recovery example immediately before its recovery table (about line944) switches L between dollar maximum loss and a dimensionless fraction of GMV. Correct decomposition is L_dollars = kappa sigma0_dollars/(1-p), followed by L_GMV = L_dollars/GMV0. With p=kappa=.7 and sigma0/GMV0=.04, L_GMV=.0933333. The theory's L is instead a fraction of the high-water mark of discounted self-financing wealth. Applying a GMV-relative mandate requires an explicit mapping to account capital; GMV itself is not the wealth process x.

For positive initial cushion and the frictionless diffusion policy, the floor is not attained at finite times. Zero risk at the floor is a limiting boundary behavior, not a finite-time stop-and-liquidate event. Discrete intervention schedules, jumps, execution delays, changing alpha, and unknown parameters fall outside the guarantee.

### 4. Option approximation needs two corrections/qualifications

At source lines1037ff, the text chooses a wealth drawdown d* in (0,L), then writes S*=S0(1-d*). Wealth and underlying drawdowns are not equal. With z=S/S0, the preceding source equation gives D=L[1-z^beta exp(-.5 beta(beta-1)sigma^2 t)]. Thus, neglecting elapsed-time decay, a *wealth* drawdown D* corresponds to z*=(1-D*/L)^(1/beta), not 1-D*. The existing expression is valid only if d* is explicitly redefined as an underlying-price drawdown.

"Gamma is largest when d1=0" is true when choosing strike K at fixed target spot S*. It is not true for gamma as a function of spot with a fixed strike. For that latter criterion, d log Gamma/d log S=-1-d1/(sigma sqrt(T)), so the spot peak occurs at d1=-sigma sqrt(T), giving K=S* exp(1.5 sigma^2 T). The current K=S* exp(.5 sigma^2 T) can remain if the stated criterion is maximizing gamma across strikes at the target spot.

The put overlay interpretation requires beta=mu/sigma^2>1, as the source itself correctly explains. "Best" rolling ladder / "closest" approximation is not established by an optimization criterion or error analysis. Continuous Brownian new-high times also do not form a discrete renewal sequence, so an "expected time between high-water-mark resets" requires a discrete monitoring grid or reset threshold.

### 5. Stationary floor-pressure description overstates its meaning

Source lines800ff and the stationary-moments caption describe B=alpha/R as "usually small, occasionally large." B lies in [alpha,1]. For L=.2, its mean is .892574 and it never falls below .8; for a tight stop it is always large. Positive skewness is correct, but does not justify calling its absolute level usually small. State its range and reflected skewness instead.

## Numerical and reproducibility checks

- Recomputed every active plot datum: 101 ordinary-Sharpe rows, 101 log-Sharpe rows, and 21x5 cost-Sharpe values all agree with their stated formulas within 0.5e-6 rounding.
- At mu=.08, sigma=.20, L=.20: sigma_RMS=.04874683905, i.e. 4.874683905%, which rounds to 4.87%, not the source's 4.88%. Growth1.60%, max instantaneous vol8%, and max risky fraction40% are correct.
- Recovery L=.08 values are correct apart from minor rounding: D=.04, theta=.5 gives5.545177 years (5.5 at one decimal); D=.05, theta=.5 gives7.846634 years (7.8). Source prints5.6 and7.9.
- The simulation table is internally compatible with g/vol and SR_ret=g/vol+.5 vol, allowing for displayed rounding. Its finite-horizon growth and volatility exceed stationary values, which is plausible because paths start at the high-water mark. Approximate 100-year expected-growth transient is (L-A1)/100; e.g. at L=.2 it adds .092574 percentage points to 1.6%. This is not an empirical contradiction. However no simulation script, seed, output file, burn-in details, or estimator implementation is present, so it cannot be independently reproduced from the supplied files.
- `Code/stationary_distribution.py` is cited in the stationary caption, but neither that file nor the Code directory exists locally. The formulas and its numerical moments are independently checkable without that script.
- Inactive iffalses contain old binomial derivations and data including an apparent 2% growth offset in `lvtable`. Do not reactivate those stale blocks during integration. The dormant frictionless binomial recursion also adds an extra log on its down branch; it is not part of the compiled source.

## Local pm_stats.csv evidence

The technical TeX does not cite the CSV. It contains139 unique ACUs; observed days99–722 (median329), total52,231 ACU-days. No dates, source return series, generator, policy settings, transaction-cost conventions, or rule provenance accompany it. "Dynamic (Reset)" must not silently be identified with the exact Grossman–Zhou rule.

Across ACUs, equal-weight descriptive means:

| Metric | Actual | Dynamic (Reset) | Mean change | Median change | Improved count |
|---|---:|---:|---:|---:|---:|
| PnL ($m) |29.91925|37.78950|+7.87025|+2.92602|93/139|
| Sharpe |.485550|.512645|+.027095|+.005590|72/139|
| Calmar |.721953|.759996|+.038043|+.006324|79/139|
| Max DD ($m) |42.63885|43.45257|+.81372|+1.66503|42/139 (lower is better)|
| Average deployed vol ($m) |30.34377|33.06174|+2.71797|+2.67968|104/139 increase|

All supplied delta columns equal Dynamic minus Actual to CSV rounding. Dollar drawdown worsens for97/139 and deployed vol rises for104/139, so higher PnL alone is not an efficiency result. These are descriptive paired summaries, not causally identified or equal-risk results. Unequal sample lengths and unknown overlap preclude pooling into a fund return Sharpe or claiming confidence without daily data.

## Primary-source cross-check

The paper's Cherny author initial is correct: Vladimir Cherny and Jan Obloj, https://arxiv.org/abs/1110.6289 . Their stated reduction modifies the unconstrained utility, so monotonicity of log alone is not a complete general proof of the transform optimality step. The supplied model's limiting log case and direct HJB algebra support the stated rule. Cvitanic–Karatzas's cited 1994 preprint exists at https://www.math.columbia.edu/~ik/Drawdown.pdf ; the author's publication list also lists a1995 publication. The source is defensibly citing the preprint, not inventing its date.


## Independent audit of the integrated appendix (first completed adaptation)

Read the entire active added section in `appendix_thematicfactors_wiley.tex` (starts line681), compared against the complete original technical source and a normalization diff removing macro/label namespace and heading-level changes. No manuscript edits made. Line references below refer to the adaptation snapshot reviewed and may shift as the owner applies fixes.

**Preservation:** all five active figures, four active tables, three embedded numeric plot-data blocks, six yellow equation boxes, and eight red boxes are present. Embedded numeric plot data is identical to source. The two added align environments explicitly separate dollar loss from GMV/wealth and map underlying-price drawdown to portfolio drawdown. Dormant iffalses remain dormant. All key results and derivations are retained. Original technical source current SHA256: `da94926be32eb9bcdccf6714e875b3d98d82d2ce2f466d452db6ddfee459b144`.

**Correctly addressed in adaptation:** opening line682 distinguishes fine-time realized volatility from terminal-log volatility; line1242 distinguishes L->0 from undefined Sharpe at L=0. Lines1611–1617 separate dollar loss, initial GMV, and wealth-HWM denominators. Lines1715–1733 separate underlying-price from wealth drawdown and correctly describe maximizing put gamma across strikes at a fixed spot. Line1861 now describes the cost coefficient as a formal interior expansion, requiring an admissible boundary construction for a global optimality claim. The absent script reference is removed, and simulation numbers are described as reported rather than freshly reproduced.

**Outstanding items sent directly to appendix owner for correction:**

1. Lines1480–1487 and stationary-table caption1537 still describe B as usually small and intermittently large. This is false for tight L: B in [1-L,1], e.g. B in [.8,1] and mean.8926 when L=.2. Its positive skew is correct. The claim A spends most time near maximum is also too strong as L->0, where A/L tends to uniform. Replace these absolute-level claims with support/density/skewness statements.
2. Cost feasibility line2941 claims divergent speed keeps violations small and says a hard constraint holds up to small-cost corrections. Neither probability nor magnitude of breach is bounded in the derivation; the hard floor cannot be retained by that wording. Keep only the explicit unresolved admissibility/boundary qualification. Takeaways2619–2624 and derivation paragraphs3007ff/3048 should consistently call the results formal interior asymptotics; no asserted global hard-floor optimum follows from the displayed local LQ problem.
3. Lines1797 and2896 call u the trading rate, though dw=u dt is a stylized adjustment rate of the risky fraction. Add explicit convention warning: buy-and-hold weights diffuse even without trading, so this is not a literal turnover/impact model. In particular the vanishing cost correction at L=1 is a feature of this convention. This is a model-scope qualification, not an algebra error in the local LQ formulas.
4. Line2839 calls occupation variance the long-run variance rate. Use long-run quadratic-variation rate (or average instantaneous variance) to stay consistent with the correct new opening distinction. The source's Kelly benchmark is based on terminal variance, which coincides there but not for the dynamic constrained strategy.
5. Minor deterministic rounding: lines2036/2052 should be4.87%, not4.88%; recovery table1630 should have5.5, not5.6;1631 should have7.8, not7.9, at theta=.5.

**Other scope qualifications for parent judgment:**

- Option section lines742,1642–1643 and1780 still says closest/best without approximation objective/error bound. Describe a local approximation, not an established optimum. Line1778's expected time between continuous HWM resets requires a monitoring grid or a minimum reset increment; as written it does not define a positive interarrival-time statistic.
- Line2726's transform-optimality paragraph invokes monotonicity of log as though it completes the reduction. The theorem cited in the source supplies the nontrivial long-run optimality correspondence (with transformed utility in the general case). The stated policy is correct; identify the paragraph as a derivation relying on that theorem rather than a complete proof from monotonicity alone.
- The reported Monte Carlo table is internally consistent and plausible given HWM initial transients, but reproduction scripts/seed are absent. It remains supplied-source evidence rather than an independently rerun experiment.

No new algebra error was found in the frictionless policy, stationary distribution/moments, recovery result, local put calibration after correction, or the formal quadratic-cost coefficient integrals. The remaining material issues are interpretation and scope, principally cost admissibility and the meaning of floor pressure.


## Final targeted rereview: accepted

Reread the corrected cost, transform-optimality, stationary-distribution, options-calibration, and numerical passages. **No remaining material technical blocker to integration was found.** This is acceptance of the text as a faithful, qualified exposition of the supplied research, not validation of a new globally admissible cost-constrained policy or reproduction of the reported simulation.

- Lines1480–1486 and caption1536 now separate skewness from level and explicitly give B in [1-L,1]. The incorrect usually-small/intermittently-large and near-maximum concentration claims are gone.
- Lines1784–1796 identify the cost extension as formal interior asymptotics and a stylized risky-fraction adjustment penalty. Line1860 distinguishes the formal growth coefficient from the heuristic Sharpe correction. Takeaways2618–2625 explicitly deny a demonstrated globally admissible growth rate. Feasibility2941 now says divergent speed alone proves neither small nor vanishing breach probability. Line3048 qualifies the frozen-density envelope argument by the unresolved boundary contribution. These changes resolve the material overclaim.
- Line2726 now attributes optimality to the cited portfolio-correspondence theorem, identifies the needed admissibility/growth assumptions, and explicitly says log monotonicity alone does not prove the reduction.
- Lines1714–1732 correctly distinguish underlying-price drawdown from wealth drawdown and specify strike maximization at fixed target spot. Lines1641–1642/1779 no longer claim a proved closest/best portfolio. Line1777 defines practical resets by an observation grid or threshold rather than treating continuous record times as separated reset dates.
- Line2839 now says quadratic-variation rate. Numerical values4.87%,5.5 years,7.8 years are corrected and independently recalculated; exact pre-rounding values are4.874683905%,5.545177444 and7.846634024.
- All three active numeric plot-data blocks remain identical to the source after these corrections. No result, proof sketch, active figure, or active table was removed.

Residual limitations are now disclosed rather than hidden: hard-floor cost admissibility remains unproved; the cost Sharpe correction omits the occupation-measure perturbation and has no finite-kappa error bound; the put overlay is local and does not guarantee the portfolio floor; the reported Monte Carlo experiment lacks source code/seed locally; actual policy implementation has discrete trading/jump/model-estimation risks outside the diffusion theorem. No additional manuscript change is required by this audit.
