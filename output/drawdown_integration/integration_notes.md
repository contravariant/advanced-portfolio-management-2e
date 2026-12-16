# Chapter 11 and drawdown appendix integration

Completed November 25, 2026.

The first action was a byte-preserving backup of `chapter_losses_wiley.tex` to `backups/chapter_losses_wiley_2026-11-25_200254.tex`, verified by SHA-256 before editing. The backup includes the table-formatting changes that preceded this task.

## Sources and scope

- Original Chapter 11 and its three figures and simulation table.
- `../optimal drawdown policy/optimal_drawdown_policy_fundamental_pms.tex`, including the conceptual material in commented draft passages.
- `../optimal drawdown policy/optimal_drawdown_policy.tex`, including the active model, derivations, numerical examples, figures and tables. Inactive working passages remain inactive in the appendix.
- The sibling directory's `pm_stats.csv` was inspected for context and provenance; it was not used to add empirical claims. It contains aggregate comparisons without sufficient paths, implementation settings or code to reproduce them.

The sibling source files were not modified. `source_manifest.json` records their hashes and the Chapter 11 backup hash.

## Manuscript changes

Chapter 11 now combines the existing contracting, incentives, portfolio-insurance, turnover and simulation discussion with the practitioner note's cushion policy, two distinct practical reduction schedules, dollar examples, portfolio decisions, execution, event scenarios, recovery, restart and research reset. All original figure/table labels and numeric simulation table entries remain.

Appendix Section 13.10, `Optimal Drawdown Policies`, contains the technical note inline. It retains all five active figures, four active tables and three embedded plot-data blocks, along with the derivations. The previous appendix content is unchanged. Article wrappers and its separate bibliography were replaced by the book's heading hierarchy and shared bibliography; all new labels and special macros are namespaced. Chapter 11 cites the relevant sections and equations directly.

Nine bibliography entries were added. The existing Cvitanic/Karatzas and Kelly entries were corrected. The contents-page number widths were increased to fit three-digit pages and the appendix's longer subsection numbers. The final appendix simulation table was enlarged for readability. Chapter 11's takeaway heading stays with its box; the original simulation caption explains the historical axis use of “efficiency.” Original figure assets remain unchanged.

## Corrections retained in the integration

- Log-growth optimality is distinct from arithmetic PnL maximization.
- An intermediate reduction trigger is distinct from a final loss floor.
- Dollar risk, wealth, GMV and dimensionless loss fractions are not interchangeable.
- Original stopped-book efficiency is PnL retained relative to the baseline allocation, not realized Sharpe. The four-manager example now uses the explicit baseline aggregate volatility, 2 V0.
- The 13.4% Sharpe bound is conditional on the frictionless constant-opportunity model and its long-run fine-time return measure; it does not bound lost growth or finite-horizon shutdown efficiency.
- The log-growth Sharpe diagnostic uses RMS instantaneous volatility, not terminal log-return variance divided by horizon.
- Option delta units and gamma signs were corrected. The put approximation is a local heuristic with the stated beta condition, not a proven best hedge.
- The quadratic-cost extension is a formal interior asymptotic under its risky-fraction adjustment convention; no hard-floor admissibility proof is claimed.
- Stationary skewness is not interpreted as a small absolute floor-pressure level. Three copied rounding discrepancies were corrected.

## Review and validation

Used the requested quant-memo-writer and scholarly-paper-synthesis workflows. Independent source-coverage, integration and mathematical reviews are saved in this folder. All substantive findings were resolved; the independent technical rereview accepted the appendix. Subsequent edits were layout, typography and a clarification of the aggregate-volatility denominator.

Built the actual book root with:

`latexmk -pdfxe -interaction=nonstopmode -halt-on-error APC_2nd.tex`

The final build resolves citations and cross-references and has no overfull horizontal boxes. One pre-existing oversized float warning remains in the factor chapter, outside this integration. The chapter, new appendix section, and contents were visually inspected; the changed tables and equation pages were checked at full size. Final layout fixes were followed by a rebuild and rerender.

The supplied numerical simulations and archived graphics were preserved and audited for internal consistency; their original simulations were not rerun because the referenced simulation scripts are absent from the supplied directory. The technical appendix's cost expansion remains a stated approximation, not a newly established theorem.


## Practitioner revision following author feedback

The author requested fidelity to the source's local structure, not only dispersed conceptual coverage. Section 11.2 now explicitly lists both stakeholder perspectives, both volatility/path distinctions, all six PM benefits and both firm benefits in source order. The chapter's mathematical model discussion and symbolic formulas were replaced with practitioner explanations, dollar examples and natural-language formulas. Formula terms are italic and parenthesized; sizing uses portfolio dollar volatility. The appendix retains the mathematical treatment and the chapter's relevant cross-references. See `pm_fidelity_review.md` for the independent item-level acceptance.

The rebuilt book has 263 pages. Revised Chapter 11 occupies pages 181–195; Appendix Section 13.10 occupies pages 221–254. All modified chapter pages were rendered and checked, with full-size checks of the benefit lists and practical formulas. No undefined references/citations or horizontal overflows remain. The pre-existing factor-chapter float warning is unchanged.
