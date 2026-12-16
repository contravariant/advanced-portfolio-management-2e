# Claude source audit for the integrated synthesis

Source read in full: `synthesis_carbon/theory_of_alpha_fable5.2/theory_of_alpha_claude.tex` (1321 lines), its complete bibliography, and the central blocks of `working/verify_theory.py`. This is source analysis, not the required final independent review. Original files were not changed; source simulation was not rerun because it writes into its original working directory.

## What to preserve, and where it comes from

1. **General clearing identity** (Assumption Market, lines 230–257; Proposition Two sources, 494–535). Linear demands `n_i=a_i(E_i p_next-p)` imply `p=Ebar p_next-pi+lambda u`, with `lambda=1/sum a_i`, `q_i=lambda a_i`, `pi=lambda nbar`. Individual subjective benchmark excess expectation is disagreement about next price minus current pressure carry. Active deviations cancel share for share. The average of subjective forecasts is not an objective aggregate alpha. This result can be the bridge to Carbon: it remains valid with heterogeneous beliefs.
2. **Common-belief specialization** (Assumptions Beliefs/Pressure, 262–298; Price proposition, 545–563). Common information means tower property; exogenous AR(1) inelastic positions produce exact finite-terminal price `p_t=m_t-(T-t)pi+c_(T-t)u_t`, `c_k=lambda sum_{j=0}^{k-1}phi^j`. The stationary approximation is `Psi=Lambda u`, `Lambda=lambda/(1-phi)`. Keep finite-terminal formula to avoid spurious singularities and terminal inconsistencies.
3. **Four return components** (Theorem Anatomy, 568–603). With jointly Gaussian independent market error N, public-signal noise eta, current stationary pressure Psi, and subsequent flow innovation xi: `R_h=rho_h N + rho_h eta - delta_h Psi + xi`, where `rho=VarN/(VarN+Vareta)`, `delta=1-phi^h`. Variances: `rho² VarN`, `rho(1-rho)VarN`, `delta² VarPsi`, `delta(2-delta)VarPsi`. This is a correct special-case partition, not a universal empirical decomposition. Pressure currently known to market still earns a premium relative to the constant benchmark.
4. **Reliability versus coverage** (301–363). `N=Q+N_resid`, raw view `d=Q+eps`, independent Gaussian pieces. `beta=VarQ/(VarQ+Vareps)`, calibrated `x=beta d`, `kappa=Varx/VarN=beta*(VarQ/VarN)`. This distinction is valuable: confidence in a narrow piece of truth does not imply a precise full-company valuation.
5. **Raw valuation gap versus expected realization** (Theorem Position, 711–779). `G=Q+eps-Psi`. Given pressure estimate Psihat with orthogonal Gaussian error e, and a diffuse market-belief level, `alpha=c_h(G+Psihat)-delta Psihat`, `c_h=(rho VarQ+delta Vare)/(VarQ+Vareps+Vare)`. No estimate gives variance-weighted mixture of truth closure and pressure decay; own error contributes zero expected gain under the model. Exact pressure identification gives `alpha=rho beta d-delta Psi`.
6. **Forecast-quality decomposition** (Theorem Quality, 852–909). For independent forecasts of independent components, squared IC is sum of component variance share times forecastable share. Known pressure makes its forecastable share one. More general rule: `IC²=Var(E[R|I])/VarR`; cross terms are required when conditional forecasts share a statistic. The model's recognition share is a Bayesian information-resolution parameter, not a generic probability of a catalyst firing.
7. **Portfolio covariance geometry** (Proposition Book, 910–942). Conditional on current information and a positive definite conditional covariance Sigma: `w*=Sigma^-1 alpha`, `IR(w)=corr_Sigma(w,w*) sqrt(alpha' Sigma^-1 alpha)` exactly. For a paper book wh, decompose w into its Sigma projection on wh and residual overlay: `IR(w)=TC IR(wh)+sqrt(1-TC²)IR(overlay)`. Overlay can add or subtract alpha. These are stronger and safer than an unqualified IC×TC×sqrt(breadth) multiplication.
8. **Transfer/whisper diagnostic** (1200–1225). S=W+N, Y=psi N+eps with residual orthogonal to F,W,N. `Cov(F,Y)/Cov(S,Y)=Cov(F,N)/VarN` is an identifiable loading if denominator nonzero and exclusion assumptions hold. It equals kappa only for a correctly calibrated forecast of N (possibly plus known W orthogonal to N), not for an arbitrary forecast of S. Correlation product `tau*r_FS²` is the loading after linear calibration to S. Keep as a restricted diagnostic, not generic information-share estimator.
9. **Budget condition** (1033–1041). At full resolution with independent Gaussian signal errors, constant market uncertainty, and research precision linear in effort, `sum kappa_n/(1-kappa_n)=VarN * total_precision` independent of allocation. This is a specific knife-edge; at intermediate recognition, fixed costs, heterogeneous targets, correlations, and capacity constraints it changes. It does not prove that concentration is optimal.

## Material corrections and boundaries

### Conditional ceiling is not realized book IR (high importance)

Equation `eq:book` at lines 944–973 puts the state-dependent `IR(w)^2` on the left and a sum obtained by taking expectations on the right. The source later says the sum is the mean of a squared ceiling and TC is treated as constant, but the displayed equation remains wrong. At most, with constant TC*, write `E[IR(w)^2]=(TC*)² sum IC_n²/(1-IC_n²)` for independent components with constant conditional residual variances; approximate each denominator only for small IC². With random TC*, keep `E[(TC*)² IR*²]`.

Even the corrected RMS conditional ceiling is NOT the unconditional Sharpe/information ratio of a dynamically weighted strategy. Total P&L variance contains `Var(w'alpha)` as well as `E[w'Sigma w]`. A simple Gaussian counterexample: one alpha with variance A, independent residual with variance V, w=alpha/V. Mean profit A/V, variance `A/V+2(A/V)^2`, so squared unconditional Sharpe is `(A/V)/(1+2A/V)`, whereas `E[IR*²]=A/V`. Recommend keep conditional geometry and label RMS quantities explicitly, avoiding an implied realized-IR identity.

### Constant conditional variance needs an explicit assumption

The return-to-profit formula (397–406) and Prop. Book(b) use `V=(1-IC²)VarR` as a constant conditional variance. That is true under jointly Gaussian linear signals, but Assumption Investor(d) only calls the extra noise/flow signals independent; it never says jointly Gaussian. With general signals, law of total variance supplies `E[V(I)]=(1-IC²)VarR`, not pointwise equality, and optimal value is `E[alpha²/V(I)]/(2gamma)`. State homoskedastic Gaussian restriction wherever the scalar IC transformation is used.

### Distant-terminal approximation cannot be extended to terminal or phi=1

All stationary four-component formulas require `phi^(T-t-h)` negligible too, not just `phi^(T-t)`. At the payoff, the new-flow price term disappears, and `R_(t,T)=N_t-c_(T-t)u_t`; stationary h→infinity is a different limit. Exact expected flow carry over h periods is `-c_h u_t`. In the permanent-position case phi=1, `c_k=lambda k`, and expected price-pressure closure is `-lambda h u_t`: holdings do not reverse, but the finite-lived claim's price wedge shrinks as maturity approaches. Thus the assumptions table's 'nothing reverses before the payoff' is ambiguous/misleading. Keep exact c_k first.

### Extensions can break structure, not just move terms

Lines 415–419 assert none of the assumption failures changes the theory structure. Heterogeneous beliefs destroy the common-belief martingale and simple recognition mechanism; endogenous information-revealing flows, uncertain risk capacity, and corporate reflexivity may require new state variables and change the model. Synthesis should say the return accounting survives, while orthogonal partition and scalar closures need rederivation.

### Catalyst-specific recognition needs the full variance denominator

Assumptions-table replacement `rho_Q` for rho and multiplication of the first IC term by `(rho_Q/rho)^2` only works if rho in the baseline term is redefined as the aggregate variance-weighted recognition share AND the variance of the whole return is updated/held fixed consistently. The script deliberately adjusts other components' recognition to keep aggregate news variance fixed. Without that artificial restriction, compute `rho_Q² Var(x)/Var(R_new)` directly. A clean extension uses independent payoff pieces N_j and signals, each with its own rho_j; news variance is `sum rho_j VarN_j` and forecastable truth variance is `sum rho_j² Var(x_j)` (plus any cross terms).

### Empirical loading is not generally an information share or upper bound

The statement that a forecaster unable to separate W and N necessarily has loading greater than their information share requires positive loading on both pieces and calibration, e.g. F=aW+bN+noise with relevant sign restrictions. Arbitrary mixed or negatively loaded signals can reverse the comparison. Keep exact covariance identity; state special cases separately. Tau need not lie in [0,1] and is unstable when its denominator is small. The proprietary 8,692-event example (1276–1287) has only correlations and nonlinear scores; it cannot justify an identified kappa or its quoted '1.5 standard errors'. Omit the standard-error claim without event data and a specified sampling law; arguably omit the whole proprietary aside for this succinct synthesis.

### Smaller corrections

- Example Book (979–983): TC*=0.6 retains 60% and loses **40%**, not 'three-fifths'.
- Costs (986–988): execution, borrow, financing and impact costs are not universally certain. Some known fees are certain; expected costs and their risk belong in net strategy outcomes.
- A regression slope of one is necessary but not sufficient for forecast calibration. Include intercept and conditional calibration/out-of-sample checks; slope rescaling cannot fix wrong component weighting.
- 'Research only' IC should be described as the incremental research forecast or restricted strategy: if investor knows both m and executable p, she also knows pressure; the full conditional alpha includes it.
- The continuous h→0 results and derivatives need a continuous-time interpolation of the discrete-date model; phi=0 lies outside log(phi) formulas.
- Error-correlation statements need the full covariance formula. 'Usually analyst error larger' is an unsupported generalization; correlation can increase, decrease, or reverse the signal depending on signs and variances.

## Numerical illustration worth retaining

The single $10-gap example is coherent and teachable. With VarN=100, VarQ=9, Vareps=36, VarPsi=2.25, rho=.5, delta=.75:
- reliability .20, coverage .09, information share .018;
- gap proportions 9/47.25=.190476, 36/47.25=.761905, 2.25/47.25=.047619;
- alpha for gap10 = 10*(.5*9+.75*2.25)/47.25 = 1.309524;
- if pressure is observed as -3, valuation-vs-market gap=7 and alpha=.5*.2*7+.75*3=2.95;
- VarR=.5*100+2*.75*2.25=53.375;
- research IC²=.25*.018*100/53.375=.008430913;
- full known-pressure IC² adds .75²*2.25/53.375=.023711944, totaling .032142857;
- raw-gap IC²=(.130952381²*47.25)/53.375=.015180662.
These are illustrative arithmetic, not market estimates. Source simulation code is present and explicitly labeled validation of algebra only.

## Evidence handling

All 12 rows of the source's published-results table are secondary summaries; source explicitly says this. No empirical results are newly replicated. In the new synthesis, prefer a few primary-text-verified findings connected directly to retained mechanisms rather than reciting the table.

- McLean/Pontiff: postpublication decline is consistent with learning, not an identified change in kappa alone; selection, changing risk, implementation and other mechanisms remain.
- Ball/Shivakumar annual information metric is not the Gaussian rho about a fixed terminal payoff without additional assumptions.
- Gabaix/Koijen aggregate dollar capitalization/dollar inflow multiplier does not numerically equal Lambda, whose units here are price per share of inelastic holdings; normalize and match horizon/market first.
- Greenwood/Sammon: anticipation is one possible explanation; migration across indexes, changed demand shocks and supply adaptation also matter. The synthesis must not identify anticipation from the trend alone.
- Crowdsourced forecasts: predictor is the preannouncement crowdsourced-minus-analyst gap, not every crowd-derived statistic. Realized crowd-surprise return explanatory power is a distinct result.
- Wardlaw is a measurement correction for a particular pressure proxy, not proof no liquidity effects exist.
- Early exits forgo later expected profit, but capital reallocation and funding constraints can rationally make early exit optimal.

Live primary-source metadata/abstract checks (not full-paper reads):
1. Federal Reserve 2021 working-paper page verifies about one-third forgone profitability and expressly gives reallocation/tighter financing as explanations: https://www.federalreserve.gov/econres/feds/fundamental-arbitrage-under-microscope-evidence-from-detailed-hedge-fund-transaction-data.htm ; full text available https://www.federalreserve.gov/econres/feds/files/2021022pap.pdf .
2. Harvard repository published-version record (April 2025, JF80(2),657–698) verifies 7.4% in 1990s to .3% later: https://dash.harvard.edu/entities/publication/2cc676bd-c8da-40e7-b112-3ecc8644e687 . Revised full primary manuscript available https://www.hbs.edu/ris/Publication%20Files/Disappearing%20Index%20Effect_a52f53b8-d7dc-4d7c-9ddf-97f13dc2d2ae.pdf . Do not mix 2023 draft numbers with later abstract.
3. Wiley Wardlaw abstract verifies standard measure mechanically incorporates returns and corrected decline negligible with no reversal: https://onlinelibrary.wiley.com/doi/full/10.1111/jofi.12962 . Main full text not inspected in this audit.

## Notation bridge to Carbon

Do not reuse rho for two different objects: Claude rho/varrho is recognition; Carbon rho is payout/resale log-linearization weight. Use e.g. chi_h for recognition and rho for resale. Claude lambda is dollars-per-share impact of holdings; Carbon return-demand lambda has different normalization. Distinguish dollar gain R from simple/log return r; Claude pi is a constant dollar supply premium, not a factor-model rate. Claude m is terminal-payoff belief; Carbon m is required-return rate. Rename common payoff belief mu_t and required return k_t. Claude Lambda=lambda/(1-phi) is the common-belief non-discounted distant-terminal multiplier, while the DCF/log-return persistent-flow multiplier generally includes resale discount rho and becomes 1/(1-rho phi). They cannot be interchanged by symbol substitution.
