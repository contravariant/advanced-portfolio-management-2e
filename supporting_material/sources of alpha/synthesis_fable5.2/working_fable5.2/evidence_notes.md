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
