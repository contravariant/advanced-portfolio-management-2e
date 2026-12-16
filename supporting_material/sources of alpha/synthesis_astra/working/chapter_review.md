# Independent review: A Theory of Investable Alpha

Reviewed 26 November 2026. Scope: `theory_of_alpha.tex`, all of `chapter/body.tex`, all of `chapter/technical_appendix.tex`, `chapter_references.bib`, and the corresponding extracted PDF text. Applied the quant-memo-writer and quant-concept-explainer standards. This is a scholarly and conceptual review, not a second literature survey or a visual-layout audit. I checked the two empirical summaries against the retained full source texts and inspected the existing publication-version record. Only this review file was edited.

## Readiness judgment

**Ready after two localized precision corrections. No structural rewrite is needed.** The chapter now has a recognizable argument rather than a sequence of literature summaries. The conceptual body is about 2,800 source words, contains no displayed equations, and uses two short numerical examples for different purposes. Its length is proportionate to the request for a succinct, self-contained theory. The old survey’s four-section/page requirements should not be reapplied.

The chapter’s claim can be stated in one sentence: **An investment advantage produces net alpha only if the available entry price, route to realization, and investor’s constraints allow an expected payoff above the chosen benchmark after costs.** Each section is a necessary qualification of that claim: price → useful incremental information → attainable realization → market counterparties → investor survival and execution → decision value. The final section uses the earlier distinctions to explain what research and evaluation should measure. No original-document commentary or source-inventory digression remains.

## Findings

### P2 — Name the actual predictor in the crowdsourcing evidence

**Location:** `chapter/body.tex:25`.

“Crowdsourced forecasts … without a significant incremental association with announcement returns” is too broad for the cited result. Schafhäutle–Veenman separately find that realized earnings/revenue surprises measured against crowd forecasts incrementally explain announcement returns. Their null announcement-return prediction finding concerns the **pre-announcement difference between the crowd forecast and the analyst forecast**, which predicts the sign of the analyst-consensus surprise. Blurring these objects weakens precisely the ex-ante prediction/ex-post explanation distinction this section teaches.

**Action:** Replace the first two sentences with something like: “This distinction has an empirical counterpart. In a sample concentrated in large firms, the pre-announcement difference between crowdsourced and analyst forecasts predicted whether earnings would beat analyst consensus, but did not significantly predict announcement returns [citation].” Keep the following qualification that this does not make earnings research useless. A second sentence acknowledging the paper’s explanatory-return finding is optional, not necessary for this short chapter.

**Source support:** `working/sources/forecast_schafhautle_veenman_2024.txt:149–157` states the pre-announcement forecast-difference result; `:875–935` describes the incremental explanatory power of the realized crowd-based surprise measures. These are different empirical objects, not contradictory results.

### P2 — Restrict the catalyst conclusion to the informational mechanism just modeled

**Location:** `chapter/body.tex:43`, especially “A catalyst is valuable to the extent that it resolves payoff uncertainty by the chosen exit.”

The binary example proves a result about public information transmitted to posterior-mean prices under common signal likelihoods. The unqualified sentence turns this into a universal criterion for catalysts. A corporate action can change the payoff, and removal of a financing or mandate constraint can change buyers’ capacity without resolving fundamental uncertainty. The chapter itself correctly discusses those mechanisms in the following paragraphs and sections. The broad sentence therefore creates an avoidable internal inconsistency.

**Action:** Say “For an informational catalyst, the relevant question is how much of the valuation disagreement its revelation resolves by the chosen exit,” or simply “In this example, the catalyst realizes only the part of the valuation disagreement that its information resolves.” Keep the scheduled-event and noisy-confirmation sentences. No new model is needed.

### P3 — Make the forecast heading match the chapter’s scope

**Location:** `chapter/body.tex:19`.

“A good forecast must contain useful news” reads as a universal requirement, while the chapter allows liquidity provision, financing capacity, and intervention to generate an advantage without a novel business forecast. It also allows a good business forecast to be noninvestable. The section’s actual claim is narrower and stronger.

**Action:** Consider “Forecasting the business is not forecasting the return” or “An accurate forecast need not contain useful news.” This is an optional heading improvement, not a substantive blocker after the body qualifications.

## Mathematical and assumption audit

I found no material error in the appendix’s stated central results.

- **Payoff accounting (`technical_appendix.tex:7–29`):** The holding return and net benchmark-relative alpha are consistently separated; the valuation-gap identity retains value growth/distributions. The zero-carry specialization is explicitly conditional. Pricing-measure valuation is not silently substituted for a physical expectation.
- **Market clearing (`:33–71`):** The unrestricted quadratic demand, risk-capacity weights, residual-supply premium, and supply derivative `1/(A+s)` follow directly. Units are made explicit, the group’s demand is in shares, and the premium is not asserted to equal generic factor alpha. The impact covariance sign is correct for selling concentrated in high-impact states.
- **Higher-order beliefs (`:73` and body `:35–37`):** The text correctly distinguishes an average across investors from a single nested conditional expectation. The claim is modest and consistent with Allen–Morris–Shin; it does not assert that the toy one-period clearing equation alone proves the full dynamic result.
- **Probability versus payoff disagreement (`:77–83`):** The decomposition is an exact addition/subtraction identity, with no claim that one price identifies the ingredients.
- **Binary catalyst (`:87–128`):** Shared signal likelihoods, reference posterior-mean prices, and absence of risk/carry/cost effects are all explicit. The covariance proof and total-variance bound are correct. With reference prior 0.5 and symmetric accuracy 0.75, posterior prices are 110/90; the analyst’s favorable-signal probability is 0.575; expected exit price is 101.50; capture is 0.25 of the six-dollar terminal disagreement. The Gaussian counterpart is also correct under its stated model.
- **Forecast transfer (`:132–170`):** The correlation identity is a projection identity, with the degenerate residual case handled. The independent priced-component/news construction gives exact covariance cancellation and zero conditional-mean predictability from the forecast alone. Post-print explanatory content is properly distinguished from attainable post-execution returns.
- **Funding (`:174–190`):** The competing-hazard integral gives `d nu/(nu+h+r_d)`. The text correctly limits this to the specified convergence payoff and separately writes the joint stopping-state payoff needed for total profit. Dependence is not ignored in the general discussion.
- **Decision value (`:194–220`):** The nested-information orthogonality argument, constant-penalty information-value identity, proportional-cost threshold, and vector extension are correct. The fixed opportunity, probability model, feasible action set, and cost/estimation limitations prevent an unwarranted universal guarantee that new data earn money.

## Attribution and scholarly proportion

Grossman–Stiglitz and Shleifer–Vishny are used for their appropriate mechanisms, with the illustrative formulas identified as models rather than attributed theorems. The Sammon–Shim paragraph preserves the horizon and asymmetric-supply qualifications supported by the retained 2024 text; the bibliography explicitly distinguishes the version read from subsequent publication. The Allen–Morris–Shin statement is limited to the lesson about short-horizon resale and heterogeneous learning. Apart from the forecast-predictor wording identified above, the source summaries are appropriately modest. Five references are sufficient for this conceptual chapter; expanding the bibliography or reinstating the survey’s empirical detail would weaken the requested focus.

## Body–appendix alignment and omissions

Every explicit appendix promise is met: the body’s cancellation, market-clearing, catalyst-capture, funding-survival, and incremental-information claims all have the relevant formal support. The valuation-accounting subsection usefully supports the whole chapter even without an explicit main-body reference. The appendix’s ordering differs slightly from the body but labels make navigation unambiguous.

The chapter is self-contained at the intended graduate/practitioner level. It defines alpha’s benchmark/horizon/cost dependence, explains why counterparties can trade rationally, distinguishes forecasts of ultimate outcomes from attainable exit prices, and brings portfolio redundancy, costs, and funding into the objective. There is no need to restore coordination-game algebra, Brier-score identities, forecast-transfer ratios, individual paper coefficients, broad research-protocol lists, or the old document inventory. Those are not necessary antecedents of the retained argument.

The Gaussian counterpart is the least necessary remaining technical sentence because the binary example already establishes partial revelation. It is short and sound; deleting it would be an optional tightening, not a required correction. Similarly, reminders about timestamps recur in Sections 2, 5, and 6, but perform distinct jobs: information availability, executable entry, and evaluation design. They do not constitute material repetition.

## Recommended completion

Apply the two P2 wording corrections and, if desired, the forecast-heading refinement. Rebuild and check the final references. Preserve the present argument and compact appendix; do not broaden the chapter in response to this review.


## Focused final recheck and disposition — 26 November 2026

Re-read the revised source passages and inspected their rendered text in the rebuilt PDF. Both P2 findings are resolved:

- `chapter/body.tex:25` now names the **pre-announcement difference between crowdsourced and analyst forecasts**. The null finding is consequently attached to the correct predictive object and no longer conflates it with realized-surprise explanatory results.
- `chapter/body.tex:43` explicitly grounds the uncertainty-resolution claim in the binary example and acknowledges belief coordination and changes in investors’ capacity outside that setting. The main narrative and the appendix assumptions now align.

The optional P3 heading issue is also resolved by “Accuracy and the market’s expectation.” The compact replacement at `body.tex:31` preserves the distinction between business accuracy and tradable predictability, including timing and the cancellation reference. Shortening `body.tex:85` retains the essential out-of-sample, attainable-return, and information-chronology requirements without restoring a procedural digression.

The removal of the unused Gaussian-catalyst aside improves focus without creating an omission. The appendix now explicitly assumes the relevant finite conditional expectations and defines the square-integrable vector return, conditional mean, and symmetric positive-definite penalty matrix before its vector decision-value formula. These refinements are mathematically appropriate and do not alter the validated central derivations.

**Final content judgment: ready. No outstanding scholarly, conceptual, mathematical, or body–appendix alignment finding remains from this review.** No further substantive revision is recommended. Full visual and final pagination inspection remains with the parent reviewer, as assigned.


### Final artifact confirmation

Verified `build_chapter/theory_of_alpha.pdf`, creation timestamp **26 November 2026, 15:30:42 EST**: **11 pages**, with the formula-free conceptual body on pages **1–5** and the technical appendix beginning on page **6**. The final PDF contains the corrected empirical predictor, revised catalyst scope and heading, compact Section 2 ending, and appendix refinements. It contains no unresolved `??` reference markers and no removed Gaussian aside.

The final three-sentence closing paragraph preserves the investor/price/horizon thesis and its consequence—reassessment as competition, public learning, and portfolio needs change—without introducing a new claim or losing an essential step. This final artifact retains the **ready** content judgment above. No outstanding content finding remains.
