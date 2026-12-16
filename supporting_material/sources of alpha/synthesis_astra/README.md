# A Theory of Investable Alpha

The completed 11-page chapter is the main reading. Its five-page conceptual body contains no formulas; the appendix supplies the definitions, models, proofs, and technical derivations. The chapter passed independent conceptual and mathematical review, followed by final build and visual checks. The earlier research survey remains available as supporting material.

- `theory_of_alpha.pdf`: completed chapter and technical appendix.
- `theory_of_alpha.tex`: standalone LaTeX root.
- `chapter/body.tex`: reusable conceptual chapter body.
- `chapter/technical_appendix.tex`: mathematical appendix.
- `chapter_references.bib`: compact scholarly bibliography.
- `newcommands.tex`: shared local macro dependency.
- `working/chapter_review.md`: independent scholarly and conceptual review.

Rebuild the chapter from this folder:

```sh
latexmk -xelatex -no-shell-escape -interaction=nonstopmode -halt-on-error -outdir=build_chapter theory_of_alpha.tex
```

The rebuilt PDF is `build_chapter/theory_of_alpha.pdf`; the top-level PDF is the checked delivery copy. The conceptual body and appendix are separate input files so that they can be incorporated into a book with an appropriate wrapper. The chapter does not require the survey's figures or simulation packages to compile.

## Supporting research survey

The completed, independently reviewed 26-page survey integrates all seven substantive documents supplied in the sources-of-alpha folder, with selected primary research and explicitly labeled deductions. The four-section paper separates reported evidence, unverified internal diagnostics, and new synthetic illustrations.

- `syntesis_astra.pdf`: final teaching paper.
- `syntesis_astra.tex` and `sections/`: editable LaTeX.
- `newcommands.tex`: unchanged copy of the macro library supplied with the KPI documents.
- `references.bib`: bibliography with source-version and access notes.
- `figures/`: the two figures used in the paper.
- `calculations.py` and `numerical_results.json`: deterministic calculations and seeded Monte Carlo checks.
- `working/`: corpus inventory, notation/source maps, review record, and verification notes; these are separate from the teaching paper.

## Rebuild the supporting survey

Requires Python 3, TeX Live with XeLaTeX, latexmk and BibTeX, and Poppler's pdfinfo. From this folder:

```sh
python3 scripts/build_survey.py syntesis_astra.tex
```

The checked build is written to `build/syntesis_astra.pdf`. The helper enforces the requested 10–50-page limit and rejects unresolved references and citations. It does not perform scholarly or visual review.

To regenerate the synthetic calculations and figure dependencies, install NumPy and Matplotlib in a suitable Python environment, then run:

```sh
python3 calculations.py
python3 scripts/build_survey.py syntesis_astra.tex
```

The random seed is 20261126 and the synthetic sample size is 200,000. No market dataset or network access is required. The figures are supplied, so Python numerical packages are not required to compile the paper without regenerating them.

## Evidence limits of the supporting survey

No supplied substantive document was excluded. The original source files were preserved. Their bibliography entries are not all treated as independently reviewed papers. The primary internal notes, Appendix E, event data, and historical forecast vintages behind the KPI diagnostics were not supplied. Wardlaw (2020) was accessible only through its abstract and metadata. Sammon–Shim and Greenwood–Sammon numerical claims refer to the explicitly cited accessible drafts, not their later published versions. The separate online appendices of Morris–Shin and Martineau were not retrieved; no retained claim depends on reviewing them.

The original contributions are integrative deductions and proposed tests, not claims of a new empirically demonstrated trading strategy or historical priority. All simulation standard errors describe finite artificial samples, not uncertainty about real-market profitability.

## Verification of the supporting survey

The final XeLaTeX build passes the 10–50-page and reference checks. All 26 pages were inspected; no overfull boxes or clipped equations were found. Independent scholarly review and focused re-review cleared the revised survey for teaching. The five corrections concerned probability assumptions, the common flow-persistence law, limits of interface comparisons, a figure caption, and IC/IR definitions. See `working/scholarly_review.md` and `working/final_verification.json`.
