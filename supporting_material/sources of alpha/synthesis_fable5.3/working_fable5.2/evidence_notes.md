# Working evidence notes (not part of the paper)

Survey: "Fundamental Alpha as a Chain of Transfers"
(root `fundamental_alpha_chain_of_transfers.tex`, five section files, `corpus.tex`, `references.bib`).
Date of work: 2026-11-26.

## Macro file
- Source used: `sources of alpha/kpi-alpha-synthesis-source/newcommands.tex` (21,669 bytes),
  SHA-256 `59d7b59ae92a18a5d12e1eedf2092b221bd9cbb7873394148a1026426c5c076d`.
- Copied unchanged into the project. Local macros are defined in the preamble of the root file.
- From it the survey uses `\E`, `\Var`, `\Cov`, `\corr` (prints "cor"), `\MSE`, `\half`, `\eps`, `\bh`,
  `\bOmega`, `\transpose` and the theorem-like environments.

## Corpus and roles (labels as in the paper)
| Label | File | Role | Anchors used |
|---|---|---|---|
| A6 | astra6/Astra6_alpha.tex | definition of forecast net alpha; valuation-gap identity; cautions | eq (1) alpha; (2) reverse valuation; (3) Campbell; (4) LIE fails; (5) gap identity; (6) exponential closure; $80/$100 example |
| A6.2 | astra6.2/astra6.2_alpha.tex | examples; one-period clearing price; odds/payoff split | "What counts as alpha"; "What the price already pays for" (retailer); "The next buyer" (permit); "Who holds the shares" (GP = ...); "How value reaches the shareholder" |
| F1 | fable2/sources_of_alpha.tex | earlier draft of F2 | unit mass of identical investors, equal-weighted average expectation, lambda = gamma sigma^2 |
| F2 | fable2v2/sources_of_alpha.tex | multi-period pricing identity; models per source | "One identity, three terms"; "Non-consensus and right" (m = v + e; kappa, IC, kappa_rho, diversity, budget); "The beauty contest" (mu^k, beta with tau_0, odds/reaction with omega_s); "Positioning" (amplification with Delta, c, h; "is not fixed"; "a premium in normal times that is repaid in stress"); "Flows" (Lambda, M); "How the gap closes" ((q+theta) delta/(1-delta), growth g); "Changing the payoff"; "How the sources combine" (horizon n) |
| CH | carbon_high/sources_of_alpha.tex | literature map; fundamental law; Morris-Shin; reflexivity; fragility; inelastic markets; master identity | §2 fundamental law (IC 0.15-0.25 printed); §3 Campbell-Shiller, Delta, lambda in [-1,1], kappa_h; §4 MS game (payoff as two squared distances; "governs short-term resale prices"; P as the average action; $120/$80), AMS chain, wedge, reflexivity; §5 Stein, fragility G; §6 inelastic equation, KY 81% (with "orthogonal to characteristics"), square-root law with constant Y, Haddad; §7 master identity, archetypes; dossier |
| KS | kpi-alpha-synthesis-source/kpi-alpha-synthesis.tex | transfer identity; whisper model; Swordfish moments | §2.2 identity; §2.3 Anderson; §2.4 score geometry (v_D = 0.834, c_D = -0.745, X = O + D); §3.1 bound; §3.3 teacher (T = h(O)); §3.4 two-variable regression; §4.1 reported table; §4.2 KPI rows; §4.3 four diagnostics (X = O + D, e_j forecast error); §4.4 protocol |
| KP | kpi-alpha-synthesis-source/forecast-protocol-focus.tex | transfer ratio; graded literature; protocol | §1 tau, IV reading, Table 1; §2 three routes and evidence (JKS, Christensen, "loose" comparison of R^2); §3 priorities (MOS identity, layers, conjecture on the habitual beat, composition, memorization, sample size with 2,500 events per quarter); §4 specification; §5 experiments; §6 limits |

Not available: Anderson's note and the Swordfish team note (known only through KS/KP).

Provenance: F1 and F2 were drafted by the system that prepared the survey. The two essays the user
uploaded before F2 was written are byte-identical to A6 and A6.2 (sizes 24,983 and 26,883), so F2 was
revised after its drafter had read them. CH, KS and KP were first read for the survey.

## Source results vs reconstructions vs own deductions (revised draft)
- Source results: pricing equation and iterated price (F2); gap identity (A6); master identity as posited (CH);
  kappa, IC = sqrt(kappa), kappa_rho, diversity bound, budget (F2); transfer identity, Anderson cancellation (KS);
  tau and its IV reading, three clocks (KP); mu^k example (F2 after Allen-Morris-Shin; the k-fold formula is
  the lemma of Morris-Shin 2002, §I.D); Prop. 3.5, the geometric series and the weights (Morris-Shin 2002, §I.D,
  with uniqueness); odds/reaction split (A6.2, F2); realization formula (F2); amplification (F2); fragility
  (CH after Greenwood-Thesmar); horizon variance (F2); fundamental law (CH, F2); ex post TC relation
  (Clarke-de Silva-Thorley 2002).
- Own deductions: Prop 3.1 and Cor 3.1 (position identity); index-announcement example; Remark on Campbell
  under three operators; CH's skill = kappa; sign of kappa_rho - kappa; Prop 3.3 (three forecasters;
  gamma_N = tau a^2 for calibrated forecasts; = kappa only when m is known); sufficiency remark; range of tau;
  "the clocks in the identity"; identification remark; Prop 3.4 (recognition share = market R^2), its failure
  example and the time profiles; closed form of the wedge; resale reading of the Morris-Shin weight and its
  limits; Prop 3.6; Prop 3.7; mean shift under one-sided amplification; q_impl reading of the two manager
  studies; Prop 3.8 (cube law) and breadth scaling; Prop 3.9 (chain law), eq. (31), Example 3.3, Remark 3.5;
  the practitioner's list re-read; information-theoretic remark (first order only); illustrative implications
  of the Swordfish moments, stated in correlations (corr(X,N), the bound on omega from corr(X,W) <= 1, the
  family of correlations after the whisper is removed) and, separately, the loadings from KS's v_D and c_D.

## Literature checks
Re-checked for the survey against publishers' abstracts or text (Crossref-deposited abstracts unless noted):
- Engelberg-McLean-Pontiff (2018, JF): six times / 50% higher; working-paper figures are 7 and 2 (as in CH).
- De la O-Myers (2021, JF): at least 93% (PD) and 63% (PE), S&P 500.
- Greenwood-Sammon (2025, JF): 7.4% to "less than 1%". Working paper of March 2024 (Harvard DASH), Table 1,
  additions in the 2010s: announcement 1.02%, effective date 0.26%, total 0.83%.
- McLean-Pontiff (2016): 26% / 58%. Cohen-Frazzini (2008): more than 150 bp a month.
- Mitchell-Pulvino-Stafford (2002): 82 cases, 30%. von Beschwitz-Lunghi-Schmidt (2022): about one third; more
  after negative returns and under funding constraints. Brav et al. (2008): two thirds, about 7%, no reversal.
- Bordalo et al. (2019): direction only in the abstract. Haddad-Huebner-Loualiche (2025): 11%.
- Wardlaw (2020): mechanical relation; corrected measure gives a negligible decline and no reversal.
- Gabaix-Koijen (NBER w28967 abstract): about $5 per $1 for the aggregate market.
- Brown-Howard-Lundblad (2022, RFS): sizable difference in average returns between high and low crowdedness
  portfolios, variation distinct from traditional risk factors; larger drawdowns in industry distress.
- Lou-Polk (2022, RFS): low comomentum, stabilizing/underreaction; high comomentum, momentum returns revert.
  Reported by F2 and by CH (l.313, l.656).
- Clarke-de Silva-Thorley (2002, FAJ; abstract via RePEc): TC defined; ex post, signals account for TC^2 of the
  variation in realized performance.
- Akepanidtaworn et al. (2023), Baker et al. (2010), Schmidt-Engelbertz and Vasudevan (2025), Schafhautle-Veenman
  (2024): abstracts.
- Koijen-Yogo (2019): variance decomposition read in a working-paper version (shares 2.1, characteristics 9.7,
  dividend yield 0.4, AUM 2.3, coefficients 4.7, latent demand 23.3 + 57.5).
- Morris-Shin (2002, AER): Sections I.D and I.E in a scanned copy of the article (series for the equilibrium
  action, lemma on k-fold average expectations, uniqueness, island-economy interpretation).
- "Who Is On the Other Side?" 2019: copy dated 12 February 2019, BlueMountain Investment Research imprint.
- Crossref: Asness (2024), Goldstein-Ozdenoren-Yuan (2013), VanderWeele (2013) page ranges.

Checked when F2 was drafted and not again (a source's check on itself): Bordalo et al.'s two figures;
stock-level multipliers in Gabaix-Koijen; Barber et al.; Berk-van Binsbergen; Anton-Cohen-Polk.

Not checked (as reported by the sources): Vuolteenaho (2002); Coval-Stafford; Lou (2012); Greenwood-Thesmar;
Dessaint et al.; Hartzmark-Solomon; Fama-French (2010); all KP-graded items other than the
Schafhautle-Veenman abstract.

## Quotation audit
`quote_audit.py` lists every quotation in the survey and whether its words occur in a corpus document.
All quotations attributed to a corpus document are found there. (During revision the quotation
"the market-clearing price" was wrongly taken to be absent from CH and removed; CH l.243 has it, the
second referee caught the error, and the quotation was restored.)

## Numerical checks
`verify.py` (seed 20261126) and its output `checks_output.txt`; CHECK 11 covers the revision.

## Revision of 27 November 2026: the fundamental law of active management

Prompted by the note "IC, TC and All That" (G. A. Paleologo, unpublished, undated), supplied by
the reader as a correction to the first version, which had taken IR ≈ TC·IC·√BR from [CH] and
[F2] as the bridge between a forecast and a book. The reader asked that theory based on the law
be removed or heavily qualified, after analysis from first principles and not by blanket removal.

### What was read
- `transfercoefficient.tex` (long draft): probability refresher; the law derived as
  SR ≈ cor(α̂/σ, r/σ)√N with its assumptions listed (independent residual returns, known
  volatilities, positions proportional to α̂/σ²); SR = TC(α,w)·IC_opt·√N with
  TC(α,w) = cor(α_i/σ_i, w_iσ_i) measured against the TRUE α, and the statement that the form
  with α̂ does not hold when forecasts are inaccurate; side constraints can raise the Sharpe ratio
  when inputs are inaccurate (example: Σ w_i² ≤ L with inaccurate volatilities); paired inference
  on the two strategies' Sharpe ratios (Jobson–Korkie, bootstrap); three-correlation geometry,
  sharp bounds, the partial correlation as the one free parameter, concentration at the product in
  high dimension; LKJ law, the product as its mean for every η, uniform case; worked table.
- `intermediatevariable_transfercoefficient.tex` (short draft): the refresher with the
  sequential-regression (Frisch–Waugh–Lovell) reading; KPIs as intermediate variables with the
  ASSUMPTION that the partial correlation of return and forecast given the KPI is zero;
  TC_xy = ρ_xz/ρ_yz ≤ 1 when y is the true expected return; TC_xy > 1 possible otherwise, iff
  ρ_{xz·y} > (1 − ρ_xy)ρ_yz / r.
- `correlation-transitivity-note.tex`: the refresher and the LKJ section as a separate note.
- `Oai.tex`: solutions to exercises on hitting times and drawdowns of an arithmetic diffusion.
  Outside the subject; not used.

### The analysis, in three statements (Section 3.6)
Conditional on the information 𝓘 on which positions are set, with α the conditional mean of
residual returns given 𝓘 and Σ their covariance:
1. IR(w) = cor(w, w*)·IR*, with w* = Σ⁻¹α and IR* = √(α′Σ⁻¹α). Exact. [Prop. 3.8(a); for
   uncorrelated bets it is the note's TC(α,w)·SR_opt.]
2. For any other book ŵ: IR(w) = TC·IR(ŵ) + √(1−TC²)·IR(d), TC = cor(w, ŵ), d the part of w
   uncorrelated with ŵ (the overlay); IR(d)² ≤ IR*² − IR(ŵ)². Exact. [Prop. 3.8(b); the note's
   three-correlation identity for (held, paper, optimal) books, written in ratios.] The law is
   this without the second term: it assumes that the overlay has no expected return. That holds
   when the paper book is the optimal one (complete forecasts, α̂ ∝ α, and a correct risk model)
   and, on average, when the overlay is unrelated to what the paper book misses. "Complete" is not
   "accurate": a noisy forecast that is the conditional expectation given what the positions use
   is complete (CHECK 17: held 0.429, law 0.428). It fails when limits bind where a forecast is
   miscalibrated (0.399 against 0.463), when the book uses information the forecast lacks (0.582
   against 0.416), or when the risk model is wrong.
3. IR(ŵ) = √J·IC̄ needs uncorrelated bets, known variances, positions netting to zero in units of
   risk, large J, small alphas, and a coefficient that does not vary across periods; with a
   coefficient of standard deviation σ_IC across periods the ratio per period is about
   IC̄/√(1/J + σ_IC²) (this survey's derivation, consistent with Qian–Hua and Ding–Martin;
   CHECK 15).

### What became of each passage that used the law
| Passage (first version) | Analysis | Disposition |
|---|---|---|
| §2.1 "the bridge between them is the fundamental law" | Not an identity; a special case of Prop. 3.8 | Reported as [CH]'s statement (and, without TC, [F2]'s); not used as a premise |
| §3.2 IR 1 on 100 bets needs IC 0.1; [CH]'s 15–36 decisions | Correct for IR* under independence and holding to payoff | Kept as attainable ratios: the shares are the least that will do |
| §3.2 budget: IR² ≈ K/(τ_m + K/J), "0.218 to 0.224" | The first-order sum Σκ_n rises slightly with J; the exact mean of IR*² is Σκ_n/(1−κ_n) = K/τ_m for every split | [F2]'s display kept as an identity for Σκ_n; exact statement added: breadth does not multiply a fixed budget at all (CHECK 17) |
| §3.6 identity with q_impl for (position, ideal position, return) | It was the note's identity with the forecast as conditioning variable | Replaced by Prop. 3.8 and its discussion |
| §3.6 reading of the two studies of exits | A sale's overlay is short the positions sold, hedged with the book; its expected return is minus their alpha relative to the book | Rewritten; [CH]'s "reducing TC" reading confronted |
| §3.6 capacity: "risk-limited regime of the fundamental law" | Needs only that the attainable ratio does not depend on J | Reworded |
| §3.7 IR² ≈ TC²·Σκϱν ("schematically") | The exact factor is TC* = cor(w, w*), not the measured TC | Replaced by eq. (32) |
| Figure 2, Table 6 last link | Same | TC*² in place of TC²; row rewritten |
| Example 3.3 ratios 0.77 and 0.30 | Correct as IR* for thirty independent views | Kept, labelled attainable; the KPI case condensed to one sentence |
| Remark on horizon: maximize κϱν/h | Correct for IR* with views independent across names and periods | Kept, condition stated |
| Information-theoretic remark (½IR² nats) | Correct for IR*; optional | Cut for space |
| Table 7 "Is an IC of 0.02 a success?"; §4.2 scale checks | IC√BR is the ratio of a paper book under independence and a constant coefficient; a ceiling when the coefficient varies | Kept as the survey's own conversions with the conditions; "the sources answer them with the law" was wrong and is corrected |
| Table 10 "Required skill" | Audit of [CH]'s arithmetic | Kept; "within the arithmetic of (3)" |

### Also new in this revision
- §2.5 "What the legs leave open": the feasible range is [KS, §2.2]'s; the note adds a
  distribution on it (the product is the mean; the spread is more than twice the product for the
  reported legs), the concentration remark, the assumption q = 0 for a KPI, and the ratio r/b as a
  transfer coefficient. τ = (r/b)/a.
- Remark 3.3: the note's assumption holds for the innovation N, and for the surprise S only if
  nothing is priced or the loadings on W and N are equal (q = 0 ⟺ τ = 1 ⟺ γ_W = γ_N when ω > 0).
  The note's example of a KPI variable, EPS less analyst consensus, is S.
- Remark 3.4: r_2 > b iff κ > 1 − ω.
- §4.2: the reported q = −0.217 is about twenty standard errors from zero on 8,692 independent
  events (six if a tenth are independent): structure, not slack in a bound.
- Written, reviewed and then left out to keep within 50 pages: a remark on what the product rule
  buys and costs (standard errors of the direct and the product estimator of a correlation from
  thirty views, 0.186 against 0.079; a partial correlation of 0.02 shifts the coefficient by a
  third and needs about 10,000 views to detect). One sentence after eq. (32) keeps its conclusion;
  the computation is in CHECK 16.

### Literature checks made for this revision
- Clarke, de Silva and Thorley (2002), FAJ 58(5), 48–66: abstract (CFA Institute; RePEc) confirms
  ex ante and ex post correlation relationships and the transfer coefficient as a scaling factor.
  Publisher's summary page: "only a fraction (the transfer coefficient squared) of the variation in
  realized performance" is attributable to the signal; 9% against 91% at TC = 0.3; practical values
  of TC from 0.3 to 0.8. The statement that the law is derived with the forecasts in the place of
  the expected returns rests on the CFA Institute technical appendix to the curriculum reading
  "Analysis of Active Portfolio Management" (E(R_A) = μ'w with μ "forecasted active returns", IC
  "investor-specified", breadth defined as the sum of the elements of the inverse correlation
  matrix) and on a trade-press description of TC as the correlation between weights and "the
  manager's best estimates"; the article's own derivation was not read. The referee's memory of
  the article agrees.
- Qian and Hua (2004), "Active Risk and Information Ratio", Journal of Investment Management 2(3):
  journal page and a copy on the first author's firm's site. IR = mean(IC)/std(IC); "strategy risk"
  is the standard deviation of IC over time. Page range omitted in the bibliography (the copy is
  paginated 1–15; the referee recalls 20–34).
- Ding and Martin (2017), Journal of Empirical Finance 43, 91–114, DOI 10.1016/j.jempfin.2017.05.005:
  abstract (RePEc); working-paper abstract states that the optimal portfolio's IR rises with the mean
  of IC and with N and falls with the volatility of IC.
- Not cited in the final text: Jagannathan and Ma (2003), Joe (2006), Lewandowski, Kurowicka and
  Joe (2009), Memmel (2003). The uniform-case statement of §2.5 is attributed to the note and was
  checked by rejection sampling (CHECK 16).

### Slips noticed in the note (none is used in the survey)
- Long draft, "When returns forecasts are inaccurate, then the formula does not hold": too strong.
  The form with hats holds on average for a calibrated forecast however noisy; it fails when the
  book's departures are related to the forecast's errors (CHECK 17).
- Long draft, last section: the general identity is written with the true alpha as the
  conditioning variable; for that triple the residual term is sampling noise with mean zero. The
  structural residual arises with the forecast in that place.
- All three files: E[(ρ_xz − ρ₁ρ₂)²] = r·E[cos² θ̂] should have r².
- Both drafts: TC := IC_y/IC_x = ρ_xz/ρ_yz; the first ratio is inverted.
- Long draft: the Jobson–Korkie variance lacks the factor ½ on the three terms in the ratios
  (Memmel's correction); `notes_checks.py` confirms by simulation.
- Long draft: the transfer coefficient is credited to the 2006 paper on minimum-variance
  portfolios; it was introduced in Clarke, de Silva and Thorley (2002).
- `Oai.tex` (not used): the hitting-time distribution has the two normal arguments exchanged; its
  own limit check gives 1 instead of exp(−2μ(a−b)/σ²) (`notes_checks.py`).
