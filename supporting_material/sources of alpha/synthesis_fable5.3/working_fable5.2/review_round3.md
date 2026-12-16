# Referee report, round 3: the revision on the fundamental law of active management

Draft reviewed: `/home/claude/synth/review4_draft/` (50 pages), against the first version in
`/home/claude/synth/v1_final_2026-11-26/` (49 pages), the reader's note (three files), and the seven
corpus manuscripts. Nothing under `review4_draft/`, `v1_final_2026-11-26/` or `/mnt/user-data/uploads/`
was changed; the SHA-256 of every file of the draft was the same at the end as at the start.
My code and its output are in `/home/claude/synth/work/review3/` (`ref_check1.py` to `ref_check8.py`, each with a `.out` file).

## 0. Verdict

**Ready after minor corrections.** The new mathematics is correct: I found no error in any new
formal statement and no wrong number beyond one rounding. There are no critical findings.
There are four major findings. Each is corrected by one to three sentences, but each must be
corrected before the survey is taught: two sentences misreport sources (M1, M2), one result is
credited to the note when a corpus manuscript states it (M3), and the statement of when the law
holds is inconsistent with its own example and leaves out the case that matters most for teaching
(M4). Twenty-two minor findings follow. The PDF stands at exactly 50 pages with about a fifth of the
last page free, so the corrections need the offsetting cuts named in Section 6.

Severity as used here. Critical: a formal statement or a number is wrong, or evidence is invented.
Major: a statement misreports a source, or an inconsistency or omission in the changed material
would mislead a student. Minor: precision, notation, tags, presentation.

## 1. What I did

- Read the complete diff, then the whole revised source (root file and five section files), the
  three files of the note, the fourth supplied file, and the passages on the law in [CH] (l.124–140,
  571, 701), [F2] (l.128–180) and [F1] (l.111). Searched [KS] and [KP] in full for any use of the law.
- Confirmed that the supplied diff is complete: a fresh `diff` of the two frozen directories gives
  the same changed lines.
- Re-derived by hand every new or changed formal statement, then computed each independently
  (own scripts, own seeds). Read `verify.py` (CHECK 15, 16) and `evidence_notes.md` only afterwards.
  A scratch copy of `verify.py` reproduces `checks_output.txt` byte for byte, and its new checks
  agree with mine (for example 0.186 and 0.079 against my 0.185 and 0.079; 0.467 against 0.467).
- Compiled a scratch copy (`latexmk -xelatex`): 50 pages, no overfull boxes, no undefined
  references or citations; the text of the fresh PDF is identical to that of the frozen PDF.
  Inspected the rendered pages that carry changes (2, 4, 6, 8, 11, 17, 18, 20, 29–35, 38, 39, 43, 44, 50).
- Searched the whole survey, not only the diff, for statements that still rest on the law.
- Literature: assessed from memory only (no web access). Each such judgment is marked.

## 2. Verified and found correct

| Item | Location | Result |
|---|---|---|
| Prop. 3.8(a), (b), proof, bound | `sec3b` l.159–188; p.29–30 | Algebra re-derived. 2,000 random cases (2 to 59 bets, full covariance, incomplete forecasts, negative TC included): largest errors 6e-16 and 1e-15; bound never violated; it is attained when the held book lies in the span of the paper and the optimal book; IR*² − IR(ŵ)² equals the squared attainable ratio of the alpha that the forecast misses; with a complete forecast the overlay's ratio is zero to 1e-16. The case d = 0 is handled. Only omission: α ≠ 0 is needed for ρ(w, w*) to exist. |
| Worked numbers | l.204–208; p.30 | 0.6 × 0.8 = 0.48; 0.8 × 0.3 = 0.24; threshold 0.8 × √(0.4/1.6) = 0.40; ±0.3 is feasible (bound 1.83). The threshold is the note's inequality ρ_{xz·y} > (1 − ρ_xy)ρ_yz / r in other units (algebra, and five random cases). |
| (29) and the transfer identity | — | (29) is IR* times identity (9) for the returns of the held, the paper and the optimal book, with IR(d) = IR*·√(1 − ρ(ŵ,w*)²)·q. Verified numerically (`ref_check8`). The caption of Table 6 is therefore true for its last row. |
| Regression reading; ex post share | l.213–221 | Intercept = d′α; R² = TC²; the intercept's t-statistic is IR(d)√T; standard error of an annualized ratio about 1/√T (the note's own formula). Simulated shares 0.089, 0.361, 0.807 against 0.09, 0.36, 0.81. Nine-tenths at 0.3 is right (0.91). |
| Grinold's factor; varying coefficient | l.223–231 | The identity ratio = √N·IC̄ holds for the correlation taken about zero (see m4). Ratio per period: simulated 0.514–0.515 against 0.5145 (N = 400, mean 0.03, s.d. 0.03; three runs of 4e6 periods, `ref_check9`); 0.384–0.385 against 0.3841 at s.d. 0.06; ceiling IC̄/σ_IC confirmed at N = 100,000 (`ref_check4`). |
| "What the legs leave open" | `sec2` l.267–278; p.11 | Interval [−0.6172, 1.0000]; midpoint 0.1914; s.d. 0.4668. Uniform conditional law confirmed by rejection sampling: 25,972 accepted matrices near the legs, mean 0.194 (s.e. 0.003), s.d. 0.467, deciles of the rescaled value 0.10, 0.20, … 0.90. The note's coefficient r/b = 0.0364; τ = (r/b)/a = 0.0836. |
| Remarks 3.3 and 3.4, additions | `sec3` l.427–432, 440–442; p.20 | q = 0 for the surprise if and only if ω = 0 or γ_W = γ_N (algebra; numbers); it holds for N when Cov(F, ε) = 0. r₂/b = √(κ/(1−ω)): 1.414 at κ = 0.2, ω = 0.9 (Monte Carlo 1.435, within sampling error). The note's example variable, EPS less analyst consensus, is S. |
| §3.2 | `sec3` l.220–230, 266–277; p.17–18 | 0.8/√36 = 0.133, 0.8/√15 = 0.207; κ 1.8% to 4.3%; [CH]'s 0.15 and 0.25 need coefficients 0.889 and 0.826; sums 0.0476 and 0.04995; roots 0.2182 and 0.2235. (See m3 on what these roots are.) |
| Eq. (32), Fig. 2 caption, Example 3.3 | `sec3b` l.334–399; p.32–33 | Under Prop. 3.10 the conditional mean is ϱ_h·x and E[α²]/Var(R_h) = κϱ_hν_h, so the mean of IR*² is Σ IC_h²/(1 − IC_h²): "to first order" is right. 0.1414, 0.7746, 0.0548, 0.300; 61% lost. |
| Remark 3.5 | l.401–412; p.33 | Legs 0.1414 and 0.3873. Direct estimate from thirty: s.d. 0.185; product of estimated legs: 0.079 (2e5 samples). Bias 0.01825 = 33.3% of the product. (2/0.02)² = 10,000. |
| Remark 3.6, addition | l.425–428 | Correct given independence across names and periods. |
| §4.2 scale paragraph | `sec4` l.129–149; p.38–39 | 0.191√500 = 4.3, ×100 = 19.1; 0.016√500 = 0.36, ×100 = 1.6; 0.191/0.016 = 11.9; t = 1.49; 3/√8692 = 0.032; √(0.2/8692) = 0.0048. (Two sentences are wrong for other reasons: M1, M2.) |
| Tables 6, 7, 10, 11 | p.34, 35, 43, 44 | Numbers agree with my computations and with `checks_output.txt` (one mislabelled triple and one row out of order: m7). |
| Reports of [CH] and [F2] | — | [CH] l.126–136: the law with TC, attributed to Grinold–Kahn and Clarke et al.; IC 0.02, breadth 10,000, TC 0.8, IR 1.6; 15 to 36 decisions, IC 0.15 to 0.25, TC near 1; "This equation explains the existential divide". [F2] l.135, 168–178: Grinold's approximation without TC; IR² ≈ ΣIC² = Σκ; 0.218 to 0.224. All reported accurately. |
| Attributions to the note | — | Checked one by one against the drafts: the coefficient against true alphas and the "right" and "wrong" forms (long draft l.269–288); the product as a special case (l.290–294, 473, 498); the bound on Σw² with inaccurate volatilities (l.280); paired inference (l.309–344); the KPI assumption and the ratio definition, at most one for the true expected return, above one otherwise, with the inequality (short draft l.160–175); range, uniform case and r/√3 (l.112–126; long l.563–568). All present in the note. |
| Remaining uses of the law | whole survey | None rests on the law without conditions: §3.2, the capacity paragraph, Example 3.3, Remark 3.6, Table 7 and §4.2 are all stated as attainable ratios or as paper-book ceilings. |
| Content folded into §1.2 | `sec1` l.29–30, 110–112; p.2 | The names and dates of the two internal notes agree with [KS]'s own bibliography (l.617–623); "read in full in their LaTeX source" is carried over from the deleted list. Only two subtitles are lost. |
| Structure, build | — | Four numbered sections, abstract, bibliography; the unnumbered "Corpus documents" section of the first version is gone. 50 pages. Citation keys all resolve; no dangling label. |

## 3. Findings

### Critical

None.

### Major

**M1. A calculation of the survey's own is attributed to the sources.**
*Location.* `sec4_evidence.tex` l.129–130; p.38: "Two questions of scale remain, and the sources answer them with the fundamental law (3)."
*Evidence.* Neither [KS] nor [KP] converts a correlation into an information ratio. The words "information ratio", "breadth", "Sharpe" and "fundamental law" occur in neither file. [KP]'s scale remark is the comparison of R² at l.317–320, which the paragraph cites separately; [KP] l.437–442 is a standard-error calculation. [CH] l.135 applies the law to a generic coefficient of 0.02 and says nothing about 0.191 or 0.016. The first version read "Two scale checks use the fundamental law", which presented them as the survey's own. In distancing itself from the law, the revision moved the responsibility to sources that never took it.
*Correction (length-neutral).* "Two questions of scale remain. The KPI notes do not convert their correlations into ratios; [CH, §2] would do so with the fundamental law (3), and the two conversions that follow are ours."

**M2. The note's position on the product is misstated.**
*Locations.* (a) `sec4_evidence.tex` l.140–142; p.39: "the product was in any case the midpoint of an interval and not an expectation." (b) `sec2_problems.tex` l.272–273; p.11, inside a paragraph tagged [source]: "So the product is a prediction only for someone with a reason to believe that q = 0."
*Evidence.* The note says the opposite of (a). Long draft l.555–569: E[ρ] = ρ₁ρ₂ under every LKJ law; "This is the precise sense in which ρ = ρ₁ρ₂ is the typical value: it is the mean for all η, with spread r/√(2η+1)"; "the classical TC product is not wrong so much as incomplete: it is the center of a larger admissible … distribution". At l.479 it adds that in high ambient dimension generic residual directions are nearly orthogonal, so that the correlation concentrates at the product. The survey's own §2.5 makes r uniform on the interval, whose mean is its midpoint, and its CHECK 16 reports a mean of 0.188 against 0.191 (mine: 0.194 ± 0.003). So (a) is false as written and contradicts §2.5. Sentence (b) is the survey's gloss, stronger than the note, and carries the note's tag.
The point is not only verbal. On 8,692 events a partial correlation between generic residuals is of order 0.011. The reported −0.217 is 21 standard errors from zero if the events are independent, and six to seven if only a tenth of them are. The width of the feasible interval does not make the shortfall unsurprising. It is structure, which is what [KS], [KP] and Proposition 3.3 say, and sentence (a) undercuts that reading.
*Correction.* (b): "The product is the mean of that law, and of every law in the family the note considers, but the spread is more than twice the product. The note adds that generic residuals in a large sample are nearly orthogonal, in which case the product is nearly exact; a partial correlation far from zero in a large sample is then evidence of structure (the last inference is ours)." (a): "By Section 2.5 the product is the centre of a wide feasible interval and exact only when q = 0. The reported q of −0.217 is some twenty standard errors from zero if the 8,692 events are independent, so the shortfall is structure and not slack in a bound."

**M3. The range is in the corpus; the paragraph credits it to the note alone.**
*Location.* `sec2_problems.tex` l.267–270; p.11: "What the legs leave open [source] Paleologo (2026)."
*Evidence.* [KS] l.126–128, directly after its identity: "Since |q| ≤ 1, the two legs bound r to ab ± √((1−a²)(1−b²)), or [−0.594, 0.994] for a = 0.5, b = 0.4. These are feasible correlation-matrix bounds, not a confidence interval." The first version did not use this passage either. Under the survey's own tagging rule a result stated in a corpus manuscript is a corpus result. What the note adds is a distribution on the interval and the ratio coefficient.
*Correction.* Tag "[source] [KS, §2.2]; Paleologo (2026)". Open with: "[KS, §2.2] notes that the legs bound r to ab ± √…, which is [−0.594, 0.994] in Anderson's calibration, and that these are feasibility bounds and not a confidence interval. Both ends are attained; for the reported legs the interval is [−0.62, 1.00], and the product is its midpoint. Paleologo (2026) puts a distribution on the interval: …"

**M4. The statement of when the law holds is inconsistent with its own example and omits the baseline case.**
*Location.* `sec3b_solutions.tex` l.193–211; p.30. Echoed at `sec1_topic.tex` l.151–153 (p.4), in the caption of Figure 2 and in Table 10.
*Evidence, (i): the risk model.* The paper book is defined as ŵ = Σ⁻¹α̂ with the true conditional covariance. A coefficient against that book cannot be "the measured coefficient", and the example four sentences later ("when her variances are wrong") cannot arise under the definition. Once the paper book is built with her own risk model, "α̂ ∝ α" no longer suffices. Example (`ref_check1`): α̂ = α exactly, a diagonal risk model with wrong variances, a position limit; the paper book has 0.244, TC is 0.654, the law gives 0.160, the held book earns 0.317 (IR* = 0.637). The note lists "volatilities are known exactly" among the assumptions of the law (l.237) and inaccurate volatilities among the causes of a coefficient below one (l.277); the survey's list of conditions does not have it.
*Evidence, (ii): the baseline.* "Otherwise the overlay has a ratio of either sign" leaves out when that ratio is zero. It is zero on average whenever what she does beyond the paper book is unrelated to what the paper book misses. In particular the law holds for a forecaster whose forecasts are the conditional expectation given everything her positions use, however noisy they are. Simulation (`ref_check7`): standardized alphas of s.d. 0.05, forecast 0.2 × (alpha + noise of s.d. 0.10), a long-only book. Mean held against mean law: 0.084 and 0.085 at N = 30, 0.355 and 0.355 at N = 500, 1.118 and 1.118 at N = 5,000; the overlay's ratio has mean 0.000 and s.d. 0.045 at every N. With a linear forecast of fat-tailed alphas and a position cap, the held book earns 0.50 against a law of 0.66 at N = 500, and 1.59 against 2.21 at N = 5,000. Inaccuracy does not break the law. A relation between the overlay and the forecast's omissions does. The survey's formal setup already implies this, because α is defined as the conditional mean given her information, and §3.7 says so for the model of Proposition 3.10. But §3.6 never says that "complete" does not mean "accurate", and the note's wording invites the wrong generalization ("When returns forecasts are inaccurate, then the formula does not hold", l.288; see Section 4 below). A student will read "the law fails unless forecasts are right".
*Correction.* Replace l.193–194 and l.200–204 by: "Let ŵ be the paper book that her forecasts and her risk model call for. … That is so when the paper book is the optimal one, ŵ ∝ w*, which takes complete forecasts, α̂ ∝ α, and a correct risk model: by (a) a book uncorrelated with w* earns nothing. Complete does not mean accurate: the analyst of Assumption 2.2, whose coefficient is √κ, has complete forecasts. It is the case for which the law is derived (Clarke et al., 2002). The overlay also earns nothing on average when what it does is unrelated to what the paper book misses. Otherwise its ratio has either sign and is limited only by …" In §1.3 add "her risk model is right" to the three conditions, or write "the paper book is the optimal one given her information".

### Minor

**m1. Tags of Proposition 3.8.** `sec3b` l.159; p.29. Part (a) is in the note only for uncorrelated bets. The general form is elementary and, to my recollection, standard (Grinold and Kahn, 1999, technical appendix on the information ratio: the ratio of any portfolio is that of the optimal one times their correlation; memory, not checked). Part (b) is the note's three-correlation identity (short draft l.155–158, with the reading of the residual term as a second factor orthogonalized to the first, l.175), written for books and in ratios. The survey's working notes say so; the tag says [deduction]. New in the survey: the general covariance, the bound, its reading as the missed alpha, the regression test. *Correction.* "(a) [source], for uncorrelated bets; (b) [reconstruction], in ratios; the bound [deduction]". Add after the proof: "(29) is IR* times the transfer identity (9) for the returns of the held, the paper and the optimal book; the overlay's ratio is IR*·√(1 − ρ(ŵ,w*)²) times their partial correlation." The sentence also gives back a referent to the entry "TC, IC" in the legs row of Table 2, which the removal of the first version's identity left without one.

**m2. What is conditioned on.** `sec3b` l.149–157, 165–166, 232–234; `sec3` l.268–270. IR(·), ρ, TC and IR* are conditional on 𝓘 for one period. The text then passes without notice to ensemble quantities: IC_n, a year's views, a regression over time. The exact link for calibrated views is E[IR*²] = Σ IC_n²/(1 − IC_n²). A ratio measured over time depends as well on how risk is scaled across periods: in the budget example at J = 1 the squared ratio is 0.030 with constant risk per period, 0.045 with positions equal to views, and 0.050 for the mean of IR*² (`ref_check5`). The frame also differs from the note's, where α is a vector of true means; the survey's α is the conditional mean given her information. *Correction.* After the definition of IR(w): "All of these are conditional on 𝓘. Over repeated draws the mean of IR*² is Σ IC_n²/(1 − IC_n²) for calibrated views, which is the sense of 'to first order' below." In "Two consequences": "over time, with the moments of the two return series". Where the note is first cited in §3.6: "the true expected returns, here those given her information".

**m3. The budget numbers relabelled as attainable ratios.** `sec3` l.276–277; p.18. By the survey's own definition the mean of IR*² is Σκ_n/(1 − κ_n) = Στ_{a,n}/τ_m = K/τ_m, which is 0.05 for every J and every split (simulated 0.0501, 0.0500, 0.0500 at J = 1, 2, 50). The attainable ratio does not rise from 0.218 to 0.224. The whole rise is the first-order error of IC² for IC²/(1 − IC²). The numbers are right as [F2]'s. *Correction.* "…raises the sum from 0.048 to 0.050 ([F2]: the ratio from 0.218 to 0.224). Exactly, the mean of IR*² is Σκ_n/(1 − κ_n) = K/τ_m whatever J, so breadth does not multiply a fixed budget at all."

**m4. Centring.** `sec3b` l.224–227; p.30. Ratio = √N·IC̄ is exact for the correlation taken about zero. With the usual centred correlation it needs positions that net to zero in units of risk, which the note assumes explicitly (l.195) and the survey drops. For a net-long book: ratio 0.188, √N × uncentred correlation 0.191, √N × centred 0.286 (`ref_check4`). *Correction.* Insert "for positions that net to zero in units of risk".

**m5. "No count of bets summarizes the attainable ratio."** l.227–228. Overstated. IR*² = α′Σ⁻¹α. When every standardized alpha is the same, the sum of the elements of the inverse correlation matrix is such a count, and one can always rotate to uncorrelated bets, as the note observes (l.178); the coefficients then change with the count. *Correction.* "With correlated bets the number of names is not a breadth: a rotation to uncorrelated bets changes the coefficients along with the count."

**m6. Rounding.** `sec3b` l.406; p.33: "a standard error of 0.18". It is 0.185 (mine) or 0.186 (Table 11). *Correction.* "0.19".

**m7. Table 11, row for Prop. 3.8.** `sec4` l.316; p.44. (i) The simulated triple is (held, paper, overlay): 0.266 is the paper book (closed form 0.265) and stands opposite "law 0.185". Write "held 0.102, paper 0.265, overlay −0.116 (bound 0.271); law 0.185; simulated 0.104, 0.266, −0.114". (ii) Print TC² beside the realized shares or cut them: 0.095 and 0.371 are one and two standard errors above 0.090 and 0.360 (I get 0.089, 0.361, 0.807 with twice the periods). (iii) The row for Prop. 3.9 precedes the row for Prop. 3.8. (iv) §4.5 still lists Remark 3.4 among the deductions that were not checked, but its new claim (r₂ > b if and only if κ > 1 − ω) is checked in CHECK 16; and the table of "this survey's deductions" now holds one [source] row (the range of a product). (v) In that row, 3×10⁶ is the number of proposals in `verify.py`; 62% are accepted, so the sample is 1.85×10⁶ matrices.

**m8. Notation collisions introduced by the revision.** (i) ρ(·,·) beside the recognition share ϱ in eq. (32) and on adjacent arrows of Figure 2 (p.32–33); it is also a second notation for correlation beside cor(·,·). Use cor(·,·) for books too, or a named symbol. (ii) N for a count in §3.6 and Table 11 ("N = 400", "IC√N") against N the innovation; the survey writes J where [F2] has N for a number of names, which had kept N for the innovation alone, and the row of Table 11 for Prop. 3.3 has "loadings on N" a few rows above "N = 400". Use BR or J. (iii) x_n is units of risk at l.224 and a view at l.292, one page apart; write w_nσ_n. (iv) The analyst's alpha is unhatted in Definition 2.1 and hatted in §3.6; add both to the notation table. (v) "Coefficient" alone means TC at l.205 and l.221 and IC at l.229, in §4.2 and in Table 7. (vi) T years against T the terminal date; w for capacity weights, for w_ξ and for books.

**m9. Terms used before they are defined.** "Attainable" appears at `sec1` l.149 and `sec3` l.226, 277, before "Below, an attainable ratio means" at `sec3b` l.232: write "Throughout". "Paper book" is in the label of Prop. 3.8(b) before its definition at l.193: define it in the paragraph before the proposition. "Book" needs a gloss at first use in §1.3.

**m10. Four objects are called a transfer coefficient or ratio.** Clarke et al.'s ρ(w, ŵ); the note's against the truth, ρ(w, w*); the note's ratio of coefficients, IR(w)/IR(ŵ), which can exceed one; [KP]'s τ = r/(ab). `sec3b` l.207–208 speaks of "a transfer coefficient above one" two lines after a coefficient of 0.6 that cannot exceed one. *Correction.* "which is the note's condition for the ratio of the two books' ratios, its transfer coefficient, to exceed one".

**m11. Missing tag; status of the new literature.** (i) "The fundamental law and what it leaves out." is the only titled paragraph of Sections 2 to 4 without a tag, contrary to §1.3, and the three paragraphs after the proof mix the note, published work and the survey's inference under one tag. (ii) Qian and Hua and Ding and Martin are cited by no corpus manuscript and not by the note, so they fall outside the definition of [source] in §1.3. The working notes say that the formula was derived here and that the derivation of Clarke et al. was not read; the paper does not say how any of the three was checked, contrary to §1.2. *Correction.* Tag the paragraph "[source] [CH], Paleologo (2026); reading [deduction]". Add a row to Table 9 for Clarke et al. (TC² of the variation of realized performance; values 0.3 to 0.8; abstract and publisher's summary; derivation not read) and one sentence that the two other references are this survey's additions, checked against abstracts.

**m12. "Not variance shares."** `sec3b` l.333; `sec1` l.144; caption of Figure 2. By Prop. 3.8(a) the downstream factor is a squared correlation of two return streams: the share of the held book's variance that lies along the optimal book. It is a variance share in the sense in which "each factor is the squared correlation of one link". Only τ is not. *Correction.* "Upstream, τ is a ratio of loadings and not a share. Downstream, ρ(w, w*)² is a share, of a book's risk and not of a view's, and it is not observed."

**m13. Table 7, row on the IC of 0.02.** `sec3b` l.544–550; p.35. (i) "gives a ceiling for a paper book on independent events with a constant coefficient": the law gives the value under those conditions and a ceiling when the coefficient varies. (ii) "Not decidable" replaces "Both" and loses the reconciliation: the two positions answer different questions. (iii) The 1.6 here is 0.016 × 100 at a coefficient of one; [CH]'s 1.6 is 0.02 × 100 × 0.8. Say which.

**m14. Table 10.** "the conditions of Prop. 3.8": the proposition states none for the law. Write "of Section 3.6".

**m15. The two studies of exits.** `sec3b` l.236–244. (i) For Akepanidtaworn et al. the comparison book sells a random holding; "keeps the positions" fits von Beschwitz et al. (ii) [CH] l.136 books the first result as "reducing TC". Under (29) a lower coefficient only scales the paper book's ratio, and sales that lose to random sales are a negative overlay. This is the one place where the new proposition changes a source's reading, and the text does not say so.

**m16.** `sec3b` l.208–209: "The overlay loses when limits bind where skill is highest." With complete forecasts a binding limit costs through TC and the overlay earns nothing. Write "where the forecasts understate what is given up".

**m17.** `sec2` l.48–49: "not true in general (Paleologo, 2026)". A statement of fact rests on an unpublished draft when the survey proves it. Write "(Proposition 3.8; Paleologo, 2026)".

**m18.** Remark 3.3. The note requires its intermediate variable to be observed at some point (l.160). N is not, because m is not. One clause would connect this to [KP]'s proxies for m.

**m19. Revision history in a course reading.** Root file l.77–79 ("following a note supplied after the first version") and `sec1` l.49–51 ("the first version took…"). A student has no first version. Cut the first and shorten the second. The abstract lost "which gives the information share when the forecaster knows the market's expectation", the clause that says why γ_N = τ·a² matters; restore it with the line saved.

**m20.** `references.bib`: the note is undated (`\date{\today}`); 2026 is the year it was supplied. Write "undated; supplied November 2026".

**m21.** `sec1` l.52–53 names §§2.1, 2.5 and 3.6; the note is also used in §§3.3, 3.7 and 4.2.

**m22. Optional.** §4.6 could list a fifth measurement, a record of the paper book, so that the overlay's return can be estimated; it is the note's "what is to be done". §4.2 could say that r/b = 0.036 is the note's coefficient for the Swordfish scores, against a = 0.435 under its assumption. Published support for limits that offset input errors exists (Jagannathan and Ma, 2003; DeMiguel, Garlappi, Nogales and Uppal, 2009, on norm constraints; from memory, not checked).

## 4. Fidelity to the reader's note

What the survey attributes to the note is in the note (Section 2, last rows). Three points go the other way.

1. The survey is harder on the product than the note is (M2), and it leaves unused the note's remark on concentration in high dimension, which is the note's own account of when the product is a good approximation (M2, M4).
2. It claims as its deduction an identity that the note contains in other units (m1).
3. It inherits the note's frame without saying that it changed it (m2, M4): the note measures against true means; the survey measures against the conditional mean given her information. The survey's frame is the better one, and it is what makes Proposition 3.8 exact.

Slips in the note itself. None propagates into the survey.

- Long draft l.288: "When returns forecasts are inaccurate, then the formula does not hold." Too strong. The form with hats holds on average for calibrated forecasts however inaccurate (M4, simulation); it fails when the deviations of the book are related to the forecast's errors.
- Long draft l.481–498: the general identity is written with the true alpha as the conditioning variable. For that triple the residual term is sampling noise with mean zero, by the note's own exact identity at l.269–272. The structural residual arises with the forecast in that place, which is how the survey writes (29).
- All three files: "E[(ρ_xz − ρ₁ρ₂)²] = r E[cos² θ̂]" should have r².
- Short draft l.169, long l.163: "TC := IC_y/IC_x = ρ_xz/ρ_yz"; the first ratio is inverted. The survey uses r/b, the form intended.
- Long draft l.401–404: the Jobson–Korkie variance lacks the factor ½ on the three terms in the ratios (it should read 2(1−ρ) + ½(η₁² + η₂² − 2η₁η₂ρ²)), and so disagrees with the note's own single-ratio formula at l.323. From memory of Memmel's correction.
- Long draft l.172 and bibliography: the transfer coefficient is credited to a 2006 paper on minimum-variance portfolios. It was introduced in Clarke, de Silva and Thorley (2002), which the survey cites correctly.
- Long draft l.166–170: a theorem environment holds an expression and no statement; l.247 is garbled.

## 5. Fidelity to the corpus

[CH]'s and [F2]'s uses of the law are reported accurately, and no statement of the survey still rests on the law without its conditions. Three defects: the misattribution to "the sources" in §4.2 (M1); the corpus passage on the feasible range left uncredited (M3); [CH]'s reading of the selling result as a lower TC not confronted with (29) (m15).

## 6. Removals, additions, proportion

- **Information-theoretic remark (cut).** Acceptable. It was optional, correct only for IR*, and its arithmetic in nats and bits is dispensable. One idea is a loss: the chain law as the data-processing inequality for a Markov chain, with the favourable failures as the non-Markov cases. One sentence in "The practitioner's list, re-read" would restore it if two lines can be found. The two bibliography entries were removed with it and nothing dangles.
- **Closing list of corpus documents (cut, folded into §1.2).** Right. It was a fifth, unnumbered section; its content survives in Table 1 and §1.2 except two subtitles.
- **First-version identity with q_impl (replaced).** Right. It was the note's identity with the forecast as conditioning variable; (29) is the same statement in ratios with a bound. Nothing was lost except the explicit link, which m1 restores.
- **Abstract.** One informative clause was lost and one piece of revision history gained (m19).
- **Table 7, "Both" to "Not decidable".** A reconciliation was lost (m13).
- **Kept that should have gone.** Nothing.
- **Proportion.** About two pages were added and about one removed. One and a third pages in §3.6 for the step from forecast to book is proportionate to the commission and to the place of that step in the chain. Remark 3.5 is the survey's own and earns its nine lines: it is the only place that says why a restriction is worth having.
- **Expendable, if lines are needed for the corrections.** The revision history in the abstract and §1.2 (three lines); footnotes 4 and 5 of §1.2, which list every excluded artifact (up to six lines); in Table 11 the realized shares and "Exact with a complete forecast" (two lines); the last sentence of the Table 7 row, which repeats §4.2; in §2.5 the sentence on the uniform law's standard deviation can be merged with the corrected sentence of M2.
- **Page budget.** Exactly 50 pages; about a fifth of page 50 is free. The corrections of M2, M4, m1 and m2 add roughly ten lines. Make the cuts above with them and recompile before anything else.

## 7. Literature attributions (from memory; no web access)

- **Clarke, de Silva and Thorley (2002).** Cited for the definition of the coefficient, for the ex post share TC², for 0.3 within the practical range, and for the law being derived with the forecasts in the place of expected returns. All four agree with my memory of the article: expected active return is computed as the sum of active weights times forecast alphas, with alphas scaled as IC × volatility × score and a diagonal residual covariance; the ex post relation attributes TC² of the variation in realized performance to the signal, with 9% at 0.3; reported coefficients run from about 0.3 to 0.8. The survey's working notes say the article's derivation was not read. The claim is right, but the paper should state the basis (m11).
- **Grinold (1989).** Cited for the law and for √N·IC̄. Correct for the law. Grinold's coefficient is the correlation of forecasts with outcomes, common to all bets; the reading as a cross-sectional correlation between positions and standardized returns is the note's and the later literature's. The joint citation with the note covers it.
- **Qian and Hua (2004).** Supports the ceiling: their ratio is mean(IC)/std(IC). Their denominator is the whole time-series dispersion of the realized coefficient, of which 1/N is the sampling part, so the formula as printed is nearer to Ding and Martin's. To my recollection it appears in exactly this form in Ye (2008, Financial Analysts Journal); not checked. Pages, from memory and unsure: 20–34.
- **Ding and Martin (2017).** Supports both the formula, which they give with (1 − IC̄² − σ²_IC)/N in place of 1/N, and the limit IC̄/σ_IC. Volume and pages agree with my memory.
- Nothing is overstated beyond the two points on Grinold and on Qian and Hua.

## 8. Teaching quality and consistency

Structure, cross-references, citations and typography are sound; I found no typographical or LaTeX defect in the PDF. The abstract and Section 1 describe the revised content accurately, apart from the revision history (m19) and the incomplete list of conditions (M4). The defects are in notation (m8), definition before use (m9), the naming of the coefficients (m10), tags (m1, m11, M3) and one table row (m7). Subsection 3.6 is dense but teachable. It would gain most from the one sentence of m1 that ties (29) to the survey's organizing identity, and from the sentence of M4 that separates "complete" from "accurate".

## 9. The fourth supplied file

I agree with the survey's author. `Oai.tex` is a set of solutions on hitting times, drawdowns and maximum-likelihood estimation for an arithmetic diffusion. It has no bearing on information coefficients, the transfer coefficient or the law. Its nearest contact with the survey is holding power, which the survey treats by citation. It is also of uneven reliability: the differential equation stated for the conditional hitting time in item 1(a) has the wrong sign on the drift for the answer it gives, and item 2 reaches its density after a false start.

## 10. Readiness

Ready after minor corrections: the four major findings (five sentences in §§2.5, 3.6 and 4.2, one tag) and the minor ones that touch correctness (m3, m4, m6, m7) and tags (m1, m11). No new analysis is needed. The page count has no slack, so make the corrections together with the cuts of Section 6.

## Appendix: computations

All in `/home/claude/synth/work/review3/`, run with `python3 -I`.

| Script | What it checks |
|---|---|
| `ref_check1.py` | Prop. 3.8 on 2,000 random cases; attainment of the bound; the missed alpha; complete forecast; a wrong risk model with a complete forecast; the worked numbers; the note's inequality. |
| `ref_check2.py`, `ref_check3.py` | §2.5 (range, uniform law by rejection sampling); stripped forecaster; q = 0 conditions; §3.2 numbers; Example 3.3; Remark 3.5 (2e5 samples of thirty); §4.2 scale numbers. |
| `ref_check4.py`, `ref_check9.py` | Varying coefficient (small and large samples); centred against uncentred correlation; "small alphas"; ex post share. |
| `ref_check5.py` | The budget example under Prop. 3.8(a): E[IR*²] = K/τ_m; time-series ratios under two scalings. |
| `ref_check6.py`, `ref_check7.py` | When the form with hats holds: calibrated noisy forecasts with constraints (holds on average); fat-tailed alphas with a cap, and an override with a second signal (fails). |
| `ref_check8.py` | (29) as IR* times the transfer identity for (held, paper, optimal). |
| `build/` | Scratch compile of the frozen sources. |

---

## Addendum: targeted check of the corrections

Draft checked: `/home/claude/synth/review5_draft/` (50 pages), against the copy reviewed above.
Only the corrections were checked; unchanged text was not re-reviewed. Nothing under
`review5_draft/` was changed (SHA-256 of every file identical before and after). New scratch
material in `/home/claude/synth/work/review3/`: `ref_check10.py`, `ref_check11.py` (with `.out`),
`build5/` (scratch compile), `build5c/` (scratch compile with every correction proposed below).

### Verdict

**Ready for teaching, subject to three small corrections (A1 to A3) that need no further
review.** All four major findings are corrected faithfully and correctly. Of the 22 minor
findings, 18 are corrected, one is moot, two optional ones were not taken up, and one was
over-corrected (A1; my m21 was loosely worded, see below). Every new formal and numerical
statement that I was asked to check reproduces. The new wording has no error of mathematics.
I found eight small points (A1 to A8), all minor. The corrections proposed for them, applied
together in a scratch copy, leave the PDF at 50 pages with no warning.

### What I did

- Confirmed that `changes_since_round3.diff` is complete (a fresh `diff` gives the same lines)
  and that the macro file is unchanged. Read every changed passage in context.
- Compiled a scratch copy: 50 pages, no overfull box, no undefined reference or citation; its
  text is identical to that of the frozen PDF. Inspected pages 2, 4, 5, 11, 17, 18, 29 to 35,
  39, 43, 44. Searched for leftovers: no `\ref` to the removed remark, no ρ(·,·) for books,
  no N used as a count.
- A scratch copy of the new `verify.py` reproduces `checks_output.txt` byte for byte. I read
  CHECK 17 only after computing its quantities with my own code and seeds.

### Corrections of the major findings

| Finding | Where now | Judgment |
|---|---|---|
| M1 | `sec4` l.129–131; p.38 | Faithful and correct. The conversions are now stated as the survey's, and [CH] as the source that would use the law. |
| M2 | `sec2` l.271–276 (p.11); `sec4` l.142–146 (p.39) | Faithful and correct. The product is given as the mean of the uniform law with a spread more than twice the product (0.467/0.191 = 2.4). "Unrelated residuals are nearly orthogonal in a large sample" is a fair rendering of the note's l.479: by its notation paragraph the ambient dimension is the number of observations. The inference about structure is marked as the survey's. One word in §4.2 reopens an older point (A3). |
| M3 | `sec2` l.267–270; p.11 | Faithful and correct. Tag and text credit [KS, §2.2], with its interval and its caution. [−0.594, 0.994] is right for legs 0.5 and 0.4. |
| M4 | `sec3b` l.159–160, 204–213 (p.29–30); `sec1` l.146–149; Fig. 2 caption; Table 10 | Faithful and correct. The paper book is defined by her forecasts and her risk model before the proposition; the condition is an optimal paper book; "complete does not mean accurate" is stated with the right example; the unrelated overlay is stated. All three statements reproduce (see the checks below). One phrase overstates necessity (A4). |

### Corrections of the minor findings

| Finding | Status | Note |
|---|---|---|
| m1 tags; link to (9) | Corrected | "[source] (a); [reconstruction] (b); the bound [deduction]"; the sentence tying (29) to (9) is in. |
| m2 conditioning | Corrected | "All of these are conditional on 𝓘"; "the note's true alphas taken as of what she knows"; "Over time" for the regression; the mean of IR*² in the definition of "attainable". |
| m3 budget | Corrected | Exact statement added and tagged; verified below. The capacity paragraph follows ("does not depend on J"; "nearly flat" under linear impact, which is right: 0.0476 to 0.0500). |
| m4 centring | Corrected | "for positions that net to zero in units of risk". |
| m5 breadth | Corrected | "the number of names is not a breadth". |
| m6 rounding | Moot | The remark is gone. |
| m7 Table 11 | Corrected in (i) to (iii); (iv) partly; (v) not | Triple relabelled, realized shares cut, rows in order. One leftover from the cut (A2). Remark 3.4 is still listed as unchecked and "3×10⁶ matrices" are still proposals: trivial. |
| m8 notation | Corrected | cor(·,·) and TC*; J; ŵ_n; "transfer coefficient" and "information coefficient" spelled out; T gone. The reuse of w for weights and books stands, which is acceptable. |
| m9 terms before use | Corrected | "book" and "attainable" glossed at first use in §1.3 and §3.2; "Throughout"; the paper book defined before the proposition (but see A5). |
| m10 naming of coefficients | Corrected | "its transfer coefficient, the ratio of the two books' ratios"; §2.5 and the sentence after (11) no longer call r/b "the" transfer coefficient. |
| m11 tag; status of literature | Corrected | Paragraph tagged; the basis of the three references is stated inline, which serves as well as a table row. |
| m12 "not variance shares" | Corrected | §1.3, §3.7 and the caption of Figure 2 agree: τ is a ratio of loadings, TC*² is a share of a book's risk and is not observed. |
| m13 Table 7 row | Corrected | "Both; they answer different questions"; [CH]'s 1.6 identified. One loose phrase (A8). |
| m14 Table 10 | Corrected | "of Section 3.6". |
| m15 exits | Corrected | Rewritten; correct (verified below). Two wording points (A5, A6). |
| m16 "where skill is highest" | Corrected | In the text and in Table 6. |
| m17 §2.1 | Corrected | "(Proposition 3.8; Paleologo, 2026)". |
| m18 | Not taken up | Optional. |
| m19 revision history | Corrected | Abstract and §1.2; the clause on the information share is back. |
| m20 bibliography | Corrected | Prints "…November 2026, 2026" (A8). |
| m21 sections that use the note | Over-corrected | See A1. |
| m22 | Not taken up | Optional. |

### New formal and numerical statements, checked independently

- **Exact budget statement, §3.2** (`sec3` l.275–278; p.17–18). Correct. For the analyst of
  Assumption 2.2 the conditional mean is the view and the conditional variance is (1−κ)/τ_m,
  so E[IR*²] = Σκ_n/(1−κ_n) = Στ_{a,n}/τ_m = K/τ_m for any split over names with the same
  market precision. Simulated 0.0501, 0.0500, 0.0500 at J = 1, 2, 50 (round 3, `ref_check5`);
  the script has 0.0500, 0.0499, 0.0500. "At all" is exact for the attainable ratio as the
  survey defines it. A ratio measured over time on a one-name book is lower (squared, 0.030
  with constant risk per period, 0.045 with positions equal to views), which the sentence
  "It is a ceiling" in §3.6 covers.
- **When the law holds, §3.6** (`sec3b` l.204–213). (i) Optimal paper book: the overlay is
  uncorrelated with w* and earns nothing; exact. (ii) Complete is not accurate: calibrated
  noisy forecast, long-only tilt, 500 bets: held 0.428 against law 0.428 (closed form
  √500 × 0.02236 × 0.8564 = 0.4282). (iii) Unrelated overlay with an incomplete forecast (the
  forecast misses a second alpha component; deviations independent of it): mean held 0.0948
  against law 0.0945 at 30 bets and 0.3914 against 0.3909 at 500, standard error 0.0005
  (`ref_check11`). (iv) The bound as the ratio of the alpha the paper book misses: exact
  (round 3).
- **The two exit studies** (`sec3b` l.252–260; p.31). Correct. With the book that keeps the
  positions in the role of ŵ and a sale s taken alone, the overlay is exactly −(s − b_s·ŵ),
  where b_s is the slope of the sold positions' return on the book's: short the positions
  sold, hedged with the book. Its expected return is minus their alpha relative to the book
  (difference 4e-16 in every case, `ref_check10`). For uncorrelated bets that relative alpha
  is x_k(a_k − c·x_k) in units of risk, with c the slope of standardized alphas on positions,
  and its sum over positions is identically zero. So a random sale has an overlay with zero
  expected return and only a lower coefficient: mean ratio after a random sale 0.3514, mean
  TC × ratio of the book that keeps 0.3514. Sales of the positions with the highest relative
  alpha earn 0.3371 at nearly the same coefficient (0.983 against 0.987). The first study's
  shortfall against random sales is therefore the overlay's, and [CH]'s "reducing TC" is what
  random sales do too: as the text says. For the second study, closing positions whose alpha
  is in line with the book's lowers the coefficient (0.849) and leaves the overlay at zero,
  with the ratio equal to TC times that of the book that keeps (0.3021 both): "need not
  involve the overlay" is right. What each study shows is stated correctly: the first, a
  positive alpha of the positions sold relative to the holdings; the second, that positions
  closed still had alpha, which is not a statement about their alpha relative to the rest of
  the book; neither, whether managers sold against their own forecasts.
- **"Some twenty standard errors … and six"** (`sec4` l.144–146; p.39). Right as round
  numbers. q√(n−3) gives 20.2 and 6.4 (the script's formula); the t-statistic gives 20.7 and
  6.5; q over (1−q²)/√n gives 21.2 and 6.7. "More than six" would be exact under each.
- **New numbers in Table 11** (`sec4` l.320; p.44). All reproduce with my own code: 0.428
  and 0.428 (theirs 0.429, 0.428); 0.399 and 0.465 (0.399, 0.463); 0.582 and 0.415 (0.582,
  0.416); mean of IR*² 0.0500 at both J; the forty-bet values and 0.512 against 0.514 as in
  round 3. Differences are within sampling error.

### Findings on the new wording (A1 to A8)

**A1. Minor.** `sec1_topic.tex` l.51–53; p.2: "Sections 2.1, 2.5, 3.3, 3.6, 3.7 and 4.2 use it and say where." The note is named in §§2.1, 2.5, 3.3 (Remark 3.3) and 3.6 only. Sections 3.7 and 4.2 rely on it through Proposition 3.8 and Section 2.5 and do not name it. My m21 said "also used in §§3.3, 3.7 and 4.2" without that distinction; the over-correction is mine. *Correction.* "Sections 2.1, 2.5, 3.3 and 3.6 use it and say where; Sections 3.7 and 4.2 rely on their results."

**A2. Minor.** `sec4_evidence.tex` l.320; p.44, Table 11, row for Prop. 3.8. (i) "Monte Carlo, 4×10⁵ draws" stays in the middle column, but the simulated values were cut; the third column reports only closed forms for the forty-bet case. Delete the phrase. (ii) Two of the three pairs "held against law" differ by design, under a caption that says Monte Carlo differences are within sampling error. Say which pair is meant to agree: "equal for a calibrated noisy forecast, long only (0.429, 0.428); law too high for a linear forecast of fat-tailed alphas, capped (0.399, 0.463); too low with an override (0.582, 0.416)".

**A3. Minor.** `sec4_evidence.tex` l.138; p.39: "[KP, §2] gives a separate reason to think the product was out of reach". "Separate" makes the implausibility of the upper end a reason too. The sentence that guarded against this ("implausibility does not show that the product was out of reach", added after round 2, N12) was cut to save a line. *Correction.* "gives a reason".

**A4. Minor.** `sec3b_solutions.tex` l.204–205; p.30: "ŵ ∝ w*, which takes complete forecasts, α̂ ∝ α, and a correct risk model". Sufficient, not necessary. The paper book is also optimal with a risk model wrong by a scale factor, or wrong away from the optimal direction, or with forecast errors that offset it (correlation with the optimal book 1.000000 in all three; in the third the forecasts correlate 0.74 with the true alphas; `ref_check11`). *Correction.* "as it is with complete forecasts, α̂ ∝ α, and a correct risk model".

**A5. Minor.** `sec3b_solutions.tex` l.159–160, 170, 253. ŵ and "paper book" are defined before the proposition as the book her forecasts and risk model call for. Part (b) then says "For any other book ŵ", and the exits paragraph takes "the book that keeps the positions as the paper book", which is not a book defined by forecasts. *Correction.* In (b): "For any other book, written ŵ like the paper book,". In the exits paragraph: "in the place of the paper book".

**A6. Minor (wording).** `sec3b_solutions.tex` l.257–258; p.31: "the positions closed still had alpha, which lowers the coefficient". The closing lowers the coefficient; the remaining alpha is why that costs. *Correction.* "In the second study the positions closed still had alpha. Closing them lowers the coefficient; the overlay is involved only if their alpha differed from the book's." The overlay as described is that of a sale taken alone, with the proceeds in cash or spread over the book; "a sale taken alone" could be said in two words if space allows.

**A7. Minor, optional.** The removed remark could return as two lines (see Removals).

**A8. Trivial.** (i) The bibliography prints "supplied in two drafts in November 2026, 2026"; drop "in November 2026" from the note field. (ii) Table 7: "the law gives 0.016√BR if the information coefficient is constant and less if it varies"; the law has a constant coefficient, so write "the ratio is 0.016√BR if the information coefficient is constant, as in the law, and less if it varies". (iii) `sec3b` l.225: "differ by the factor TC, they are not equal" wants a semicolon. (iv) `working/evidence_notes.md` was not updated: it still describes the removed remark, tags Prop. 3.8(b) as a deduction and gives the old dispositions.

I applied A1 to A6, the two-line sentence of A7 and A8(i), (ii) together in a scratch copy
(`build5c/`): 50 pages, no overfull box, no undefined reference.

### Removals

- **Remark "What the product rule buys, and at what price".** The cut is acceptable. The remark was the survey's own, and the page limit binds. What is lost is the only statement that the chain's independence conditions cannot be tested at the size of a fundamental book, so that the product is used as a restriction. A two-line sentence after Example 3.3 keeps that point and fits: "At the size of a fundamental book the conditions of Proposition 3.10 cannot be checked: the chain law is a restriction, and its use rests on arguments for it [deduction]." With it the scratch copy stays at 50 pages. A three-line version that keeps the number (a standard error of 0.19 from thirty views) goes to 51 pages, with or without the other corrections. The computation remains in CHECK 16.
- **Table 11.** The simulated triple, the realized shares and the estimator comparison are rightly gone (leftover: A2).
- **§4.2.** "Implausibility does not show that the product was out of reach" should not have been dropped without changing "separate" (A3).
- **§2.5, the sentence after (11), Remark 3.4, §3.2, Example 3.3, the exclusion footnotes, the abstract.** Nothing of substance was lost. The optional m18 and m22 can stay out.

### Readiness

Ready for teaching once A1, A2 and A3 are made: three small changes of wording, none needing another review.
A4 to A6 are improvements of wording that I recommend. A7 and A8 are at the author's
discretion. With all of them the survey remains at 50 pages.
