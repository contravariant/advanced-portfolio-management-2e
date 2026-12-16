# Essential-theory chapter: mathematical appendix

Owned output: chapter/technical_appendix.tex. The original survey and all other files were left unchanged. Reviewed sections/02_problems.tex, sections/03_solutions.tex and the existing root's notation declarations. New appendix assumes the parent predeclares `result`; it supplies one section and six subsections after `\appendix`.

## Body-facing claims and labels

- `app:alpha`, `app:accounting`: net expected alpha requires a stated horizon, information set, benchmark and actual strategy costs. A subjective forecast is not a validated true return.
- `app:gap`: exact expected gain is current gap minus expected exit gap plus expected value growth and distributions. Only zero expected value carry yields gain = expected gap closure. Benchmark-matched carry must be accounted for explicitly.
- `app:clearing`, `app:price`, `app:expectedgain`: under unrestricted quadratic demand, marginal beliefs are weighted by risk capacity; price also reflects residual supply. Clearing's dollar supply premium is not automatically factor-model alpha.
- `app:supply`, `app:impactcov`: fixed-belief local response is 1/(A+s); forecast mean pressure needs Cov(impact,order), not merely product of averages.
- `app:disagreement`: probability error and conditional payoff error are distinct.
- `app:binaryresult`, `app:capture`, `app:symmetriccapture`: common likelihood and posterior-mean prices imply binary capture coefficient Var(reference posterior)/Var(reference state), in [0,1]. A .75-accurate symmetric signal captures .25 of the edge, so $6 terminal edge yields $1.50 expected exit gain in the worked model. This is model-specific, not an empirical universal fraction.
- `app:news`, `app:surprise`, `app:transfer`, `app:cancellation`: skill against consensus can recover what is already priced. Two positive prediction correlations can cancel because the residual covariance is negative. Exact independent whisper example is provided; no transfer-ratio or source-specific diagnostic statistics retained.
- `app:funding`, `app:survival`, `app:jointpayoff`: independent exponential revelation/forced-exit times produce nu/(nu+h+r) capture for stipulated convergence payoff. General profit must include both stopping-state payoffs and dependence.
- `app:research`, `app:infovalue`, `app:costthreshold`: extra information is worth E[(m1-m0)^2]/2k in a fixed quadratic decision model. Linear costs create a no-trade threshold. Additional data costs and changing entry prices are outside that fixed-opportunity comparison.

## Assumption and proof audit

1. Generic gap identity uses an arbitrary model-dependent value process and retains expected carry. It does not equate risk-adjusted prices with physical conditional means.
2. One-period capacity clearing treats beliefs/slopes and the separate holding group as fixed. u is shares, not cash flows; price differences become returns only after division by entry price. Endogenous supply differentiation holds other arguments fixed.
3. Binary catalyst proof uses a reference prior strictly inside (0,1), common signal likelihood and a reference posterior price. Analyst p may be 0 or 1. Conditional means given either state are defined under the shared likelihood. Law of total variance supplies the bound. If assumptions change, equality fails; the formally defined variance ratio itself does not magically become unbounded.
4. Transfer uses population Pearson moments with common weights/cohort. Degenerate residual variances are handled separately. Independence is invoked only for the stronger conditional-mean cancellation; covariance cancellation follows from orthogonality. Post-print conditional explanation is not a post-execution strategy.
5. Exp(0) is avoided: h=0 explicitly means no forced exit. Integral is convergence-payoff expectation, not total P&L. General joint payoff includes gains/losses in either stopping state.
6. Information value assumes nested sigma fields and the same physical/model probability, return target, fixed penalty and unrestricted feasible actions. Square integrability establishes all projection moments. Convex optimized objective plus conditional Jensen supports nonnegative information value with fixed proportional costs; strict gain can be zero.

Only existing bibliography keys `allen2006`, `shleifer1997` are cited. No source-corpus commentary, empirical data or provenance digressions appear in the appendix. No new novelty claim is made.
