# Working notes: An Integrated Theory of Alpha in Fundamental Investing

Date: 27 November 2026. These notes are working material and are not part of the paper.

## Task
Rewrite the reference survey `fundamental_alpha_chain_of_transfers.tex` (50 pages) as a short,
self-contained theory: one model, its assumptions and how to read them, an operational
definition of alpha, and the terms of alpha identified from the theory. No comparison of the
seven source manuscripts. Broad reference for the terms: the reference survey's Table 6
(measurement of knowledge, knowledge, recognition, pressure, implementation).

## Source
The only source is the reference survey (and through it the seven manuscripts). Macro file:
`newcommands.tex`, copied unchanged from the survey project (SHA-256 begins 59d7b59a).

## What the paper keeps from the reference survey
| Reference survey | This paper |
|---|---|
| Assumption 2.1 (market), pricing equation (4) | Assumption 2.1, eq. (1) |
| Corollary 3.1 (who pays) | Proposition 3.1 |
| Prop. 3.1(a) level identity, with one market belief | Proposition 3.2 |
| Prop. 3.2 (value of a signal), kappa | Assumption 2.4 and eq. (3), generalized to reliability x coverage |
| Prop. 3.5 (recognition share), eq. (20) hyperbolic profile | eq. (2) and the text after it |
| Sec. 3.5 pressure: Lambda, persistence, horizon variance eq. (27) | Assumption 2.3, Theorem 3.1 |
| Prop. 3.10 chain law, IC^2 = kappa rho nu | first term of Theorem 3.3 |
| Prop. 3.8 (what a book earns) | Proposition 3.3 |
| Prop. 3.3 and Remark 3.1 (forecasters; right intermediate variable), tau a^2 | "The reference point matters"; estimator (13) |
| Swordfish moments, Sec. 4.2 | "The one data set" |
| Table 9 published evidence (a selection) | Table 6 |

## New in this paper (derived here; all checked in verify_theory.py)
1. Theorem 3.1: the horizon return as four independent components (truth, noise, decay,
   flows) with closed-form variance shares. The reference survey had the three-factor
   chain for one component only.
2. Theorem 3.2 and Corollary 3.1: alpha of a position as a closure coefficient times the
   gap, with the gap split into truth found, own error and pressure; one formula covering
   full, partial and no identification of pressure.
3. Theorem 3.3: IC^2 as the sum over components of (share of return variance) x (share
   forecast). The chain law is the first of four terms.
4. Knowledge share as reliability x coverage (eq. 3). The survey's kappa = tau_a/(tau_m+tau_a)
   is the case of coverage one.
5. Definition 2.1: one definition for position, forecasts and strategy; eq. (4) value to a
   risk-limited investor.
6. Estimators of Table 5, including the slope-by-horizon estimator of the recognition share.

## Dropped on purpose (listed in the paper's scope footnote)
Source comparison, notation translation, audit of facts; Morris-Shin static game and the
resale reading; reflexive amplification; capacity laws (cube law); realization formula;
design rules for forecasting systems; Campbell decomposition remark; three-forecasters
proposition (kept only as the reference-point paragraph and the estimator).

## New references added
- Lo (2008), Journal of Investment Management 6, 1-29. Checked against the author's MIT page
  (journal, volume, pages) and the journal's site. The issue number is given differently by
  the two (the journal's site lists Third Quarter 2008), so it is omitted.
- Poterba and Summers (1988), Journal of Financial Economics 22(1), 27-59. Checked against
  the publisher's PDF header and RePEc.
All other entries are copied unchanged from the survey's references.bib.

## Calibration used in the examples (illustrative, not estimated)
Price 55; sigma_N = 10; H_rho = 12 months; sigma_Psi = 1.5 with half-life 6 months;
analyst sigma_Q = 3, sigma_a = 6 (beta 0.20, coverage 9%, kappa 1.8%).

## How the terms of the survey's Table 6 map into this paper
| Table 6 of the survey | Here |
|---|---|
| Measuring knowledge (tau; kappa = tau a^2 if she knows m) | "The reference point matters" (Section 3.3); estimator (13) and its conditions (Section 4.2, Table 5) |
| Knowledge (kappa) | Assumption 2.4 and eq. (3): reliability x coverage; first term of (11) |
| Recognition (rho_h) | eq. (2); rate of closure of truth in (10); own-rate generalization in Table 2 |
| Pressure (nu_h) | Theorem 3.1: nu_h dilutes research, and pressure is also a source of its own (decay, flows) |
| Implementation (TC*) | Proposition 3.3 and eq. (12) |

## After the review
- The Ball-Shivakumar row was not among the items checked for the survey. It was checked at
  this revision against the published abstract.
- The Gabaix-Koijen aggregate multiplier was rechecked against the NBER abstract; the
  single-stock figure was not.
