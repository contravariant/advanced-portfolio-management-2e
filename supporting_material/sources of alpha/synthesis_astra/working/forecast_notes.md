# Forecast corpus and evidence audit

Prepared 2026-11-26. Both supplied substantive LaTeX sources were read completely, including embedded bibliographies; README was read. Their PDFs are each 10 pages. Rendered KPI p. 3 and protocol p. 2 were inspected against source mathematics; supplied residual-correlations.png was inspected directly. Originals unchanged.

## Corpus roles and provenance

1. `kpi-alpha-synthesis-source/kpi-alpha-synthesis.tex` / PDF, **When Better KPI Forecasts Do Not Produce Better Earnings Alpha**: a secondary internal synthesis of Anderson (13 Nov 2026) and Swordfish × Oracle (18 Nov 2026), not the primary notes themselves. It supplies the common Pearson decomposition, exact whisper example, pipeline alternatives, and reported diagnostic numbers. Underlying Anderson five-page note, Swordfish four-page excerpt, Appendices A–E, event-level panel, model code and train/test definitions are NOT in this folder. Cite this supplied synthesis for internal figures, with explicit indirect provenance; do not say we reviewed its underlying notes.
2. `forecast-protocol-focus.tex` / PDF, **What a Forecast Protocol Should Optimize** (24 Nov 2026): companion interpretation, transfer ratio and literature-based proposed protocol. Its own historical verification badges and claims that agents checked studies are not verification in our task. Contains several overclaims that should be corrected (below).
3. Macro library, README and cropped chart are dependencies/evidence, not additional research papers. Both substantive documents included; no exclusion warranted.

## Notation map

- S = realized consensus-relative KPI surprise; F = pre-event forecast of that same surprise, in same units. For vectors use K and Khat.
- W = market's expected KPI minus sell-side consensus; N = realization minus market expectation. Thus S=W+N. **W is not the team control vector** (the team used W for controls). Use C for controls in survey.
- O = g(K,C), realized-input Oracle; X = g(Khat,C), same frozen map with forecast inputs; Y = AlphaZ or event reaction return (different empirical targets; do not conflate).
- a=Corr(X,O); b=Corr(O,Y); r=Corr(X,Y); q=Corr(X−Proj_O X,Y−Proj_O Y); Δ=r−ab. For scalar illustration replace (X,O) by (F,S).
- D=X−O; v_D=Var(D)/Var(O); c_D=Cov(O,D)/Var(O).
- Companion's α and γ are loadings of F on W and N, NOT portfolio alpha/risk aversion. Rename to c_W,c_N if needed; ω=Var(W)/Var(S). τ=r/(ab) if ab nonzero.

## Mathematics verified and teaching route

### Projection first, mechanism second

For standardized x,o,y on exactly the same cohort/weights, u=x−ao, v=y−bo are orthogonal to o and have variances 1−a²,1−b². Therefore r=ab+sqrt((1−a²)(1−b²))q. No conditional independence or linear g needed. q undefined if either residual variance is zero, but Δ=0 in that case. Rank IC is a different quantity; standardize rank-transformed triples consistently if adapting algebra. Negative q is a diagnostic, not a causal mechanism or standalone short signal.

Feasible r interval ab ± sqrt((1−a²)(1−b²)). Exact cancellation r=0 with positive a,b feasible iff a²+b²≤1. No confidence inference follows from this feasible interval.

### Exact whisper calibration (source derivation, pedagogical reconstruction)

Assume centered mutually independent W,N,epsilon, S=W+N, F=W, Y=λN+epsilon, λ>0. Population realized-input slope β=λ Var(N)/(Var(W)+Var(N)); O=βS, X=βF. Cov(F,S)>0 and Cov(S,Y)>0, while Cov(F,Y)=0. The Oracle residual includes −βW, exactly cancelling the positive product contribution. Independence implies *every* measurable function of W alone has zero predictive conditional mean; mere uncorrelatedness suffices only for the linear covariance claim.

At Var(W)=.25, Var(N)=.75, λ=1, Var(epsilon)=2.765625: a=.5,b=.4,ab=.2,q≈−.25198,Δ=−.2,r=0. Once S observed, E[Y|S,F]=λ(S−F) under this independence model. That is a contemporaneous explanation, not proof the full reaction can be traded after release.

Allow F=c_W W+c_N N+eta, with eta orthogonal to W,N,epsilon. This is a covariance representation of legal pre-event information, not permission to use ex-post N. Cov(F,Y)=λ c_N Var(N), whereas Cov(F,S)=c_W Var(W)+c_N Var(N). Increasing c_W can improve KPI accuracy without increasing return covariance. For F=W+.2N, source's same variances yield a≈.756,r≈.151,q unchanged ≈−.252,τ=.5. Hence minimizing residual q is not an economic objective.

### Transfer ratio scope/corrections

τ=Corr(F,Y)/(Corr(F,S)Corr(S,Y)) = Cov(F,Y) Var(S)/(Cov(F,S)Cov(S,Y)). In the restrictive scalar whisper model, τ=c_N/[c_W ω+c_N(1−ω)]. The IV-looking moment ratio Cov(F,Y)/Cov(S,Y)=c_N follows from the imposed orthogonality conditions; it is not a causal identification result, and cannot be transplanted automatically to nonlinear composite (X,O).

The companion's interpretation of τ as an upper bound on useful covariance share needs c_N≥0, total Cov(F,S)>0, and 0≤ω≤1; then share=c_N Var(N)/Cov(F,S)=τ(1−ω). It is not a fraction in [0,1] absent additional sign restrictions. τ can be negative, exceed 1, or be unstable/undefined near ab=0. A rising c_N alone is not scale invariant: multiplying F rescales c_N without changing IC or portfolio opportunities. Use a fixed forecast scale or an economically calibrated payoff objective.

The companion's statistical statements ('full transfer rejected', 'below .2 at two SEs', cells indistinguishable) rely on denominator-fixed approximations, assumed per-cell n=8000 and no dependence correction. Do not repeat as inferential results. Jointly bootstrap (a,b,r) by event/date blocks; report the ratio only away from weak denominator regimes. A test of Δ=0 may be more stable than inference on τ. Lack of evidence against r=0 is not proof of zero attainable alpha.

Stratum decomposition is valid *only after within-stratum centering and unit-variance scaling and common stratum weights*. If q_s=0, pooled r=E_s[a_s b_s], a=E_s a_s, b=E_s b_s, so τ=1+Cov_s(a_s,b_s)/(E_s a_s E_s b_s). It is not an identity for raw pooled scores. Example of a purely compositional shortfall: equal strata (a,b)=(.9,.1),(.1,.9) give τ=.36 although each τ_s=1; all stratum correlation matrices are feasible. This is a new illustrative calculation, not data.

### Design claims to retain

m_−=E[Y|I_−] maximizes squared Pearson IC over I_− measurable scores: Cov(h,Y)=Cov(h,m_−), hence Corr(h,Y)²≤Var(m_−)/Var(Y). An Oracle with future labels is not this attainable ceiling. Teacher decomposition E[Y|I]=E[T|I]+E[Y−T|I] is exact. With identical linear regressors and unregularized least squares, two fitted heads sum to direct least squares; any superiority must come from regularization, data/pooling or feature restrictions, not algebra.

Averaging g over the joint conditional KPI distribution generally differs from g(E[K|I],C); it repairs a nonlinear plug-in mismatch but does not remove an omitted expectation channel. Sufficiency g(K,C)=E[Y|K,C,I] is a strong additional assumption. In the whisper example, integration and plug-in agree and both fail to predict the innovation from W alone.

Required baselines: frozen native missing-input model; controls-only retrain; direct model without/with forecast block; then structured alternatives. Distinguish labels available only in the future from usable features and from labels not yet available at training cutoff. Post-print models begin only after receipt/processing/executable quote, not before the gap. Separate anticipation, event, and executable post-event returns.

## Internal reported diagnostics (not independently reproduced empirical results)

Source synthesis §4.1 and chart: a=.435,b=.440,r=.016; product .1914; Δ=−.1754 from rounded displayed values (printed −.176); q=−.2169; τ=.08359. Chart labels n=8692, slope −1.283 in unstandardized residual coordinates, Pearson −.217, Spearman −.226. n is not independent effective sample size. Score moments v_D=.834,c_D=−.745 imply a=.435 under proposed normalizations; absent Appendix E prevents verification of definitions.

Scalar table (source §4.2): current revenue (r,a,b,q)=(.005,.473,.087,−.041); current EPS=(.011,.309,.142,−.035); current EBITDA=(.011,.433,.133,−.052); next revenue=(−.005,.351,.113,−.048); next EPS=(.010,.373,.166,−.057); next EBITDA=(.009,.295,.161,−.041). Pooled printed (.008,.38,.13,−.04), printed additive δ=−.037 does not reconcile: r−ab=−.0414, even ordinary rounding insufficient. Do not use pooled row for inference. About 48k scalar rows are not 48k independent events.

Derived only: regression y on (o,x) has coefficient on x Δ/(1−a²)≈−.216; coefficient on o b−aΔ/(1−a²)≈.534; incremental R² over o alone Δ²/(1−a²)≈.038; total R²≈.232. If only x legal, its standardized coefficient is r=.016, not −.216.

Other team reports (unverified without event panel): missing routing similar/slightly better than plug-in; conditioning on one pre-print drift proxy leaves q unchanged; all six input errors correlate positively with score difference D; damage distributed across current and next blocks. Do not infer causation from error correlations. Signed block path attribution can decompose Cov(D,Y residual)/[σ_Xσ_Y], but mixed realized/forecast vectors may be off-manifold.

Additional overclaims to avoid from companion: historical LLM-contaminated scores are not necessarily upper bounds (bias sign is unrestricted); cross-study R² comparisons cannot identify future-information leakage; 'larger models will find the same zero' is unsupported; a t≥3 hurdle alone is not valid multiple-testing control; raw count n cannot deliver reliable correlation SE without a sampling model.

## Additional primary research retrieved and checked

### Schafhäutle and Veenman (2024)

**Crowdsourced Forecasts and the Market Reaction to Earnings Announcement News**, The Accounting Review 99(2), 421–456; DOI 10.2308/TAR-2021-0055. Published full text, downloaded 26 Nov 2026: https://pure.uva.nl/ws/files/228699463/Crowdsourced_Forecasts_and_the_Market_Reaction.pdf . Local `forecast_schafhautle_veenman_2024.pdf` and `.txt`. Reviewed methods, central Tables 1–4, identification/sensitivity discussion, Appendix A variable definitions and Appendix B; not a new replication.

Sample: 48,586 covered firm-quarters, 2,668 firms, 2012–2020; extended sample 128,182 firm-quarters, 2010–2020. Consensus uses each forecaster's latest estimate in prior 120 days. Table 3 (p.431): one-cent crowd-minus-Street gap predicts 79.1% beating Street vs 66.6% for minus-one-cent gap, with no significant incremental announcement-return relation. Table 4 (pp.438–440): earnings-pessimism gross event spread 68.2bp pre-coverage (t=5.87), 16.0bp after (t=1.16); revenue mispricing survives in regression (sum=.367 percentage points,p=.0088). Controls/SE cluster firm and year-quarter. Coverage is nonrandom (explicit p.440/450 caveat); sample mean CRSP size decile 8.1, so inference is not universal. Stacked DiD sensitivity in Table 9 supports, but cannot prove, the causal interpretation. Suitable synthesis role: forecasting the Street beat can capture information already incorporated into price; wider dissemination can erode returns without erasing forecasting ability.

### Martineau (2022)

**Rest in Peace Post-Earnings Announcement Drift**, Critical Finance Review 11(3–4), 613–646; DOI 10.1561/104.00000122. Accessible accepted draft has 46 pages and draft pagination, downloaded from journal editorial site: https://cfr.ivo-welch.info/published/papers/martineau2021rest.pdf . Local `forecast_martineau_accepted.pdf` / `.txt`. Read main text §§1–6 (pp.1–35); appendix literature catalog is not needed for central claims. Separate Internet Appendix referred to in paper not retrieved; do not claim it reviewed.

Compustat 1973–2019 has 593,654 events; I/B/E/S 1984–2019 has 312,462. Analyst surprise: EPS less median latest 90-day forecasts, divided by price five days pre-event; microcap cutoff NYSE 20th percentile. Table 3 p.23 uses firm/time effects and two-way clustering. Analyst surprises do not positively predict BHAR[2,60] outside microcaps since 2006; 2016–2019 coefficient actually negative. Figures 7/9 and Table 4 retain short 2–5-day/microcap/no-analyst qualifications. Do not summarize as all earnings alpha disappearing. Main sample ends 2019, not current 2026. Full-window explanation and actionable delayed returns remain different estimands. In §5 a slope near one from an unbiasedness regression is consistent with efficiency along the tested projection, not proof of a martingale against every information set.

### Marzban, Sandgathe and Kalnay (2006)

**MOS, Perfect Prog, and Reanalysis**, Monthly Weather Review 134(2), 657–663; DOI 10.1175/MWR3088.1. Author manuscript dated 5 July 2005, 25 manuscript pages including figures, downloaded from https://faculty.washington.edu/marzban/mos.pdf . Local `forecast_marzban_2005.pdf` / `.txt`. Main argument and equations read, no empirical financial claims. Published metadata verified on publisher page https://journals.ametsoc.org/doi/abs/10.1175/MWR3088.1 .

Equations (1)–(2), manuscript pp.9–10, distinguish training on observed predictors then serving forecasts (perfect prog) from fitting directly on archived model forecasts (MOS). Equations (7), (12)–(14), pp.11–14, explain the linear squared-loss superiority within their statistical model. §3.2 and §4 distinguish lower population forecast error from parameter uncertainty due to scarce forecast histories; authors explicitly qualify generalization beyond linear/representative-sample assumptions. This is an analogy and analytical precedent for a served-forecast refit, not empirical evidence of finance profitability. Our simpler same-distribution centered one-predictor identity is MSE(βF)−MSE(θF)=(β−θ)²Var(F), θ=Cov(F,Y)/Var(F). It does not promise out-of-sample improvement after coefficient estimation or regime change.

### Access / version limits

Bouchaud et al. (2019) MIT accepted-version metadata verified, but download returns HTTP429: https://dspace.mit.edu/bitstreams/9f79e6a9-3f03-457f-9741-303d9ed0c4bd/download . Do not label this full text reviewed based on our retrieval. Existing local drafts cite it; one may explain sticky-expectations teaching models explicitly as reconstructions without claiming fresh empirical verification.

Campbell et al. expectations paper: found author dissertation full-text route and 2025 replication package but did not download/read, so not added as independently verified evidence: https://openscholar.uga.edu/record/2168/files/Harrison_Ham_Dissertation%204_9_24.pdf ; https://data.mendeley.com/datasets/2pg764w6gs/1 . A new additional research route, not evidence used here.

## Original synthesis deductions / proposals (not claimed historically novel)

1. **Information value is conditional, not a standalone accuracy ranking.** Let I0⊂I1, m_j=E[Y|I_j], finite second moments. Tower property yields E[m1|I0]=m0 and E[m1²]−E[m0²]=E[(m1−m0)²]. Under the explicit quadratic decision objective E[hY−(κ/2)h²], κ>0 constant and h measurable in I_j, optimum h_j=m_j/κ; incremental maximal objective is E[(m1−m0)²]/(2κ). Thus a forecast has zero incremental value if it only reconstructs information already in baseline, even if forecast-realization accuracy is high. Constraints, costs and state-dependent risk alter formula; this is an idealized upper benchmark, not tradable result.
2. **Error-weighting should follow the payoff map.** With linear payoff Y=β'K+u and a legal forecast Khat, forecasting losses relevant for the map are E[(β'(Khat−K))²]=tr(ββ' E[ee']), not trace E[ee']. Improving noisy low-payoff directions can lower KPI MSE while worsening price-sensitive errors; covariance across KPI errors matters. Unless u is orthogonal to the forecast information, minimizing this map error still need not maximize return value. This directly connects multivariate KPI design to the exact scalar cancellation.
3. **τ is a pipeline audit, not a scalable resource-allocation rule.** Pure compositional example above gives low pooled τ without bad within-cell transfer. Conversely a near-zero product can create huge τ with tiny economically irrelevant r. Allocate research using paired incremental net portfolio value under the same deployment clock; use (a,b,q,Δ,τ) to diagnose why a specific frozen interface failed.
4. **Forecast vintages are different information sets, not repeated independent events.** Freeze I_t for each vintage; distinguish a forecast predicting the realization from predicting price change after its own timestamp. The event's pre-release drift before the forecast cannot be earned by that forecast. An event-level ledger and date-block validation are necessary to connect the broad fundamental-value story to the internal KPI evidence.
