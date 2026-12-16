# Practitioner and source-fidelity review

Reviewed 2026-11-25. Read the complete current `chapter_losses_wiley.tex`, the complete supplied `optimal_drawdown_policy_fundamental_pms.tex` (active text and commented drafts), the original Chapter 11 backup, and the relevant appendix results. This is a source/content review; PDF/build verification is separate.

## Explicit argument structure

The revised “Why Agree on a Rule Before the Losses Arrive?” section preserves the source’s structure and prominence, rather than relying on concepts distributed elsewhere:

- Both stakeholder perspectives appear together: the PM can be right but run out of capital or patience; the firm owes obligations to other managers and investors.
- Both numbered distinctions remain: volatility targeting controls fluctuation size over a period, while drawdown policy responds to cumulative losses along the realized path; a volatility target alone does not bound those losses. Practical gaps and execution limits qualify the protection without burying the argument.

| Source item, in source order | Assessment |
|---|---|
| PM 1: contract with your calmer self | Preserves impaired judgment, sunk costs, CIO negotiation, prior agreement, and compensation incentives to gamble for resurrection. |
| PM 2: an existing stop met at full size | Preserves the forced-trading cliff, shrinking cushion, earlier reductions, and the benefit of retaining choices before the final stop. Live protection is appropriately stated without an unconditional guarantee. |
| PM 3: optimality | Preserves growth as the objective and the final cumulative allowance across reductions, distinct from an intermediate trigger. Supporting assumptions and derivation are referred to the appendix. |
| PM 4: observable information | Preserves marked PnL/high watermark, no estimation window needed to compute the cushion, volatility-estimation lag, and scrutiny of a constant-Sharpe premise. The implementation qualification does not displace the observable-information claim. |
| PM 5: quiet drawdowns | Preserves slow factor bleed, crowding, deteriorating theses, falling measured volatility, and the opposed directions of constant-volatility and cushion-based sizing. |
| PM 6: price smaller than intuition | Preserves the approximately 13.4% theoretical Sharpe haircut, linear cost to attainable compounded growth, negotiation of allowance/capital, retention of risk-adjusted quality, and possible improvement in growth per unit of risk despite less growth. Scope is clear. |
| Firm 1: asymmetric business case | Preserves accelerating redemption risk, loss of compounding capital, discretion over security selection, and the value of retaining a smaller working book. Restart terms handle the live-stop case. |
| Firm 2: incentive problem | Preserves upside participation without all downside, gambling for resurrection, pre-agreed reductions protecting both parties, and retention of capital for future opportunities. |

All six PM items and both firm items are explicit numbered benefits in the original order. No item depends solely on a distant passage to make its central argument.

## Remaining coverage and accessibility

The rest of the chapter retains the supplied practical schedules, position multiplier, portfolio-versus-stock distinction, security-selection discretion, overlapping attribution warning, risk-versus-conviction trades, execution tolerances, liquidity and event clusters, recovery/restart rules, new high watermarks and external flows, and the “Day 1” research reset without erasing losses. The original chapter’s transparency discussion and authorial humor, compensation/insurance discussion, costs, simulations, figures, table, and allocation-based performance distinction remain.

No material economic concept was lost in the practitioner rewrite. Technical derivations, continuous-model language, and symbolic Greek notation have been removed from the chapter body and directed to the appendix. The surviving option terms (delta/gamma) and simulation-distribution description belong to the original insurance/simulation discussion; they are not needed to perform the practical sizing calculations.

## Formula styling, units, and consistency

All named terms in the practical formulas are natural-language text enclosed in italic parentheses. Risk-sizing formulas consistently use **portfolio dollar volatility**, not risky dollar exposure. The loss-cushion, proportional-sizing, dashboard, and position-multiplier calculations are dimensionally consistent. Numeric examples and the rounded schedule agree; dollar and percentage volatility are distinguished correctly. The 115% plateau and 120%-to-80% dashboard are explicitly alternative schedules before intervention, not policies allowing 80% risk at the final floor.

The base full-risk budget is identified as a separate decision: an arbitrary starting budget is not claimed to become growth-optimal merely because it is scaled. The simulation measure remains distinct from realized Sharpe.

## Correction verified and disposition

The recovery example initially omitted that the result is an average under the growth-maximizing rule. The current text now explicitly states that rule, an **average** recovery of about **5.5 years**, and an **annualized Sharpe Ratio of 0.5**. This correctly identifies the appendix benchmark and avoids silently applying it to the earlier illustrative $10 million starting-volatility budget. No derivation was added to the practitioner text.

**Accepted for source fidelity and practitioner accessibility.** No unresolved material omission, mathematical inconsistency, or formula-styling issue was found in this review. This acceptance covers the current source text, not a fresh visual inspection of its rendered PDF.
