# Fundamental Alpha as a Chain of Transfers

A synthesis of the seven LaTeX documents in `sources of alpha`, written as reading for a PhD course.
Prepared on 26 November 2026. Revised on 27 November 2026 after your note "IC, TC and All That"
(see "Revision of 27 November 2026" below). 50 pages.

## Files

| File | Contents |
|---|---|
| `fundamental_alpha_chain_of_transfers.pdf` | Compiled survey. |
| `fundamental_alpha_chain_of_transfers.tex` | Root file: preamble, local macros, title, abstract. |
| `sec1_topic.tex` | 1 Topic description (corpus, exclusions, organizing claim, notation and translation tables). |
| `sec2_problems.tex` | 2 Overview of problem statements. |
| `sec3_solutions.tex`, `sec3b_solutions.tex` | 3 Proposed solutions (3.1 to 3.4, and 3.5 to 3.8). |
| `sec4_evidence.tex` | 4 Simulations or empirical analysis. |
| `references.bib` | Bibliography (BibTeX, `plainnat`). |
| `newcommands.tex` | Your macro file, unchanged (SHA-256 `59d7b59a...`). A copy was already in this folder. |
| `working_fable5.2/` | Working material kept apart from the paper (see below). |

`corpus.tex` is no longer part of the survey: its content is in Section 1.2 and Table 1. The copy
from the first version is in `working_fable5.2/first_version_2026-11-26.zip`.

## Building

XeLaTeX with BibTeX, no shell escape:

    latexmk -xelatex -no-shell-escape fundamental_alpha_chain_of_transfers.tex

Packages beyond a standard TeX Live: `pgfplots`, `tikz`, `natbib`, `booktabs`, `longtable`, `tabularx`,
`xurl`, `placeins`, `hyperref`. All figures are drawn in TikZ; there are no image dependencies.

## Revision of 27 November 2026

The first version took the fundamental law of active management, IR ≈ TC·IC·√BR, from [CH] and
[F2] as the bridge between a forecast and a book. The law is now a special case of a new
Proposition 3.8 in Section 3.6, and every passage that used it has been restated from that
proposition. Nothing was removed on the ground that it used the law; the item-by-item analysis
is in `working_fable5.2/evidence_notes.md` (last section).

- Section 3.6. Proposition 3.8: (a) IR(w) = cor(w, w*)·IR*, exact; (b) for any other book ŵ,
  IR(w) = TC·IR(ŵ) + √(1−TC²)·IR(d), with d the part of the book uncorrelated with ŵ. The law is
  (b) without its second term. When that term vanishes (an optimal paper book: complete forecasts
  and a correct risk model; complete is not accurate), when it does not, a regression test, the
  conditions of Grinold's √BR factor, and a reading of the two studies of exits.
- Section 2.1: the law is reported as a statement of [CH] and not used as a premise.
- Section 2.5: what two legs leave open (the range is [KS]'s; your distribution on it).
- Section 3.2: the sources' conversions into ratios are attainable ratios; the budget result is
  exact, K/τ_m for every split.
- Section 3.3: your assumption (forecast and return uncorrelated given the KPI) holds for the
  innovation and, in general, not for the surprise against the published consensus.
- Section 3.7: eq. (32), Figure 2 and Table 6 use TC* = cor(w, w*) in place of the measured TC.
- Section 4.2, Tables 7, 10 and 11: restated; CHECK 15 to 17 are new.

Numbering changed: Proposition 3.8 is new, the cube law is 3.9 and the chain law 3.10.

Left out to keep within 50 pages, and available if you relax the bound: the optional
information-theoretic remark of the first version; a new remark on what the product rule buys
and costs (reviewed; its computation is in CHECK 16); a fifth measurement in Section 4.6.

## Working material (`working_fable5.2/`)

| File | Contents |
|---|---|
| `evidence_notes.md` | Role of each source, location anchors, which results are the sources' and which are the survey's own, every literature check with its basis, and the analysis behind the revision. |
| `verify.py`, `checks_output.txt` | Numerical checks of the survey's deductions (seed 20261126; CHECK 15 to 17 use their own seeds). `python3 verify.py` rewrites the output file. Needs `numpy` and `scipy`. |
| `quote_audit.py` | Lists every quotation in the survey and whether its words occur in a corpus document. |
| `review_round1.md`, `review_round2.md` | Independent referee reports on the first version. |
| `review_round3.md` | Referee report on the revision, with an addendum on the corrections. |
| `review_record.md` | What was done about each finding. |
| `notes_checks.py`, `notes_checks_output.txt` | Two checks of formulas in the supplied notes that the survey does not use (the Jobson–Korkie variance; a hitting-time distribution). |
| `first_version_2026-11-26.zip` | The survey as delivered on 26 November. |

## Note on this folder

When the survey was first saved here the folder already held part of another synthesis of the same
corpus (`syntesis_astra.tex`, `sections/`, `working/`, `figures/`). Those files were not read, used or
changed. Everything listed above has a distinct name.
