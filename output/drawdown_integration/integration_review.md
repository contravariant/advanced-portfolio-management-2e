# Independent source review of integrated Chapter 11

Reviewed complete `chapter_losses_wiley.tex` against original backup `backups/chapter_losses_wiley_2026-11-25_200254.tex` and the full fundamental-PM source, including commented draft sections. Also checked the relevant appended technical model, options, distribution, recovery, and cost sections. This is a source/content review; PDF layout review remains pending. No chapter edits made.

## Overall assessment

The chapter integrates the materials coherently and preserves the substantive original discussion, figures, simulation table, and practical guidance. No major mathematical defect found in the new Chapter 11 itself. It now correctly distinguishes log-growth optimality, live risk policy, intermediate triggers, final floors, allocated-risk PnL efficiency, ordinary return Sharpe, and the local log-volatility diagnostic. The two practical band formulas are explicitly different. The cash/GMV/volatility examples are dimensionally consistent. Execution, events, selective selling, restart, new high-water marks, external flows, and the research reset all receive usable treatment.

The chapter retains the author's direct voice and characteristic PM/mother jokes. Some caveats are repetitive, but they address distinct misconceptions and do not justify another broad rewrite. The mathematical detail is heavier than the original but focused on the claims the new practical material needs.

## Actionable findings

### P2 — qualify remaining claims of an optimal traded-option approximation

`appendix_thematicfactors_wiley.tex` around lines 743, 1642–1644, and 1780 still calls a rolling put/ladder the “closest” or “best” implementation. No distance criterion or optimization over strikes, maturities, notionals and premiums is supplied. Further, bought-put gamma has the right local sign only for beta=mu/sigma^2>1, a restriction explained later but absent from the opening boxed recommendation. For beta<1 the proposed long-put local approximation cannot match the target gamma.

Suggested narrow fix: title the box “A local vanilla approximation”; open with “When beta>1, one possible approximation…” and call the ladder a useful way to fit the delta curve, rather than the closest/best traded hedge. Keep the formulas and the calibration discussion. The new Chapter 11 already uses appropriately qualified language.

### P2 — the final step of the optimality sketch invokes an insufficient reason

`appendix_thematicfactors_wiley.tex` around line 2727 says the transformed policy inherits Kelly optimality because admissible policies have an auxiliary representation and “log utility is monotone under that correspondence.” Monotonicity of log and a bijection alone do not show that the auxiliary problem maximizes ordinary expected log wealth: the transform depends on the running maximum as well as terminal auxiliary wealth. The stated GZ result can stand, but this sentence does not prove its value correspondence.

Suggested narrow fix: attribute this step explicitly to the cited drawdown-constrained long-run-growth correspondence, including its admissibility/regularity conditions; describe the displayed algebra as deriving the policy from that established result, not as proving optimality merely by monotonicity. No need to add a new full theorem/proof within this integration.

### P3 — make the four-PM denominator explicit

`chapter_losses_wiley.tex:120`: “original aggregate risk allocation” could mean the sum of four standalone allocations (4 V0), which would give 0.8 rather than 1.6. The intended denominator is baseline aggregate volatility, sqrt(4)*V0 = 2 V0, under the stated independence and equal-volatility assumptions.

Suggested fix: call it “the original aggregate volatility, 2 V0” and, if helpful, show 4*(0.8 V0)/(2 V0)=1.6. The new distinction from realized Sharpe is correct.

### P3 — two inherited rounding discrepancies in appendix tables

The closed-form numerical example at L=.2 and theta=.4 gives RMS local log-volatility 4.8746839%, which rounds to 4.87%, not 4.88%. The recovery table at L=.08, D=.04, theta=.5 gives 5.5451774 years, which rounds to 5.5, not 5.6. These are small copied discrepancies, not changed substantive results. Correcting the corresponding prose/table entries would align stated precision with formulas.

### P3 — one explicit source concept is only implicit after integration

Fundamental source line 75 explicitly says that constant risk eventually encounters any loss threshold over an indefinitely long career. The integrated chapter retains the more general fact that constant volatility does not impose a cumulative-loss floor, but drops the long-horizon hitting observation entirely. This is reasonable editing because the source was overbroad; however, the user's “without losing ANY concepts” warrants preserving its valid restricted form.

Suggested one-sentence addition near `chapter_losses_wiley.tex:123`: “For a Brownian PnL process with fixed positive dollar volatility, any fixed dollar drawdown is eventually reached with probability one over an unlimited horizon.” Keep this qualified dollar-drawdown statement separate from percentage drawdown of positive wealth and from finite-career probabilities. This is a minor coverage gap, not a flaw in the remaining argument.

## Issue observed and already corrected during this review

An initial read of the cost appendix still asserted that divergent tracking speed “keeps violations small” and that the hard floor holds “up to small-cost corrections.” A subsequent read of the current file around line 2941 confirms those unsupported assurances have been removed. The paragraph now says admissibility and violation probabilities are unproved and a boundary construction is required. That resolves the concern. No further action needed on that paragraph.

## Coverage check

Preserved original concepts: contracting for capital and loss budgets; alternative measurement origins; single, two-stage, continuous, shutdown and restart policies; transparency; compensation option and clawbacks; put/portfolio-insurance analogy and old profile figure; turnover cost example; opportunity cost and predictive-return exception; 5/10-year t6 simulation design; all original simulation figures and 24 table entries; horizon/native-Sharpe effects; four-PM diversification intuition; mandate-specific trade-off.

Preserved active fundamental concepts: policy before tactical disputes; 80/120% static extremes; 115% operational buffer and 30% start; 80% intervention target; final floor versus sequence of triggers; quiet drawdown; direct cushion versus estimated volatility; conditional growth optimum and ~13.4% Sharpe bound; investor-capital effects; sizing ratio example; selective investment judgment; portfolio not stock-level rule; overlapping factor/industry diagnoses; risk-versus-conviction trades; fresh ideas and post-announcement research.

Preserved commented fundamental concepts: full dollar-risk definition; coherent $100m/$8m/$10m example and all schedule points; distinct $70m/$49m trigger example; percentage versus dollar risk; arbitrary initial budget need not be optimal; execution bands and urgency; illiquid residue and hedge limits; joint event scenarios; reversible recovery; new $110m high-water mark and $101.2m floor; external flows; slow recovery; flat-book restart; “Day 1” research reset without loss-record reset. The minor infinite-horizon point is noted above.

## References and limits of verification

All 27 references in the new chapter resolve to source labels in the chapter or integrated appendix. The appended active drawdown material has 35 labels, no duplicated active drawdown labels, no unresolved cross-references against included book sources, and no missing citation keys in `bibliography.bib`. This is source validation, not a substitute for final TeX reference passes.

The supplied original simulation figures/table were preserved; their underlying simulation was not rerun. `pm_stats.csv` was not used to support new empirical conclusions. The chapter presents no fabricated evidence from that CSV.

## Final targeted source disposition and visual review

All source/content findings above are resolved on final targeted reread: the four-PM denominator is explicitly 2V0; the constant-volatility hitting statement is qualified by its diffusion/infinite-horizon setting; numerical rounding is corrected; option approximations no longer claim an unproved closest/best fit; the optimality sketch now cites the required long-run correspondence theorem; and the quadratic-cost boundary caveat is accurate. No remaining missing concept identified in Chapter 11.

Inspected contact sheets covering chapter pages 181–193, then full-size pages 186, 188, 190, 191 and 193. Original figures, the 24-entry efficiency table, nine-row cushion schedule, practical band formulas, cross-references and recovery formula are present and legible. No clipping, missing rows, or equation collisions detected. The viewed render predates the small 2V0 clarification, which was verified in source.

Two final PDF issues reported to root for resolution:
- Page 193 leaves the “11.7 Takeaway Messages” heading above a large blank remainder, with the box apparently pushed onto the following page. Keep the heading with the box and inspect the next page.
- The original Figure 11.2 still labels the y-axis “efficiency,” although the revised chapter uses that word specifically for native-Sharpe-normalized PnL retention. Its values/curves and caption refer to PnL per baseline allocated risk. Relabel the axis, or clarify the legacy axis terminology in the caption so the two figures cannot be mistaken for the same normalized statistic.

These are the only outstanding visual checks from this reviewer. Root is independently reviewing full pages and rebuilding after final changes.


## Final resolution after PDF review

All source findings above were resolved and independently rereviewed. The final chapter keeps the takeaway heading and box together on page 194. Figure 11.2's caption explicitly distinguishes its original axis terminology from Figure 11.3's normalized efficiency. Final rendered Chapter 11 pages 181–194 were inspected after those fixes. The original insurance figure is placed with its discussion; its asset is unchanged. The enlarged Appendix Table 13.4 and surrounding pages 249–252 were rerendered and verified. No unresolved review item remains.
