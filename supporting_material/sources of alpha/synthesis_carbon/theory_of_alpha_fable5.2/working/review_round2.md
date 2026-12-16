# Referee report, round 2: focused re-check of the revision

**Paper:** "An Integrated Theory of Alpha in Fundamental Investing", revised (21 pages; `theory_of_alpha.tex`, 1,298 lines).
**Date of review:** 27 November 2026.
**Scope:** the passages that changed since `working/draft_before_review.tex`, as listed in the request and in `working/review_record.md`. Unchanged text was not re-reviewed, with one exception that I flag (Finding 5).
**Read:** the revised source in full, the diff against the draft, `review_record.md`, the new CHECK 2 and CHECK 10 of `verify_theory.py`, `checks_output.txt`, and the revised PDF (Tables 1, 2, 4, 5 and Figure 2 inspected as printed).
**My computations:** `/home/claude/theory/review_scratch/round2_checks.py` and `round2_checks_output.txt`. I also ran a copy of the author's script in `review_scratch/author_rerun/`; its output reproduces the stored `checks_output.txt` exactly.

Line numbers are those of the revised `.tex`. Marks: **[C]** verified by my own computation; **[D]** re-derived by hand; **[R]** read only.

---

## 1. Readiness judgment

**Ready after minor corrections. There are no major findings.**

All four major findings of round 1 are resolved, and the resolutions are correct: the estimator table now states what each row recovers and when, the horizon statements are confined to the calibration with the two limits given, uniform recognition is assumed in the open with its generalization, and the abstract's account of who pays agrees with Proposition 3.1. The revision introduced no major error. It left seven small corrections, each a clause or a sentence. Two of them are statements that are false as written (Findings 1 and 2), and three are statements that are incomplete (Findings 3, 4 and 6).

---

## 2. The seven items of the request

| Item | Verdict |
|---|---|
| 1. Table 5 and "Measuring knowledge against a published consensus" | Every row now recovers its term under the stated conditions, and the conditions are right [C, D]. The pressure row is correct: the autocovariance is −δ_h²σ_Ψ², and two horizons do give φ and σ_Ψ, uniquely [C, D]. Two wordings in the kappa-hat row need tightening (Finding 7). |
| 2. "How the shares move with the horizon" and Implication 5 | Both limits are correct as written, and so is the statement about the intermediate peak [C, D]. One sentence in the new paragraph is not general (Finding 2). One sentence of Implication 5, carried over unchanged, is not general either (Finding 5). |
| 3. Assumption 2.2(c) and its row in Table 2 | Correct: her own rate replaces ρ_h in (10), and the first term of (11) is multiplied by (ρ_{Q,h}/ρ_h)² exactly [C, D]. The row omits that the second term of (11) moves too (Finding 4). |
| 4. Assumption 2.4, the text after it, and the sentence after Corollary 3.1 | Theorem 3.2 now rests on stated assumptions, apart from three independence statements that are plainly intended and not written (Finding 1, last paragraph). The sentence about a valuation built from the price is correct [C]. The new reading of her own error conflicts with 2.4(c) and falsifies one sentence (Finding 1). |
| 5. Definition 2.1 and the three properties | Correct. One clause of the calibration property claims too much (Finding 6). |
| 6. "Alpha against which benchmark", and the paragraph after (12) | The benchmark formula and the variance are correct [C, D]. "The decay term then leaves (10)" is incomplete (Finding 3). The paragraph after (12) is correct and treats the fundamental law as the reader asked. |
| 7. Table 2 rows, abstract, one-sentence claim, Implications 3, 4, 6, 7, Examples 3.1 to 3.3, Tables 4 and 6, Section 4.4 | All correct as revised, with the exceptions in Findings 4 and 8 [C for the numbers; R for Table 6]. |

Detail for item 1, the pressure row. From 1.6×10⁷ simulated pairs of adjacent returns I recover φ⁶ = 0.485 (true 0.50), σ_Ψ = 1.47 (true 1.50) and ν_12 = 0.938 (true 0.937) from horizons 6 and 12, and φ = 0.887 (true 0.891) from horizons 3 and 12 [C]. Uniqueness holds because (1−φ^{h₂})/(1−φ^{h₁}) is strictly increasing in φ for h₂ > h₁ [D, C].

The row is right in the model, but the signal is weak, and the Conditions column could say so. In the calibration the autocorrelation of adjacent returns is −0.039 at twelve months and −0.022 at six [D], so the estimate needs a large cross-section.

---

## 3. Findings

### Finding 1 (minor). The new reading of her own error conflicts with Assumption 2.4(c), and it makes one sentence false

**Where:** l.332–334 ("her own error then contains her mistakes and also whatever the market knows that she does not") and l.340–342 ("the expected payoff given what the market knows and her view is m_t + x_t").

Theorem 3.2 is correct under Assumption 2.4(b) to (e) as now written [D]. With a diffuse prior about m_t, the gap and the pressure estimate are sufficient, even when her own error is correlated with a part of m_t. The difficulty is in the interpretation.

1. If her own error contains something the market knows, then someone who knows what the market knows would strip it out. So E[N_t | what the market knows, d_t] is not βd_t. Evidence [C]: let 27 of her error variance of 36 be market knowledge she lacks. The slope of N_t on d_t is 0.199 (β = 0.20), as the paper says. Given the market's knowledge it is 0.50 on d_t plus that knowledge. The sentence at l.340–342 held in the draft, where her error was independent of everything the market knows. It does not hold under the new reading.
2. If a bounded piece of market knowledge is all that separates her from m_t, her prior about m_t is proper, with that variance. Assumption 2.4(c) then fails by construction, and (10) is not her conditional expectation. Evidence [C]: in the same example the gap alone gives IC² = 0.0149, and her valuation and the price used separately give 0.0227. When m_t also has a diffuse component independent of the rest, the weight on the level of her valuation is 0.00003 and (10) is exact.

**Revision.** Either of two.
- Keep the new reading. At l.341 write "given the market's belief m_t and her view". After l.334 add: "Assumption (c) then requires that she be uninformed about the level of m_t for another reason. If the market's extra knowledge is all that separates her from m_t, her prior about m_t is proper, the row for (c) in Table 2 applies, and her valuation and the price enter with separate weights."
- Or restore "her own error is independent of everything the market knows" and replace the sentence at l.332–334 with what (b) and (c) then describe: her valuation follows the market's belief except for what she has found and her own error, and in case (b) she has not worked out what the market believes about the part she has researched.

Three independence statements used in the proof are intended but not written: Q_t and e_t are independent of the news and the flows to come, and e_t is independent of N_t − Q_t. One clause in (b) and one in (c) would state them.

### Finding 2 (minor). "In between the news share ν_h is not monotone" is not a general fact

**Where:** l.633–640. The paragraph opens "Three facts are general" and then makes four statements.

The first three are correct [C, D]: ρ_h rises; as h goes to zero the shares of noise and flows are in the proportions σ_N²/H_ρ to 2|ln φ|σ_Ψ² (0.9413 and 0.0587 in the calibration, with truth and decay vanishing); as h grows truth's share tends to σ_N²/(σ_N²+2σ_Ψ²) (0.9569). "Sixteen times faster" in the calibration paragraph is right: the ratio is 16.03 [C]. The statement about the intermediate peak is right.

The fourth is false as a general statement. With news at a constant rate, ν_h rises at every horizon when H_ρ|ln φ| ≥ 2, and it falls before it rises otherwise [D]. Evidence [C]: in 4,000 random draws of (H_ρ, half-life, σ_Ψ²/σ_N²), ν_h was monotone in 1,524, and the criterion H_ρ|ln φ| ≥ 2 classified all 4,000 correctly. Example: H_ρ = 24, half-life 2, σ_Ψ = 4 gives ν_h = 0.299, 0.349, 0.514, 0.652, 0.723, 0.750 at 1, 3, 12, 36, 120, 600 months. The calibration has H_ρ|ln φ| = 1.39, so there ν_h dips.

**Revision.** "In between, the news share ν_h rises throughout when H_ρ ≥ 2/|ln φ| and otherwise falls before it rises, as in the calibration, where 2/|ln φ| is 17.3 months. When recognition is fast and pressure is large and persistent, truth's share ρ_hν_h peaks at an intermediate horizon." Change "Three facts" to "Four facts", or drop the count.

### Finding 3 (minor). Against the conditioning benchmark, δ_h leaves (10) in two places, not one

**Where:** l.877–882 ("The decay term then leaves (10) and (11)").

For (11) the sentence is exact, and the variance ρ_hσ_N² + δ_h(2−δ_h)σ_Ψ² is right [C: 52.11]. In (10), decay enters twice: as −δ_hΨ-hat and as δ_hσ_e² inside c_h. Against a benchmark that conditions on pressure, her alpha is ρ_hσ_Q²(s_t − m-hat_t)/(σ_Q²+σ_a²+σ_e²) [D]. A reader who removes only the last term of (10) keeps the wrong coefficient. Evidence [C], half the pressure identified: regression of the pressure-adjusted return on (s − m-hat, Ψ-hat) gives 0.097 and 0.002; the formula above gives 0.0976; c_h of (10) is 0.1159.

**Revision.** "In (10) δ_h is then set to zero, inside c_h as well as in the last term, and the decay term leaves (11)."

### Finding 4 (minor). With a rate of her own, the second term of (11) changes as well

**Where:** Table 2, row 2.2(c), l.444–447.

The factor on the first term is exact [C: 0.03372 in both, with her part recognized in full]. But when parts are recognized at different rates, truth's share of the return is no longer ν_hρ_h and noise's is no longer ν_h(1−ρ_h). Evidence [C], same case: truth's share is 0.515 against ν_hρ_h = 0.468, and noise's share is 0.422 against 0.468. The term in κ_η is therefore about a tenth smaller than (11) gives.

**Revision.** Add: "The shares of truth and noise in the return are then sums over the parts, and the second term of (11) uses the noise share so computed."

### Finding 5 (minor; carried over, not raised in round 1). "Favors short horizons because ρ_h is concave" is not general

**Where:** Implication 5, l.1012–1014. The sentence is unchanged from the draft. In round 1 I checked it only in the calibration, where the maximizer is one month. I raise it now because it is the same kind of statement as round 1's Finding 2 and sits in a passage I was asked to re-check.

Concavity makes ρ_h/h fall, but ν_h can rise fast enough to offset it. Evidence [C]: with σ_Ψ = 10, H_ρ = 100 and a half-life of 0.15 periods, ρ_hν_h/h is largest at 82 periods; with σ_Ψ = 5, H_ρ = 36 and a half-life of 0.5, at 21 periods. In 3,000 random draws the maximizer never exceeded H_ρ, and it exceeded half of H_ρ in 24%. The reference survey's Remark had the correct statement.

The rest of the reworded Implication 5 is correct, including "the longest horizon she can hold when pressure is small, and an intermediate one when recognition is fast and pressure is large and persistent" [C].

**Revision.** "...and maximizes ρ_hν_h/h. With news at a constant rate the best horizon is then no longer than H_ρ: the shortest available when pressure is slight, and close to H_ρ when fast-decaying pressure dominates short-horizon returns."

### Finding 6 (minor). Multiplying by the calibration slope corrects the scale of stated alphas, not their composition

**Where:** Definition 2.1, first property, l.379–381 ("multiplying by the slope corrects them").

Evidence [C]. Stated alphas three times too large: slope 0.332, and slope times stated equals alpha (correlation 1.000). Stated alphas that use the raw view unshrunk, ρ_hd_t − δ_hΨ_t: slope 0.280; slope times stated has a correlation of 0.759 with alpha and an IC² of 0.0183 against alpha's 0.0319.

**Revision.** "...and multiplying by the slope corrects their scale. A forecast that weights the components wrongly stays wrong after rescaling."

### Finding 7 (minor). The kappa-hat row and its paragraph: what is estimated, and when it overstates

**Where:** Table 5, l.1139–1142; Section 4.2, l.1172–1199.

The paragraph is now correct: v is declared to be the reported number, ψ is introduced and cancels, the overstatement of 0.25 against 0.19 is stated, and the scale-free form is given [C in round 1: 0.200 at ψ = 1 and ψ = 0.4; 0.251 and 0.187 in the author's CHECK 10]. Three points remain.

1. Since v is the reported number, the κ estimated here is her information share about that number. It is the term that governs her alpha over the release, not her information share about the payoff. The row sits directly under "Information share κ" and reads as a second estimator of the same quantity. Say which it is.
2. "Otherwise it is a loading that overstates κ" is true for a calibrated forecaster who cannot tell what is priced. For a forecaster who knows what is priced and is off in scale, the covariance form errs in either direction, and τ·r_FS² is still right [C in round 1: 0.399 against 0.1995 for a forecast doubled]. Write: "For a forecaster who cannot tell what is priced it is a loading that overstates κ. For a forecast off in scale, use the correlation form."
3. At l.1176, "W = m − m^pub": say that m is the market's expectation of the number.

### Finding 8 (minor). Small items in the changed passages

- **Table 4, Theorem 3.1 row** (l.1074–1079). "The two limits of the shares, 0.941 and 0.957, in both" are evaluations of (8) at extreme horizons (CHECK 10), not quantities computed from the simulated paths, which is how the row describes its computation. Move them to a row of their own or say "formula (8) at h = 10⁻⁴ and 10⁶".
- **Table 2, row 2.3** (l.451). "The carry of λu_t per period": the holder earns −λu_t. Write λ|u_t|.
- **Table 6, Brown et al.** (l.1259–1260). The model has one aggregate inelastic position, so "correlated across holders" is not what Assumption 2.3 rules out. It rules out selling that depends on the state. Write "Selling by crowded holders depends on the state, which the independent normal shocks of Assumption 2.3 rule out."
- **Working output.** CHECK 9 still prints an attainable ratio of 0.51 (from the unrounded IC²). The paper now prints 0.50 from the displayed inputs, which is right [C: 0.504]. Harmless; align the script so the two agree.

---

## 4. New errors, new undefined terms, and the notation changes

**New errors introduced by the revision:** two, both small. The sentence at l.340–342 (Finding 1) and "ν_h is not monotone" (Finding 2). Findings 3, 4 and 6 are new statements that are incomplete. I found nothing else.

**New undefined terms:**
- ρ_{Q,h} is defined where first used (Table 2) but is absent from Table 1.
- σ_{a,n} in Implication 6 (l.1025) is not defined: her error variance on name n.
- "Attainable ratio" (Implication 5, Example 3.3) is still not defined in a sentence. The new paragraph after (12) calls the sum "the mean of a squared ceiling", so one clause would do: "the attainable ratio is the root of E[IR*²]".
- m in Section 4.2 (Finding 7, point 3).

**Notation changes [C, by search of the source]:** q_i, w-perp, r_FS, r_SY, r_FY and χ are applied consistently. No instance of the old capacity weight w_i, the overlay d, the correlations a, b, r, the flow response k, or the precisions τ_a and τ_m remains in the paper. τ now denotes only the exchange rate. The working script still uses the old labels in its printed output, which does not matter for the paper.

**The items kept against my suggestion.** I accept all three. The scope footnote is now one footnote that states exclusions. The sample is five sentences, labeled an illustration, with the caveat that it validates nothing. The subscript in ε_a beside the capacity a_i is unambiguous in context.

**Build [C]:** 21 pages; LaTeX and BibTeX logs show no warnings; 27 entries, 27 distinct keys cited, none unresolved; no "??" in the PDF. Tables 2 and 5 are legible as printed. Table 6 no longer splits the list of Section 4.4.

---

## 5. Round 1 findings: status

| Round 1 finding | Status |
|---|---|
| 1 Estimator table (major) | Resolved. Residue: Finding 7. |
| 2 Horizon statements (major) | Resolved. Residue: Findings 2 and 5. |
| 3 Uniform recognition (major) | Resolved. Residue: Finding 4. |
| 4 Abstract, who pays (major) | Resolved. |
| 5 Theorem 3.2, unstated conditions | Resolved formally. Residue: Finding 1. |
| 6 Stated and correct alpha | Resolved. Residue: Finding 6. |
| 7 Table 2 entries | Resolved. Residue: one sign (Finding 8). |
| 8 Implications | Resolved. |
| 9 Fundamental law | Resolved. |
| 10 Resolution | Resolved. |
| 11 Worked numbers | Resolved [C: 0.468 × 0.018 = 0.0084; 0.504; $0.70; $1.00; Figure 2 widths 1.90, 0.48, 7.62]. |
| 12 One-sentence claim | Resolved. |
| 13 Practitioner's list; benchmark | Resolved. Residue: Finding 3. |
| 14 Section 4.2, v and ψ | Resolved. Residue: Finding 7. |
| 15 Table 6 | Resolved. Residue: one gloss (Finding 8). |
| 16 Baggage | Resolved; the two retained items are acceptable. |
| 17 Table 4 | Resolved. The new CHECK 2 is an exact backward induction over 110 nodes with no assumed form [R for the code; its output reproduces]. Residue: one row description (Finding 8). |
| 18 Notation | Resolved. Residue: Section 4. |

---

## 6. What I verified and what I only read

**By my own computation [C]:** the autocovariance identity at three horizons and the recovery of φ, σ_Ψ and ν_h from two; both limits of the shares and the ratio of sixteen; the monotonicity criterion for ν_h; the maximizers of ρ_hν_h and ρ_hν_h/h; the factor (ρ_{Q,h}/ρ_h)² and the shares of truth and noise under unequal rates; the alpha and IC² against the conditioning benchmark with pressure partly identified; the two readings of her own error in Finding 1; the two cases of the calibration slope; the arithmetic of Examples 3.1 to 3.3 and of the illustration; the agreement of Table 4 with `checks_output.txt` and the reproduction of that file from the script; the search for old notation; the build.

**By hand [D]:** sufficiency of the gap under Assumption 2.4(b) to (e); the alpha against the conditioning benchmark; the limits; the criterion H_ρ|ln φ| ≥ 2; uniqueness of φ from two horizons; the autocorrelations of −0.039 and −0.022; the limit argument for investor A in 2.4(a).

**Read only [R]:** the code of the author's new CHECK 2 and CHECK 10; the reworded glosses of Table 6, including "the same paper puts it near one for a single stock", which the paper itself marks as not rechecked; `review_record.md`.
