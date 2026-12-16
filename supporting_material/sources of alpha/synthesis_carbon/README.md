# An Integrated Theory of Alpha in Fundamental Investing

A short, self-contained theory paper distilled from the survey
`fundamental_alpha_chain_of_transfers.tex`. It states one model, its assumptions and how to
read them, a definition of alpha that can be computed, and the terms of alpha with an
estimator for each. It does not compare the source manuscripts.

## Files

| File | What it is |
|---|---|
| `theory_of_alpha.pdf` | The compiled paper, 22 pages |
| `theory_of_alpha.tex` | LaTeX source, one file |
| `references.bib` | Bibliography (27 entries) |
| `newcommands.tex` | Your macro file, unchanged (SHA-256 begins `59d7b59a`) |
| `working/verify_theory.py`, `working/checks_output.txt` | Numerical check of every formula, and its output |
| `working/design_notes.md` | What was kept from the survey, what was dropped, what is new |
| `working/review_round1.md`, `working/review_round2.md`, `working/review_record.md` | The independent referee's two reports and what was done about each finding |
| `working/draft_before_review.tex` | The draft the referee first read |

## Build

```bash
latexmk -xelatex theory_of_alpha.tex
```

The figures are drawn with `pgfplots`; there are no external image files.

## The results, in order

1. Proposition 3.1: alpha has two sources, disagreement with the average investor and the
   premium for absorbing inelastic demand. The first is zero-sum among investors who trade
   on value.
2. Theorem 3.1: the return over a holding period is the sum of four independent components
   (truth, noise, decay, flows), with closed-form shares of its variance.
3. Theorem 3.2 and Corollary 3.1: the alpha of a position is each component of the
   valuation gap times its rate of closure.
4. Theorem 3.3: the squared information coefficient is the sum over components of the
   component's share of return variance times the share the investor forecasts.
5. Proposition 3.3: a book earns the attainable ratio times the correlation of the book
   held with the best book. The fundamental law is not used.

The examples use one illustrative calibration. None of its numbers is an estimate.

## How the terms of the survey's Table 6 appear here

| Survey's Table 6 | This paper |
|---|---|
| Measuring knowledge | "The reference point matters" (Section 3.3); estimator (13) with its conditions (Section 4.2) |
| Knowledge | Assumption 2.4 and equation (3): reliability times coverage |
| Recognition | Equation (2); the rate at which truth closes in equation (10) |
| Pressure | Theorem 3.1: it dilutes research and is also a source of its own (decay, flows) |
| Implementation | Proposition 3.3 and equation (12) |

## Review

An independent referee read the first draft and then the revision. Round 1: four major and
fourteen minor findings, all checked and all but two small points accepted. Round 2: no
major findings and eight minor ones, all accepted. The last corrections were single
sentences and were not sent back a third time. `working/review_record.md` has the detail.
