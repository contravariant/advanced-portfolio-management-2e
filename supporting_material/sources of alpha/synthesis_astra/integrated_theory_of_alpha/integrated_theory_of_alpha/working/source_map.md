# Source map and synthesis decisions

## Corpus

Both requested manuscripts were read in full, with their bibliographies and relevant source checking code. Neither manuscript is excluded. Original bytes are recorded in `provenance.json`; originals are not modified. Detailed source audits are in the adjacent files. The chapter omits source-document discussion to remain self-contained.

1. `synthesis_carbon/theory_of_alpha_carbon.tex`: conceptual body and Appendices A–E.
2. `synthesis_carbon/theory_of_alpha_fable5.2/theory_of_alpha_claude.tex`: all four sections, assumptions, proofs, evidence tables, bibliography.

## Dependency map

| New location | Source contribution | Treatment |
|---|---|---|
| Chapter 2 and Appendix A.1 | Carbon executable benchmark and decision clock; Claude alpha definition | Dollar payoff definition first, costs attached to decisions; log-return analysis explicitly separate. |
| Chapter 3.1 / Appendix A.2 | Claude clearing and two-source proposition; Carbon finite capacity | Exact demand-clearing algebra; subjective disagreements distinguished from objectively profitable strategies. |
| Appendix A.2 | Claude finite-terminal price derivation | Exact finite coefficient retained; both entry and exit must be far from terminal before stationary approximation. |
| Chapter 3.1 / Appendix A.3 | Carbon Clearing-DCF recursion | Taylor remainder explicit; no unsupported convexity add-on or exact duration–coordination equivalence. Primary AMS theory provides the boundary. |
| Chapter 3.2 / Appendix B | Claude anatomy and forecast-quality theorems | Independent Gaussian specialization; does not itself model heterogeneous-belief beauty contests. |
| Chapter 3.3 / Appendix C.1 | Claude reliability, coverage, raw gap and partial pressure observation | Information restriction explicit, posterior pressure error distinguished from classical measurement error. |
| Chapter 3.3 / Appendix C.2 | Deduction in this synthesis | Exact increase in explained variance from separating pressure, including equality when payoff coefficients coincide. Not claimed historically novel. |
| Chapter 3.4 / Appendix D.1 | Carbon projection identity, whisper counterexample and plug-in decomposition; Claude loading estimator | Loading distinguished from generic information share. No proprietary-data inference or unsupported significance claim. |
| Chapter 3.5 / Appendix D.2 | Shared permit example | Full binary proof; common likelihoods and posterior pricing stated. |
| Chapter 3.6 / Appendix E | Claude conditional portfolio/overlay geometry and exact budget ceiling; Carbon research-budget approximation | Conditional optimum separated from expected squared optimum and realized strategy ratio. Approximation reconciled explicitly. |
| Appendix E.3 | Quadratic decision reconstruction | Nested-information value ties new composition result to a decision; proportional costs and heteroskedasticity qualified. |
| Chapter 3.5 / Appendix F | Carbon payout/survival and local crowding model | Repurchase balance sheet and funding independence explicit; slope assumptions not inferred from quantity ratios; no universal cost/decay ranking. |
| Chapter 4 | Both sources' numerical examples and selected literature | New deterministic arithmetic checks only. Primary evidence narrowed to two empirical studies and two theoretical mechanisms. |

## Notation translation

| Concept | Carbon | Claude | Integrated |
|---|---|---|---|
| Resale fraction in log linearization | rho | not used | rho |
| Recognition share | catalyst beta / binary example | varrho_h | r_h |
| Flow persistence | phi_u | phi | phi |
| Payoff belief | terminal v / market consensus | m_t | m_t |
| Required log return | m^F | not used | b_t |
| Dollar pressure coefficient | not identical to return lambda | lambda | lambda |
| Log-return demand coefficient | lambda | not used | lambda_r |
| Dollar horizon abnormal payoff | not primary unit | R_t,h | Y_t,h |
| Raw gap | valuation upside / disagreement | G_t | G |
| Forecasted fundamental variance share | precision share | kappa | k_1 |
| Analyst reliability | s_A | beta | beta |
| Research / error / pressure variances | several sigmas | sigma_Q², sigma_a², sigma_Psi² | q, b, p in Appendix C |

## Boundaries and omissions

Neither complete source is excluded. Topics omitted from the self-contained chapter are details rather than excluded corpus papers: large literature catalogues, proprietary correlations without data, unsupported universal LLM-contamination magnitudes, a static coordination-game substitution for price equilibrium, unproved second-order equilibrium corrections, specialized distillation/trading-control machinery, and claims of empirically identified nonlinear supply slopes. Their relevant mechanisms are retained at the level supported by the derivations.

The four cited primary publications were checked in full-text context for the claims used. No access gap affects a retained central claim. This is not an independent replication of their data, a historical-priority claim, or a validation of the integrated model. Detailed page/table/version evidence is in `primary_evidence.md`.
