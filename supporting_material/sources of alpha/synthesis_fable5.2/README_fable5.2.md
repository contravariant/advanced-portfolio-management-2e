# Fundamental Alpha as a Chain of Transfers

A synthesis of the seven LaTeX documents in `sources of alpha`, written as reading for a PhD course.
Prepared on 26 November 2026.

## Files

| File | Contents |
|---|---|
| `fundamental_alpha_chain_of_transfers.pdf` | Compiled survey. |
| `fundamental_alpha_chain_of_transfers.tex` | Root file: preamble, local macros, title, abstract. |
| `sec1_topic.tex` | 1 Topic description (corpus, exclusions, organizing claim, notation and translation tables). |
| `sec2_problems.tex` | 2 Overview of problem statements. |
| `sec3_solutions.tex`, `sec3b_solutions.tex` | 3 Proposed solutions (3.1 to 3.4, and 3.5 to 3.8). |
| `sec4_evidence.tex` | 4 Simulations or empirical analysis. |
| `corpus.tex` | List of the corpus documents. |
| `references.bib` | Bibliography (BibTeX, `plainnat`). |
| `newcommands.tex` | Your macro file, unchanged (SHA-256 `59d7b59a...`). A copy was already in this folder. |
| `working_fable5.2/` | Working material kept apart from the paper (see below). |

## Building

XeLaTeX with BibTeX, no shell escape:

    latexmk -xelatex -no-shell-escape fundamental_alpha_chain_of_transfers.tex

Packages beyond a standard TeX Live: `pgfplots`, `tikz`, `natbib`, `booktabs`, `longtable`, `tabularx`,
`xurl`, `placeins`, `hyperref`. All figures are drawn in TikZ; there are no image dependencies.

## Working material (`working_fable5.2/`)

| File | Contents |
|---|---|
| `evidence_notes.md` | Role of each source, location anchors, which results are the sources' and which are the survey's own, and every literature check with its basis. |
| `verify.py`, `checks_output.txt` | Numerical checks of the survey's deductions (seed 20261126). `python3 verify.py` rewrites the output file. Needs `numpy` and `scipy`. |
| `quote_audit.py` | Lists every quotation in the survey and whether its words occur in a corpus document. From this folder: `python3 working_fable5.2/quote_audit.py . ..` |
| `review_round1.md` | First independent referee report (on the first draft). |
| `review_round2.md` | Focused second report (on the revision), with an addendum that checks the last corrections. |
| `review_record.md` | What was done about each finding. |

## Status

- 49 pages including references (limit 50). Four numbered sections, abstract, corpus list, bibliography.
- Independent review: a full first round ("substantial revision required"), a focused second round
  ("ready after minor corrections") and an addendum on the last corrections. Every listed correction
  was made; `working_fable5.2/review_record.md` gives the disposition of each finding.
- Not available to the survey: the two internal notes behind the KPI documents (Anderson's note and the
  Swordfish team note, with its appendices and data). The cited literature was not re-read; Table 9 of
  the survey says how far each published finding was checked.

## Note on this folder

When the survey was saved here the folder already held part of another synthesis of the same corpus
(`syntesis_astra.tex`, `sections/`, `working/`, `figures/`). Those files were not read, used or changed.
Everything listed above has a distinct name.
