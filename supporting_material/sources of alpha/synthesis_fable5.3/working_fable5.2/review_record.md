# Review record: "Fundamental Alpha as a Chain of Transfers"

Working material, not part of the paper. Round 1 is the independent referee report in
`review_round1.md` (draft of 26 Nov 2026, 41 pages; verdict: substantial revision required).
This file records what was done about each finding. Locations refer to the revised draft.

## Critical

| # | Finding | Disposition |
|---|---|---|
| C1 | "kappa = tau a^2" asserted outside the case in which it is proved; the blind forecaster of Table 5 is a counterexample (0.25 against 0.20). | Accepted. Prop. 3.3 now states gamma_N = tau·a^2 for any calibrated forecast and gamma_N = kappa only for forecasters (b), (c) who know m; the blind case is given with the factor (1 − omega a_0^2)/(1 − omega). Table 5 has a gamma_N column. Abstract, §1.3, text after Table 5, §3.7, Figure 2, Table 6 and §4.2 reworded. §4.2 renames the estimate gamma_N-hat and states the third assumption and the direction of failure. Checked: `verify.py` CHECK 11(d). |

## Major

| # | Finding | Disposition |
|---|---|---|
| M1 | 0.061 in §4.2 is a lower value, not an upper bound; omega ≥ 0.18 needs gamma_W ≤ 1; comparison with §3.2 used the wrong units. | Accepted. §4.2 states gamma_W ≤ 1, gives the stripped correlation across omega (0.061, 0.064, 0.088, 0.124) and calls 0.061 the least under the model; the comparison is now in IC units (0.10 for IR 1 on 100 bets). CHECK 11(e). |
| M2 | "2,500 independent events a year" has no source; KP's rate is 2,500 a quarter. | Accepted. §4.2 and Table 7 use a stated range of 500 to 10,000 with KP's rate and the clustering caveat (IR 0.4 to 1.6; 4 to 19 for the product). |
| M3 | Organizing claim stated five inconsistent ways; tau and TC called variance shares. | Accepted. One statement everywhere: IC_h^2 = kappa·rho_h·nu_h (three variance shares, Prop. 3.9); tau upstream as a ratio of loadings; IR^2 ≈ TC^2·sum (eq. 31). Abstract, §1.3, §3.7, Figure 2 (solid and dashed arrows) and Table 6 rebuilt to match; Remark 3.4 notes tau can be negative. |
| M4 | Crowding: "moves variance and skewness, not the mean" does not follow; only half of the evidence cited. | Accepted. "What ownership predicts" rewritten: one-sided amplification lowers the mean by [g/(1−g)]·sigma/sqrt(2 pi); a fairly priced crowded stock needs an entry premium; both halves of Brown et al. and Lou–Polk reported (abstracts re-checked via Crossref); conclusion is conditional and benchmark-dependent. Table 7 amended. CHECK 11(h). |
| M5 | Assumption 2.2 not connected to Assumption 2.1; (K1) an unlabelled reformulation; v means two things. | Accepted. New paragraph "How the two assumptions fit together" in §2.4 (special case with one prior and one information set, small analyst, p = m when pi = Psi = 0; where each assumption is used; (K1) as a definition of what the market knows). §2.5 says v is the reported number there; §3.3 opening separates what follows from (K1) from Anderson's further assumption. |
| M6 | Prop. 3.5 is Morris and Shin's own result; the risk-neutral resale chain does not deliver the market claimed. | Accepted. Prop. 3.5 retagged [source: Morris and Shin 2002, §I.D], proof [reconstruction]. The resale reading is a separate [deduction] paragraph with Assumption 2.1 demands, zero net supply, forecasts that ignore the current price, and two stated limits (p = E-bar[v] if the holder uses the price; Morris–Shin's own island-economy interpretation). Abstract and Table 7 reworded. The survey now also quotes CH's own motivation of the weight ("governs short-term resale prices"). CHECK 11(j). Correction to this record: an earlier version of this row said that the first draft had misquoted CH with "the market-clearing price". That was my error in reading a search result. CH l.243 has those words; the second referee caught it (N8) and the quotation has been restored. |
| M7 | Provenance tags do not separate source from deduction. | Accepted. §1.3 states the convention correctly. New [deduction] paragraph "The clocks in the identity" split from KP's three clocks, with KP's own conjecture reported; tags added to "A level is not an alpha", "What ownership predicts", "Capacity", "The practitioner's list, re-read", eq. (20), eq. (23), the fragility mapping, the horizon qualification. §4.5 lists the deductions that were not checked numerically. |
| M8 | "Checked" in Table 9 covered checks made when F2 was drafted by the same system. | Accepted. Four grades defined in §4.3. Re-checked for this survey against publishers' abstracts (Crossref, NBER): McLean–Pontiff, Cohen–Frazzini, Mitchell et al., von Beschwitz et al., Brav et al. 2008, Haddad et al., Wardlaw, Gabaix–Koijen (aggregate figure), Bordalo et al. (direction), Brown et al., Lou–Polk. "Checked earlier": Bordalo's two figures, stock-level multipliers, Barber et al., Antón et al., Berk–van Binsbergen. §4.4 says the no-discrepancy finding is not independent for F1 and F2. §1.2 now also discloses that F2 was revised after its drafter had read A6 and A6.2 (the two essays uploaded earlier are byte-identical to them). |
| M9 | Sign of q_impl asserted; ex post relation is in Clarke, de Silva and Thorley. | Accepted. §3.6 attributes the ex post relation to Clarke et al. (abstract re-read) and says the two studies are consistent with q_impl < 0 only if managers' forecasts called for holding, and cannot separate it from low IC on exits. |

## Minor

| # | Disposition |
|---|---|
| m1 | §3.2 notes CH's printed 0.15–0.25 and what it corresponds to; row added to Table 10. |
| m2 | "three sections earlier". |
| m3 | CH quotations restored in full ("in the market"; "orthogonal to characteristics"); Table 10 records that latent demand alone is 80.8%, the three grouped items 87.8%, and that CH's two figures do not sum to 100%. |
| m4 | KP's own wording used (larger than every explanatory figure in its review; "loose"). |
| m5 | All four diagnostics reported with their numbers. |
| m6 | F2's "later papers dispute" kept in the Martineau row. |
| m7 | News-day figure credited to the published abstract. |
| m8 | Table 7 split into disagreements between sources and points left unconnected within a source; impact-law and beauty-contest rows rewritten. |
| m9 | Table 4: A6 and A6.2 Knowledge "W, E". |
| m10 | §3.1 says the level-plus-change form of double counting is the survey's own observation. |
| m11 | §1.1, §1.3, §2.4 corrected (five essays; three master equations; themes by document type; who cites which Marks and Steinhardt source; 2021 edition). Three bibliography entries added. |
| m12 | §1.2 and §2.2 state the F1/F2 difference. |
| m13 | Exclusion footnotes list exact names from a fresh listing of the folder; footnote marks separated. |
| m14 | Collisions removed: J names; no varsigma in the proof of Prop. 3.3; positions n_{i,t}; differences written out; Delta_CH, kappa_{CH,h}, kappa_A6; horizon h in A6's formulas; volume V-script; per-signal share rho_(j); "tau · a^2"; one definition of nu_h; Morris–Shin target v-hat. Table 3 extended. |
| m15 | Jargon defined where used (exclusion restriction, surrogate paradox, perfect prognosis, teacher, negative stub, constant-gain filter). "Design responses" cut to four rules, with rule (ii) worked through Table 5. |
| m16 | A6.2's retailer example used in the inverse-problem paragraph. |
| m17 | Cor. 3.1 restated through the position identity; active positions cancel state by state. CHECK 1. |
| m18 | Sign condition for kappa_rho − kappa stated in §3.2 and Table 6. CHECK 11(i). |
| m19 | Failure case added after Prop. 3.4 (view −0.33, expected price change +0.07). The numbers differ from the referee's suggestion because a different signal was used; CHECK 11(g). |
| m20 | Remark 3.6 marked optional and confined to first order. |
| m21 | Example 3.3 added, with the KPI case in chain terms. |
| m22 | Table 9 retitled "principal findings"; rows added (Johnson–Kim–So, Christensen et al., Dessaint et al., Brown et al., Lou–Polk, Barber et al.). |
| m23 | §3.5 says eq. (27) and Prop. 3.7 are reduced forms outside Assumption 2.1, with F2's wording. |
| m24 | Table 4 placed at the end of Section 2; Figure 2 after Prop. 3.9; Tables 7, 10, 11 flow with the text; §1.1 cites KS §§4.1–4.2. |
| m25 | Magnitudes of published findings collected in Table 9; §3 points to it. |

## Not adopted as suggested

- Remark 3.6 (information-theoretic reading) was kept, marked optional, because the user asked for exploratory integration; its claim is now limited to first order.
- The bibliographic row of Table 10 was kept: it records slips in the sources that the author of the book will want to correct.

## Round 2 (focused re-review)

Report in `review_round2.md`, on the revision frozen at 48 pages. Verdict: ready after minor
corrections. C1, M1 to M6, M8, M9 judged resolved (some with residues); M7 partly resolved.
One new major finding (N1) and twelve minor ones.

| # | Finding | Disposition |
|---|---|---|
| N1 | Remark 3.5 said IC_h^2 rises with the horizon; for a fixed fact with persistent pressure it need not. | Accepted. The remark now says the recognition share rises and the news share need not, gives the reason (news variance bounded by 1/tau_m in Prop. 3.9, growing like h in eq. 28), the threshold tau_m/iota > 2/|ln phi| for the news share to rise from the start, and the corrected advice (hold to the horizon that maximizes rho_h nu_h). Row added to Table 11. CHECK 12, CHECK 14(a). |
| N2 | §4.2: calibration of the live score is testable from KS's v_D, c_D, fails, and is not needed. | Accepted and taken further. "Reported" now gives v_D, c_D, the chart slope and the size of the pooled row. The implications are restated in correlations only, which need no scale: corr(X,N) = (r/b) sqrt(1 − omega) ≤ 0.036; corr(X,W) = [a − (r/b)(1 − omega)]/sqrt(omega) ≤ 1 gives omega ≥ 0.16 (and omega ≤ 1 − b^2); removing the whisper gives r/sqrt(1 − corr(X,W)^2), which ranges from 0.018 to 0.48 over the admissible omega and equals 0.061 at the Bayesian plug-in member (omega = 0.176). The earlier statement that 0.061 is the least that stripping delivers was true only inside the calibrated two-signal family and has been withdrawn. The referee's 0.063 was not adopted: it is the correlation of the innovation part alone of a two-signal Bayesian member, a different operation from projecting the whisper out of the existing score, which gives 0.029 for the same member (the referee confirmed this in the addendum and withdrew the figure). Loadings are given separately with the scale moments (0.021 raw, 0.016 recalibrated; slope of O on X 0.74). CHECK 13, CHECK 14(b), with a Monte Carlo member at omega = 0.30. |
| N3 | (K1): misweighted information cannot be moved into the analyst's signal. | Accepted. "Neglects" only; misweighting stated as a case in which (K1) fails and Sections 3.2–3.3 do not apply. |
| N4 | Constant-gain case is not an instance of Prop. 3.4 beyond one period; gain not given. | Accepted. The gain formula is given; the text says the share is of the market's error about the current state, that condition (ii) fails for a payoff several periods ahead, and that the constant share is the R^2 about next period's state. Per-signal share redefined as a share of the remaining error. §1.3, Table 2 and Table 7 qualified. CHECK 14(d). |
| N5 | Mean formula needs normal shocks. | Accepted. General form with E|z|/2; the normal case as the instance. CHECK 14(c). |
| N6 | §1.3 sentence and three table rows not updated. | Accepted: §1.3 conditioned; Table 3 rows for kappa, the recognition share and xi; Table 2 definition of xi. |
| N7 | Lou–Polk is also reported by CH. | Accepted in the text and in Table 9. |
| N8 | CH does say "the market-clearing price". | Accepted. Quotation restored; qualification (3) now says the conflation is in the introduction's "see also" and that the dossier is correct. Record corrected above. |
| N9 | Dessaint et al. does not support a growing whisper. | Accepted. Paragraph retitled "Data and the whisper"; the two findings are said to move omega in opposite directions and to agree on a higher market precision for near-term numbers. |
| N10 | CH's IC range is not reproduced by one transfer coefficient. | Accepted in §3.2 and Table 10. |
| N11 | Remaining provenance gaps. | Accepted. Tags on "How the two assumptions fit together", "Three readings of one equation", "The inverse problem and identification", and the two untagged paragraphs of §4.2; convention sentence scoped to Sections 2–4, with examples covered; §4.5 lists eq. (20) and the fragility mapping among the unchecked; Table 11 has rows for the recognition profiles with eq. (23) and for Remark 3.5; the sign rule and the CH range remark are marked as the survey's. |
| N12 | "No strategy has that, so the product was never attainable." | Accepted. The conclusion now rests on KP's argument. |
| N13 | Small items. | Accepted except as noted: "three master equations"; "no essay cites another"; note on numeral subscripts and on n; Position row in Table 3; four uses of kappa; "metaorder" defined and CH's own citation used; KP §§3–5; F2's sentence quoted exactly; Figure 1 label; index-effect row without the guess; pointers to the provenance caveat in §2.2 and §2.3; the second copy of the macro file in footnote 4. Not changed: the symbol for the accuracy of a binary signal stays local to the paragraph that defines it. |

## Addendum to round 2 (targeted check of the corrections)

The rewritten "Illustrative implications" of §4.2 and the rewritten Remark 3.5 went beyond what
round 2 had reviewed, so they were sent back to the same referee with seven of the corrections
for spot-checking. The addendum is at the end of `review_round2.md`. Verdict unchanged: ready
after minor corrections. The restatement of §4.2 in correlations was found correct, and the
spot-checked corrections faithful. Six one-clause corrections were requested and all were made.

| # | Finding | Disposition |
|---|---|---|
| A1 | The lower bound on omega needs corr(X,W)^2 + corr(X,N)^2 ≤ 1, not corr(X,W) ≤ 1 (0.1639, not 0.1637). | Accepted in the text and in Table 11. CHECK 14(b) now solves the correct condition and confirms that the correlation with the whisper removed equals corr(N,Y) = 0.48 at the bound. |
| A2 | "Better benchmarking" claimed more than the projection shows. | Accepted. The text speaks of removing the priced part from this score and says that a forecast rebuilt to target the innovation is a different object. |
| A3 | Both loadings cannot be the information share. | Accepted. Only the recalibrated loading would be kappa for a Bayesian forecaster who knows the whisper. |
| A4 | Remark 3.5: the optimum of rho_h nu_h / h was misplaced. | Accepted. Under eq. (21) the optimum is no longer than the half-life of recognition; wording as proposed. CHECK 14(a): no violation in 20,000 random draws. |
| A5 | The threshold 2/|ln phi| is exact only in continuous time. | Accepted. "About", with 2 phi/(1 − phi) for whole periods; both checked. |
| A6 | KP "suggests"; it does not "supply the argument". | Accepted. |

No finding of either round remains open. The final build was made after these edits.


## Round 3 (revision of 27 November 2026 on the fundamental law)

The reader objected that IR ≈ TC·IC·√BR, which the first version took from [CH] and [F2] as the
bridge between a forecast and a book, is not generally true, supplied a note, and asked that
theory based on the law be removed or heavily qualified after analysis from first principles.
The survey was revised (new Proposition 3.8 and the passages listed in `evidence_notes.md`) and
the revision was sent to the same referee, with the note, the corpus and the first version.
Report in `review_round3.md`. Verdict: ready after minor corrections; the new mathematics is
correct; no critical finding; four major and twenty-two minor findings.

| # | Finding | Disposition |
|---|---|---|
| M1 | §4.2 attributed the survey's own conversions into ratios to "the sources". | Accepted. The text now says that the KPI notes make no such conversion, that [CH] would, and that the two conversions are the survey's. |
| M2 | "The midpoint of an interval and not an expectation" (§4.2) and "a prediction only for someone with a reason to believe that q = 0" (§2.5) misstate the note, for which the product is the mean, and undercut the reading of the reported q as structure. | Accepted. §2.5: the product is the mean of the uniform law, with a spread more than twice the product; the note's concentration remark; the inference about structure marked as the survey's. §4.2: the product is the centre of a wide feasible interval and exact only when q = 0; the reported q is about twenty standard errors from zero on independent events, six if a tenth are independent. CHECK 17. |
| M3 | The feasible range is stated in [KS, §2.2]; the paragraph credited it to the note alone. | Accepted. Tag and text credit [KS, §2.2] with its interval and its caution; the note is credited with the distribution on the interval and the ratio coefficient. |
| M4 | The statement of when the law holds defined the paper book with the true covariance, contradicted its own example, and did not say that a noisy but calibrated forecast satisfies it. | Accepted. The paper book is what her forecasts and her risk model call for; the law holds when it is the optimal book, as it is with complete forecasts and a correct risk model; "complete does not mean accurate", with the analyst of Assumption 2.2 as the example; the overlay also earns nothing on average when unrelated to what the paper book misses. §1.3, the caption of Figure 2 and Table 10 follow. CHECK 17 (calibrated, miscalibrated with a cap, override). |
| m1 | Tags of Proposition 3.8; tie (29) to identity (9). | Accepted: (a) [source], (b) [reconstruction], the bound [deduction]; one sentence after the proof. |
| m2 | Say what is conditioned on. | Accepted: "All of these are conditional on 𝓘"; the mean of IR*² in the definition of an attainable ratio; "over time" in the regression reading; the note's true alphas "taken as of what she knows". |
| m3 | The budget numbers relabelled as attainable ratios are first-order; exactly the mean of IR*² is K/τ_m for every J. | Accepted. [F2]'s numbers are given as [F2]'s; the exact statement is added as a deduction; the capacity paragraph says that the attainable ratio does not depend on J. CHECK 17. |
| m4 | √J·IC̄ needs positions that net to zero in units of risk. | Accepted. |
| m5 | "No count of bets summarizes the attainable ratio" overstated. | Accepted, in the short form "the number of names is not a breadth". |
| m6 | 0.18 should be 0.19. | Moot: the remark was left out (see below). |
| m7 | Table 11 row for Prop. 3.8 mislabelled and out of order. | Accepted: relabelled, moved before the row for Prop. 3.9, realized shares cut. |
| m8 | Notation collisions. | Accepted: cor(·,·) for books; TC* named; J for the count of bets; positions written ŵ_nσ_n; "transfer" and "information" coefficient spelled out; no T for years. Not changed: bold w for a book; the hat on the analyst's alphas is explained where §3.6 introduces it, not in the notation table, which has no room left on its page. |
| m9 | "Attainable", "paper book", "book" used before definition. | Accepted: glosses at first use in §1.3 and §3.2; "Throughout" in §3.6; the paper book defined before the proposition. |
| m10 | "A transfer coefficient above one" beside a TC that cannot exceed one. | Accepted (reworded as the note's ratio of the two books' ratios). |
| m11 | Untagged paragraph; status of the added literature. | Accepted: tag added; the basis of the statement about Clarke et al. and the status of Qian–Hua and Ding–Martin stated in the text. A row in Table 9 was not added, for space. |
| m12 | The downstream factor is a share. | Accepted in §1.3, §3.7 and the caption of Figure 2. |
| m13 | Table 7 row. | Accepted: "Both; they answer different questions", the conditions, and [CH]'s own 1.6. |
| m14 | Table 10: "conditions of Section 3.6". | Accepted. |
| m15 | The two studies of exits; [CH]'s reading. | Accepted. The paragraph now derives the overlay of a sale and says what each study shows; the algebra was checked numerically here and by the referee. |
| m16 | "Limits bind where skill is highest". | Accepted (reworded). |
| m17 | Rest "not true in general" on Prop. 3.8 as well. | Accepted. |
| m18 | The note requires an observed intermediate variable. | Not taken up (optional; space). |
| m19 | Revision history in a course reading; restore the abstract clause. | Accepted. |
| m20 | The note is undated. | Accepted. |
| m21 | Sections that use the note. | Accepted, then corrected as A1. |
| m22 | Optional additions. | Not taken up (space). |

### Addendum: targeted check of the corrections

The corrected draft was sent back to the same referee (frozen copy, diff since the reviewed
copy). Verdict: ready for teaching, subject to three small corrections that need no further
review. All four major findings corrected faithfully and correctly; every new formal and
numerical statement reproduced.

| # | Finding | Disposition |
|---|---|---|
| A1 | §1.2 listed two sections that rely on the note's results without naming it. | Accepted, wording as proposed. |
| A2 | Table 11 row: a leftover phrase; say which pair agrees by design. | Accepted. |
| A3 | "[KP, §2] gives a separate reason" reopened an inference removed after round 2. | Accepted: "gives a reason". |
| A4 | "Which takes complete forecasts and a correct risk model" overstated necessity. | Accepted: "as it is with". |
| A5 | ŵ defined as the paper book and then used for any other book. | Accepted in (b) and in the paragraph on exits. |
| A6 | It is the closing that lowers the coefficient. | Accepted, wording as proposed. |
| A7 | A two-line trace of the remark that was left out. | Accepted, after eq. (32). |
| A8 | Trivia (bibliography note, Table 7 wording, a comma splice, working notes). | Accepted; `evidence_notes.md` rewritten. |

After A1 to A8 the PDF ran to 51 pages. It was brought back to 50 by rewording three sentences
without change of content (Proposition 3.8(a) now ends "so no book does better than IR*";
part (b) and the sentence on the ex post relation were shortened) and by dropping the row of
Table 11 on the range of a product, whose computation stays in CHECK 16. These last edits were
not sent back to the referee.

### Left out to keep within 50 pages
The optional information-theoretic remark of the first version; the closing list of corpus
documents (folded into Section 1.2 and Table 1); a new remark on what the product rule buys and
costs (one sentence kept after eq. (32); computation in CHECK 16); a fifth measurement in §4.6
(the intercept of the held book on the paper book); the referee's optional m18 and m22. Each can
be restored if the page bound is relaxed.

No finding of round 3 or of its addendum remains open.
