# A Theory of Realizable Alpha

A self-contained synthesis of the two requested Carbon and Claude manuscripts. The original files are preserved. The final PDF is 18 pages: eight pages of conceptual exposition and evidence, followed by the technical appendices and references. Independent review: ready for teaching; all 89 deterministic checks passed; no build or layout warnings. The chapter develops one argument from market clearing through realization to portfolio decisions; formalizations and proofs are collected in Appendices A–F.

## Deliverables

- `theory_of_alpha.pdf`: compiled reading copy.
- `theory_of_alpha.tex`: editable root.
- `sections/chapter.tex`: conceptual chapter, four main sections, no mathematical formulas.
- `sections/appendix.tex`: definitions, derivations, proofs, assumptions, and boundary cases.
- `references.bib`: four primary publications supporting the retained mechanisms/evidence and three canonical references credited for standard methods.
- `newcommands.tex`: unchanged local copy of the user's current preferred macro library; provenance and checksum in `working/provenance.json`.
- `working/source_map.md`: source correspondence, notation translation, and scope decisions.
- `working/primary_evidence.md`: primary-source versions, pages, tables, and limitations.
- `working/check_calculations.py` and `calculation_results.json`: deterministic arithmetic checks, not empirical validation.
- `working/independent_review.md` and `review_resolution.md`: independent scholarly critique and its resolution.
- `working/final_verification.json`: final build, artifact, and preservation checks.

No source manuscript was excluded. Both supplied manuscripts were available in full. For historical attribution, full originals of Campbell–Shiller (1988) and Grinold (1989) were not retrieved; metadata and relevant author/publisher passages were checked. Clarke–de Silva–Thorley was checked against its November 2001 author draft, with final 2002 publication metadata verified. These access/version limits are documented in `working/historical_attribution.md`; the retained mathematics is derived directly in the appendix. The four primary publications supporting the core mechanisms/evidence were checked in full-text context. No gap prevents checking a central derivation.

The document does not replicate the cited empirical data or claim an empirically validated universal alpha law. The exact value of separating pressure from fundamental disagreement is a deduction within the stated model, not a historical-priority claim.

## Build

Requires a TeX distribution with XeLaTeX, latexmk, BibTeX, and the packages loaded by the root and macro file. From this directory:

```sh
latexmk -xelatex -no-shell-escape -interaction=nonstopmode -halt-on-error -outdir=build theory_of_alpha.tex
cp build/theory_of_alpha.pdf theory_of_alpha.pdf
```

The final build was also checked with the scholarly-paper-synthesis skill's `build_survey.py`, including its 10–50-page acceptance limits. An unchanged copy is included in `scripts/` and can be run as `python3 scripts/build_survey.py theory_of_alpha.tex`. Numerical checks require Python 3 and NumPy:

```sh
python3 working/check_calculations.py
```

The project has no external figure dependencies. Working evidence and review notes are kept outside the teaching paper.
