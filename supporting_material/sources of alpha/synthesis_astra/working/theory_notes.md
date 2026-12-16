# Theory corpus and primary-source research

Prepared 2026-11-26. Ownership of this note and `working/sources/theory_*` only. Original files unchanged.

## Coverage and status

Read all three local LaTeX documents (including the Carbon dossier and references):

1. `astra6/Astra6_alpha.tex`, *Sources of Alpha in Fundamental Investing*, undated, unnamed author. A disciplined conceptual synthesis with a benchmark-relative forecast-alpha definition, reverse-valuation identification caveat, a valuation-gap return identity, a convergence illustration, and limits-to-arbitrage discussion. This is a supplied secondary manuscript, not an independently peer-reviewed source.
2. `astra6.2/astra6.2_alpha.tex`, *Where Fundamental Alpha Comes From*, undated, unnamed author. Adds a coherent operating-to-payoff narrative, a binary permit example, separate event-probability and conditional-price skills, a mean–variance market-clearing example, realization via contractual payoffs, and activism. Supplied secondary manuscript.
3. `carbon_high/sources_of_alpha.tex`, *Fundamental Investing: The Anatomy of Alpha*, with introduction and research dossier. Broadest bibliography, explicit coordination model and reflexivity/ownership/flow ideas, but often overstates what equations or empirical evidence establish. Its themes belong in the synthesis; its strongest rhetoric and several purported identities should not be carried over literally.

No exclusion of these three sources is warranted. None has an existing PDF in its own folder. Source expressions can be inspected directly; two primary-paper equation pages have also been rendered for verification. Other citations appearing in these manuscripts are bibliographic leads, not automatically full reviewed papers.

## Local source map and integration

### Astra6

- Beginning through `eq:alpha`: distinguish shareholder total return from expected net alpha after a named benchmark and implementation cost. Cash distributions accumulated to the exit date, corporate actions consistent with original position. Expected alpha remains an analyst forecast, not evidence of skill.
- `eq:reverse`: a single market price constrains a multidimensional valuation model; cannot identify growth, margins, reinvestment, risk premia and horizon simultaneously. Published analyst consensus, private investor expectations and price-consistent scenarios are distinct objects.
- `eq:campbell`: log-return cash-flow-news/discount-rate-news relation is approximate, requires terminal condition, and is an accounting relation rather than causal identification.
- `eq:beauty`: an average-belief operator is generally not a conditional-expectation operator. Individuals can obey the tower property while the population average fails it.
- Passage on Treynor/distributions: cash can realize value without a later holder adopting the analyst's valuation. Persistent percentage discounts and retained value do not alone guarantee abnormal compounding returns.
- Positioning/flows: large holdings are stocks, not directional flow forecasts; fragility predicts conditional volatility/comovement, not an automatic negative expected return. Noninformational flow shocks need not be transitory.
- `eq:gap`: with ex-distribution model valuation V, dollar gap g=V−P, consistent accumulated D and horizon H,
  alpha_hat = E[V_T−V_t+D]/P_t + (g_t−E[g_T])/P_t − b − c.
  Exact algebra conditional on a chosen valuation anchor; not identification of true value.
- `eq:convergence`: E[g_T]=exp(−kappa H)g_t is an assumed dollar-gap process, not a theorem from undervaluation.
- Worked example: P=80,V=100,E V_T=107,E D=3,E g_T=10 => E P_T=97, total return=.25; benchmark .10 and cost .01 => .14 net forecast alpha. E g_T=30 => P_T=77 and return=0.

### Astra6.2

- Opening (Callaway/Coastcast): public customer news can have delayed supplier implications. Its dates and 20% narrative are reported secondhand from Cohen–Frazzini; independently verify before presenting as a newly checked empirical example.
- “What counts as alpha”: alpha=E^A[R−r_f−beta'F]−c. Strong teaching example: broad-market versus homebuilder benchmark distinguishes sector timing from name-specific selection.
- “What the price already pays for”: a KPI beat may be anticipated by private investors even when absent from sell-side consensus. Reference to Schafhäutle–Veenman (2012–20 sample) warrants primary checking by forecast researcher.
- “The next buyer”: binary permit example is fully internally reproducible. Terminal 120/80, market prior .5, analyst prior .65, zero rates/risk/cost. Analyst value 106 vs P0=100. Public signal has accuracy .75 in either state; market prices at exit 110 or 90. Analyst probability positive=.575, expected exit=101.50, so 25% of subjective terminal edge materializes by exit.
- Same section: scenario difference identity
  E_p A−E_q B = sum_s(p_s−q_s)B_s + sum_s p_s(A_s−B_s).
  Exact and asymmetric in the choice of reference; the terms are forecast-probability disagreement and conditional-payoff disagreement, not unique economic causes. It is not necessarily alpha unless benchmark, price and costs are matched.
- “Who holds the shares”: x_j=a_j(mu_j−GP), a_j>0, collective net supply S. GP=(sum a_j mu_j−S)/(sum a_j). All quantities in dollars/shares: a_j has shares per dollar; increasing residual supply by ΔS lowers price by ΔS/(G sum a_j) holding beliefs/capacity fixed. Demand can follow mean–variance utility with a_j=1/(gamma_j sigma_j²). With heterogeneous variances, the a_j weights include beliefs about risk, not just capital size.
- “How value reaches the shareholder”: distinguish information releases, enforceable cash realizations, survival of the economic claim and endogenous payoff changes from activism. These are genuinely different mechanisms, not independent additive premia.

### Carbon: preserve themes, correct claims

- Sec. 1, lines 95–99: costly-information equilibrium supports imperfect information revelation under its assumptions, not a universal proof that markets must be far from intrinsic value. The Asness less-efficient-market thesis is an argument requiring separate evidence, not established secular fact.
- Sec. 2: Sharpe's arithmetic describes value-weighted aggregate active management relative to its matching market before costs; it does not prove each profitable trade requires an irrational loser. Agents can differ in liabilities, timing, risk tolerance or service needs.
- Sec. 2: TC is conventionally a constrained-versus-ideal portfolio alignment object, not the KPI-to-return transfer ratio. IC×sqrt(breadth) depends on independence, aggregation/scaling and optimization assumptions. Fifteen multi-year ideas cannot be inserted as 15 annual independent bets without a time convention.
- Sec. 3, lines 170–177: “excess returns come exclusively from expectations revisions” is too strong. Cash payouts at a favorable price and compensation for risk/illiquidity matter. Campbell's expression is based on log-linearization and a no-bubble terminal condition; not an exact identity in untransformed price/cash flows. Replacing dividends by free cash flow without an appropriate claim/reinvestment specification is invalid.
- Sec. 3, lines 184–199: λ defined by proportional true forecast gap need not lie in [−1,1]; it is not generally a correlation. κ_h λ Δ is a stylized conditional relation, not a universal expected-alpha theorem. If Δ<0 and λ<0, the product is positive, contradicting the manuscript's unqualified “contrarianism destroys wealth” sign statement. Benchmark, costs, payoff conversion and investor position direction are absent. Best replace with explicitly derived disclosure model below.
- Sec. 3/dossier pillar 2: concentration of anomaly returns around news is consistent with expectation errors, but does not by itself prove risk explanations impossible or identify unbiased beliefs. Survey valuation ratios are not firm-return variance decompositions; do not equate their percentages.
- Sec. 4, lines 223–245: the quadratic coordination objective yields a best-response action. Its aggregate action is not automatically an asset-market clearing price. To interpret it as P requires a separate price formation model. The original Morris–Shin welfare objective includes a zero-sum relative-distance term; Carbon's simple squared distance to mean gives the same best-response FOC in a continuum but not the same welfare function. Do not transfer the original welfare result to the altered objective.
- Sec. 4: r=0 is absence of strategic coordination in that model, not literally infinite investor horizon. r=.85 is illustrative, not estimated for pod shops. Gaussian independence/common-prior assumptions need stating.
- Sec. 4, lines 249–260: the actual AMS pricing recursion includes risk compensation times net supply; it cannot generally be replaced by P_t=δ average E_t[P_{t+1}] without qualifications. Its mean-price results average over supply shocks conditional on fundamentals, not necessarily tradable unconditional return predictability.
- Sec. 4 reflexivity: theta(P)=theta0+gamma(P−theta0) is a local reduced-form assumption, not an identified empirical coefficient. Raising equity can change per-share payoffs and ownership; use consistent dilution/financing conventions. Neither positivity nor magnitude of gamma is universal.
- Sec. 5: ownership concentration plus correlated funding shocks gives a variance object; claims of inevitable asymmetric −25% vs +2% reactions are hypothetical, not calibrated implications. “Ownership structure is destiny” is rhetoric.
- Sec. 6: finite demand elasticity is compatible with rational risk-bearing; CAPM does not imply each individual asset is perfectly substitutable in arbitrary size. Macro allocation elasticity and short-horizon square-root execution impact have different shocks, timescales, units and estimands. Latent-demand residuals can absorb omitted fundamental information; cannot interpret their variance share as exclusively nonfundamental.
- Sec. 6: numeric elasticities, fixed flow multipliers, 8–10% fire-sale gaps, complete mean reversion and changes in passive elasticity require primary verification by market researcher; not universal constants. Anticipated flows can be priced before execution.
- Sec. 7 “master dislocation identity”: equality is a chosen decomposition, not a uniquely measured structural law. Beauty-contest effects, risk bearing and demand are jointly endogenous and overlap. Worse, the earlier B=P−average E[theta] is in dollars while the final p,v are logarithms; symbol reuse silently changes units. Avoid stacking independent alpha estimates from those terms.

## Notation map for integrated manuscript

| Object | Astra6 | Astra6.2 | Carbon | Suggested integrated notation |
|---|---|---|---|---|
| Analyst expectation | E_t^I | E_t^A | E_t^(k) | E_t^A |
| Public/reference pricing beliefs | implicit model / average E | explicit q | E_t^(m), bar v | E^M only when an explicit model defines it; C for published consensus |
| Shareholder total payoff | P_T+D_tT | P_T + distributions | theta / dividends / V | X_H=P_H+D_H in dollars |
| Price | P_t | P, P0 | P or log p | P in dollars; p=log P only in dedicated log decomposition |
| Model valuation gap | g=V−P | implicit | v^k−p | g=V^A−P dollars; g/P return units |
| Ex ante expected net alpha | alpha_hat | alpha_hat | alpha and κλΔ | m_H=E^A[R_H−B_H]−cost_H or clearly named alpha_hat |
| Coordination parameter | n/a | n/a | r | χ to avoid return r |
| Signal precisions | n/a | accuracy .75 | α,β | τ_public, τ_private to avoid alpha/beta finance collisions |
| Funding / risk tolerance | qualitative | a_j | G fragility, Ω | a_j risk-bearing weight; Ω flow covariance; separate variance G_i |
| Revealed edge fraction | κ in gap-decay illustration | .25 implied | κ_h assumed | κ_H defined explicitly; do not identify with TC or KPI ratio |

## Independently retrieved primary texts

All four PDFs and extracted full text are under `working/sources/theory_*`. Downloads succeeded via approved network escalation. These are published article PDFs, not abstracts. Main papers read throughout; relevant mathematical appendices read for GS and AMS. MS refers to a separate online appendix not contained in its PDF; no claim requiring that appendix is used. Detailed long-horizon AMS appendix algebra has extraction artifacts; only the equations and propositions needed below were verified from readable core PDF pages. Source-derived summaries below are deliberately compact; direct quotation unnecessary.

### Morris & Shin (2002)

- Citation: Stephen Morris and Hyun Song Shin, “Social Value of Public Information,” *American Economic Review* 92(5), 1521–1534. DOI 10.1257/000282802762024610.
- Full text: https://economics.mit.edu/sites/default/files/publications/morris-socialvalueofpublicinformation.pdf
- Saved `theory_morris_shin_2002.pdf/.txt`; PDF includes JSTOR cover, printed 1521 is PDF page 2.
- Main evidence: pp.1524–27, eqs.(1)–(14): continuum coordination game; improper flat prior; public/private independent Gaussian signals. FOC a_i=(1−r)E_iθ+rE_i mean(a); solution a_i=[αy+β(1−r)x_i]/[α+β(1−r)]. Eq.(13), printed1526/PDF7, visually checked. Lemma1, p.1527, iterated average beliefs move toward public information.
- pp.1528–29, eqs.(17)–(20): specified normalized social welfare=−[α+β(1−r)²]/[α+β(1−r)]²; raising public precision can reduce welfare only in the stated parameter region (r>1/2 and α<(2r−1)(1−r)β). Not a universal theorem against disclosure.
- Empirics: none; examples and policy motivations, no asset-return backtest or parameter estimate for modern investors.

### Allen, Morris & Shin (2006)

- Citation: Franklin Allen, Stephen Morris and Hyun Song Shin, “Beauty Contests and Iterated Expectations in Asset Markets,” *Review of Financial Studies* 19(3),719–752. DOI10.1093/rfs/hhj036. Published article, advance access 2006-03-02.
- https://economics.mit.edu/sites/default/files/publications/morris-beautycontestsanditeratedexpectations.pdf
- `theory_allen_morris_shin_2006.pdf/.txt`. Printed719 = PDF1.
- pp.724–26: average expectations fail tower property even with no learning; normal example gives average E^k θ=(1−b^k)y+b^k θ, b=β/(α+β). Authors explicitly say hypothetical price rule there is not yet an equilibrium.
- pp.726–30: overlapping generations, CARA-normal beliefs, common conditional variances, independent zero-mean noisy supply. Equations(4)–(9) yield P_t=average E_t P_{t+1}−Var_t(P_{t+1})s_t/τ, and iterated beliefs plus risk/supply term. Printed729/PDF11 visually checked.
- Propositions1–3,pp.731–32 and AppendixA,pp.742–43: mean price places more weight on public prior and adjusts more slowly than mean first-order valuation; comparisons integrate over supply shocks. Infinite risk aversion makes price uninformative; risk neutrality/perfect private precision has a different revealing limit.
- AppendixB and Prop7,p.739: long-lived traders have hedging demand; horizon effects are model-dependent. No empirical estimates or actual trading experiment.

### Grossman & Stiglitz (1980)

- Citation: Sanford J. Grossman and Joseph E. Stiglitz, “On the Impossibility of Informationally Efficient Markets,” *American Economic Review*70(3),393–408.
- https://www.pims.math.ca/files/Grossman_Stiglitz1980.pdf ; stable publisher record https://www.jstor.org/stable/1805228
- `theory_grossman_stiglitz_1980.pdf/.txt`; printed393=PDF2.
- pp.393–98: costly signal θ for payoff u=θ+ε, CARA investors, normally distributed independent supply noise; equilibrium fraction informed endogenous, prices reveal noisy signal. Theorem1,p.397: price linear in θ−aσ_ε²(x−Ex)/λ. Theorem3,p.398: interior informed/uninformed expected utilities equal after information expense.
- Theorem4,pp.399–400: equilibrium information effects include endogenous entry; fixed-population and endogenous-population comparisons differ.
- Theorem5,p.401: no-noise nonexistence requires information sufficiently worthwhile, and the perfect-signal limit has its own assumptions. Do not state unconditional nonexistence for any costly information in every economy.
- pp.404–05: paper distinguishes information revelation from welfare, explicitly not proving social optimality. No return backtest or empirical universal alpha magnitude.

### Shleifer & Vishny (1997)

- Citation: Andrei Shleifer and Robert W. Vishny, “The Limits of Arbitrage,” *Journal of Finance*52(1),35–55. DOI10.1111/j.1540-6261.1997.tb03807.x.
- https://web.stanford.edu/~piazzesi/Reading/ShleiferVishny1997.pdf ; author's page https://shleifer.scholars.harvard.edu/publications/limits-arbitrage
- `theory_shleifer_vishny_1997.pdf/.txt`; printed35=PDF1.
- pp.38–43,eqs.(1)–(8): three dates, terminal convergence certain, noise demand and capital-constrained risk-neutral specialists. Outside capital depends on realized performance; linear form F2=F1−aD1(1−P2/P1). This is a stipulated funding relation motivated by agency, not fully derived general equilibrium contract.
- Propositions3–4,pp.45–46: fully invested arbitrageurs facing worsening mispricing liquidate shares when a>1; stable corner requires aF1<P1, yields dP2/dS<−1.
- pp.44–45: authors expressly do not claim PBA always worsens ex ante efficiency across alternative shock dynamics. pp.47–49: lockups mitigate but do not eliminate creditor/internal risk constraints; outsiders may restore liquidity if present.
- Numerical example p.44 is model illustration, not empirical validation. SectionIV discusses empirical implications and prior evidence; it is not a newly estimated strategy test.

## New deductions for the synthesis (not literature-novelty claims)

### 1. Disclosure resolution equals the fraction of a binary valuation disagreement monetized

This is an original extension of the supplied Astra6.2 permit example, not a theorem attributed to AMS. It connects the corpus's horizon problem to predictive signal geometry.

Assume terminal shareholder cash payoff X=L+ΔS, Δ>0, state S∈{0,1}; reference/market prior Q(S=1)=q∈(0,1); analyst prior P(S=1)=p. Both use identical conditional distributions of a public signal Y given S (for example, the analyst has independent private information whose effect is summarized by p). No time discount, risk premium, costs, market-power or funding shock. Entry price P0=E_Q X; exit price M(Y)=E_Q[X|Y]. These are explicit pricing assumptions, not a general asset-market equilibrium. All expectations of returns are subjective under P.

Let m_s=E_Q[M|S=s]. Since E_QM=E_QX=P0 and E_PM=pm_1+(1−p)m_0,

E_PM−P0=(p−q)(m_1−m_0).

Projection identity: Cov_Q(M,X)=Var_Q(M), because M=E_Q[X|Y]. Also Cov_Q(M,X)=Δ q(1−q)(m_1−m_0). Thus

E_PM−P0 = κ [E_PX−P0],  κ = Var_Q(E_Q[X|Y])/Var_Q(X),  0≤κ≤1.

This includes p=q (both edges zero, fraction defined by variances, not by dividing observed zero return). A fully revealing Y gives κ=1; uninformative Y gives κ=0. Under nested disclosure information sets, κ weakly increases by the conditional variance decomposition. The result concerns the expected price path under the analyst's prior, not a guaranteed gain or proof that p is better calibrated than q.

For binary signal with symmetric accuracy a, let d=Q(Y=+)=qa+(1−q)(1−a). Posterior q+=qa/d and q−=q(1−a)/(1−d). Then

κ=q(1−q)(2a−1)²/[d(1−d)]
 =q(1−q)(2a−1)²/[a(1−a)+q(1−q)(2a−1)²].

At q=.5, κ=(2a−1)². Astra6.2 a=.75 gives .25; for Δ=40,p=.65, subjective terminal edge6, exit edge1.50. At a=.9, κ=.64 and exit edge3.84; at a=.5, edge0. Formula valid for a∈[0,1] with positive signal event probabilities; an anti-informative label a<.5 can be inverted by Bayesian observers and still conveys information. Restrict illustrations to a≥.5 for intuition.

**Insight:** a potential catalyst should be evaluated for how much payoff uncertainty it resolves by the actual exit date. A large terminal disagreement may have little short-horizon value even under coherent Bayesian updating. This replaces an arbitrary convergence coefficient with a measurable model-specific disclosure coefficient.

**Boundary:** multi-state prior disagreements generally do not admit one scalar κ for every direction; posterior-price responses form an operator, so one event can reveal one earnings component and leave another unpriced. The binary scalar result must not be universalized.

### 2. Realization and funding survival must be evaluated jointly

Let A denote survival until planned exit, and L_exit the actual value realized if forced to close earlier. With all dollars expressed at a common horizon,

E_P[1_A M(Y)+1_(not A)L_exit]−P0.

Only if A is independent of (S,Y), premature exit is exactly P0 and the previous assumptions apply does this reduce to Pr(A) κ (E_PX−P0). When adverse signals cause redemptions, this factorization fails. A forecast evaluated solely at a scheduled event can therefore overstate implementable value even if its event prediction is excellent. The connection to SV is conceptual; their own model specifies performance-linked capital, not this particular survival formula.

### 3. The valuation-gap decomposition is invariant to its anchor

Change a coherent ex-distribution valuation from V_t to V_t+h_t. Gap changes from g_t to g_t+h_t. The business-value component increases by (E h_T−h_t)/P_t while the gap-closure component decreases by exactly the same amount. Total forecast return is invariant. Therefore allocation between “fundamental growth” and “recognition” cannot be uniquely learned from the accounting identity alone. It needs an independently specified valuation model and evidence about recognition. This proves formally Astra6's verbal caution, and identifies why Carbon's three wedges should not be treated as independent estimated alpha sources.

### 4. Activist/private value versus per-share public value

Simple new teaching formalization, no causal claim: if intervention increases total shareholder payoff by expected ΔW, activist owns fraction z, bears campaign expense K, and pays stake premium Π, its private expected incremental profit is zΔW−K−Π. Remaining holders get (1−z)ΔW without direct campaign expense, conditional on intervention occurring. If zΔW<K+Π, value-improving intervention may not be privately worthwhile. Timing matters: after announcement the entry price may already capitalize expected success. This places activism in the payoff-production layer and distinguishes its economic surplus from trading on another's announcement.

## Recommended teaching order

1. Define tradable shareholder payoff, horizon, information set, benchmark and costs.
2. Distinguish published consensus, analyst beliefs and price-consistent model scenarios; define KPI accuracy separately.
3. Derive return/gap identities and scenario probability/payoff decomposition.
4. Use binary disclosure example and new κ proposition to show how correct forecasting can fail at a chosen horizon.
5. Introduce action coordination as a separate mechanism, then the actual AMS supply/risk pricing recursion; do not pretend their assumptions coincide.
6. Derive elementary mean–variance market clearing and interpret positioning/flows as conditional demand mechanisms.
7. Add funding survival, cash delivery and activism; present empirical evidence as tests of specific links rather than pooled proof of one universal alpha theory.

## Bibliographic / access cautions for final survey

No local source needs exclusion. No access gap for these four primary article bodies. Separate online MS appendix was not retrieved and is unnecessary for retained results. Other books/practitioner claims in local references were not fully reviewed by this agent. Do not report their bibliographies as if all entries were fully reviewed. Modern claims about passive competition, de la O–Myers, anomaly announcement concentration, activism productivity, Coastcast, Schafhäutle–Veenman and higher-order-belief survey skill require other agent/parent primary verification or an explicit secondary-evidence label.

### Exact arithmetic spot-check of deduction 1

Python standard-library Fraction calculations verified the proposition without floating-point error for (i) q=1/2,p=13/20, binary symmetric 75% signal: κ=1/4 and E_P[Q(S=1|Y)]−q=3/80; and (ii) q=3/10,p=7/10, three signal values with conditional probabilities P(Y|S=0)=(1/2,1/3,1/6), P(Y|S=1)=(1/6,1/3,1/2): κ=7/48 and expected posterior increase=7/120. These are illustrative algebra checks, not simulations or empirical validation.
