# Referee report, round 2 (focused re-review): "Fundamental Alpha as a Chain of Transfers"

Draft reviewed: `/home/claude/synth/review2_draft/` (48 pages). The SHA-256 of every source file and of the PDF was the same at the start and the end of the review; I edited nothing there.

**What I did.** I read the revised LaTeX in full, the round-1 report and the author's record, and all seven sources again. I diffed the two drafts word by word to find every changed passage. I re-derived the changed mathematics by hand and checked it with my own code (`work/review2/r2_checks.py` and `r2_horizon.py`, outputs alongside, cited as S1–S12 and H). I audited every quotation against the sources (`quote_audit_r2.py`), inspected rendered pages 2, 19, 31–33 and 42, and read the build log (no overfull boxes, undefined references or BibTeX warnings). I made five literature checks on the web (section 6). Equation numbers are those of the compiled PDF.

**What I could not verify.** Who drafted F1 and F2, and when A6 and A6.2 were read. The file names in the device folder (I had no access; I compared the footnotes with the upload snapshot only). Whether the rows of Table 9 marked "Checked" were re-checked, beyond the three I checked myself (Brown et al., Wardlaw, Greenwood–Sammon). The tables of the published Greenwood–Sammon article.

---

## 1. Round-1 findings C1 and M1–M9

| # | Status | Location in the revised draft | Evidence |
|---|---|---|---|
| C1 | **Resolved**, two residues | Prop. 3.3, last three sentences and end of proof (`sec3_solutions.tex` l.339–342, 361–365); Table 5, last column; text after Table 5 (l.397–412); abstract (`survey.tex` l.83–85); Fig. 2 caption; §3.7 (`sec3b` l.262–265); Table 6 row 1; §4.2 (`sec4` l.77–90) | γ_N = τ·a² = ra/b holds for any calibrated forecast; the loadings are κ, κ and k₀ = a₀²; the factor (1−ωa₀²)/(1−ω) equals k₀/κ identically. S3: 100,000 random parameter draws, no violation; Anderson calibration 0.25 against 0.20, blind R² about N of 0.1875. Residues: §1.3 l.140–142 and Table 3 l.253 (N6). |
| M1 | **Resolved** | `sec4` l.92–106 | γ_W ≤ 1 is stated. The bound 0.176 and the stripped correlations 0.0610, 0.0639, 0.0875, 0.1237 reproduce from an explicit calibrated family that matches (a, b, r) at each ω (S10). The comparison is now in IC units. See N2 on the scale of the live score. |
| M2 | **Resolved** | `sec4` l.108–119; Table 7 | The breadth is a stated range; KP's 2,500 is cited as one quarter (KP l.438–439). 0.36–1.60 and 4.3–19.1 reproduce (S10). One unsupported sentence remains (N12). |
| M3 | **Resolved** | abstract; §1.3 l.127–144; Prop. 3.9; eq. (31); Fig. 2; Table 6; Remark 3.4 | One statement throughout: IC_h² = κ·ϱ_h·ν_h, with τ and TC as end factors that are not variance shares. Eq. (31) is now in squares. Chain law re-derived and simulated (S9). Nit: §1.4 l.174 still lists five "links". |
| M4 | **Resolved**, two slips | `sec3b` l.86–111; Table 7 row 2 | The mean under one-sided amplification is −[g/(1−g)]·E\|z\|/2, which is the printed formula for normal shocks (−0.266σ at g = 0.4; S7). Both halves of Brown et al. are reported and match the abstract. Slips: N5, N7. |
| M5 | **Resolved**, one loose claim | `sec2` l.183–205, 224–226; `sec3` l.298–306; Table 2 | The special-case argument is correct: one prior and one information set give Ē = E^M, the LIE, B ≡ 0, and p = m when π = Ψ = 0. §2.5 and Table 2 say that v is the reported number there. "Half of their model follows … the other half is a further assumption" replaces "without further assumptions". Loose claim: N3. |
| M6 | **Resolved**, residues | `sec3` l.708–790; abstract l.86–87; Table 7 | The attribution is right (web check 1): Section I.D of Morris and Shin has the series in iterated average expectations and the lemma on k-fold expectations; Section I.E is an island economy in which r = b/(b+c). The resale reading is a separate deduction with Assumption 2.1 demands, zero net supply and forecasts that ignore the price. Both stated limits are correct (S6: weight 0.2308 against 0.6667). Residues: N6(d), N8. |
| M7 | **Partly resolved** | `sec1` l.160–168; `sec3` l.448–459 and inline tags; `sec4` l.258–267 | Done: the convention is restated; "The clocks in the identity" is split out and reports KP's conjecture (KP l.356–358); tags added to four paragraphs, eqs. (20), (23) and the fragility mapping. Not done: three titled paragraphs have no tag, and §4.5 still omits the recognition profiles that round 1 named (N11). |
| M8 | **Resolved** as far as I can verify | `sec4` l.129–139; Table 9 status column; `sec4` l.203–207; `sec1` l.40–45 | Four grades are defined and applied; the statuses agree with the author's notes; the sentence on F1 and F2 is qualified. My own checks of Brown et al., Wardlaw and Greenwood–Sammon agree with the entries. |
| M9 | **Resolved** | `sec3b` l.145–166 | The abstract of Clarke, de Silva and Thorley does state the TC² relation (web check 2). The reading of the two manager studies is conditional and says what they cannot separate. |

---

## 2. New findings

### MAJOR

**N1. Remark 3.5 asserts that IC_h² rises with the horizon. In the paper's own model it need not.**
- *Location.* `sec3b_solutions.tex` l.315–328 (p. 31). The remark is new in the revision and is not among the items of the brief.
- *Evidence.* By (30), IC_h²/κ = ϱ_h·ν_h = ϱ_h²/(ϱ_h + τ_m σ_Ψ²(h)). Take ϱ_h = h/(H+h) with H = τ_m/ι from (21), and σ_Ψ²(h) = 2Λ²σ_u²(1−φ^h) from (28). Near h = 0, ν_h rises only if H > 2/|ln φ|. The product has an interior maximum whenever recognition is fast relative to the persistence of pressure. With H = 1, φ = 0.9 and 2Λ²σ_u²τ_m = 2, ϱ_hν_h is 0.357, 0.435, 0.374, 0.335 at h = 1, 3, 10, 20 (S9, H). With less pressure variance (0.5 in place of 2) the decline is shallow: 0.674 at h = 7 against 0.652 at h = 20. An event trade is the plain case: the release resolves most of the uncertainty, and holding longer adds only pressure variance.
- The author's own script shows ν_h falling from 0.645 to 0.603 (`checks_output.txt`, CHECK 12, persistence 0.9). That contradicts "through ϱ_h and ν_h". The check is not in Table 11, and the remark is in neither list of §4.5.
- The cause is that §3.5 evaluates ν_h under (28), where news variance grows like h, while Prop. 3.9 evaluates it for a fixed fact, where news variance is bounded by 1/τ_m.
- The second conclusion, that a budget-rationed investor should hold "the longest horizon her capital can hold", fails in the same region. The first, that ϱ_h/h falls when ϱ_h is concave, stands.
- *Revision.* Delete the remark (nothing else uses it, and the paper is at 48 of 50 pages), or condition it: IC_h² rises with h while public news arrives faster than pressure variance accumulates; under (21) and (28) ν_h rises from the start only if τ_m/ι > 2/|ln φ|; IC_h² can peak at an intermediate horizon, for example just after a catalyst; a budget-rationed investor should hold to the horizon that maximizes ϱ_hν_h. Add the check to Table 11.

### MINOR: mathematics and logic

**N2. §4.2: the calibration assumption can be checked from KS's own table, fails for the raw score, and is not needed.**
- *Location.* `sec4_evidence.tex` l.77–96 (p. 35); "Reported", l.36–45.
- *Evidence.* KS reports v_D = Var(D)/Var(O) = 0.834 and c_D = Cov(O,D)/Var(O) = −0.745 for D = X − O, and confirms that they imply a = 0.435 (KS l.191–198; table, l.414). So Var(X)/Var(O) = 0.344 and γ̄ = Cov(X,O)/Var(O) = 0.255, against a² = 0.189. The slope of O on X is 0.74, not 1 (S10). "Assumptions the data cannot check" is therefore wrong for the second assumption, subject to KS's caveat that Appendix E is absent.
- The assumption is also unnecessary. a, b and r are invariant to rescaling, and τ·a² = ra/b is exactly the loading on N of the linearly recalibrated score. The raw loading that KP defines (Cov(F,Y)/Cov(S,Y), KP l.69) is (r/b)·sd(X)/sd(O) = 0.021 (s.e. 0.014), not 0.016.
- The restriction γ_W ≤ 1 depends on scale. In the scores' common units it gives ω ≥ (0.255 − 0.021)/(1 − 0.021) = 0.24, and a least stripped correlation of 0.063. The printed 0.18 and 0.061 remain valid bounds but are not the tightest the reported moments allow.
- "Reported" omits v_D and c_D, the chart's slope (−1.283), and the size of the pooled KPI row (about 48,000 KPI observations, which KS warns need not be the sample of 8,692; KS l.458–465).
- *Revision.* Report those moments. Say that τ·a² is the loading after linear recalibration and needs no assumption; give the raw loading 0.021; state γ_W ≤ 1 in the scores' units and give ω ≥ 0.24, with 0.18 as the weaker bound. Keep "cannot check" for the whisper model and for the third assumption only.

**N3. §2.4: misweighted information cannot be moved into the analyst's signal.**
- *Location.* `sec2_problems.tex` l.200–205 (p. 9).
- *Evidence.* (K1) needs N = v − m to be independent of everything the market knows, and m is among those things. If the consensus *neglects* a public signal, m is a conditional expectation on a coarser set and the claim holds. If it *misweights* what it uses, N is predictable from m itself. With m = c·E[v|z] and c ≠ 1, Cov(N, m) = c(1−c)·Var(E[v|z]) ≠ 0. In F2's own signal form with a proper prior, Cov(N, m) = −σ_e². Then (K1), Cov(W,N) = 0 and the unit weight on m in Prop. 3.2(a) all fail. This is the case of the evidence §3.2 cites for where κ comes from (long-term growth forecasts that move too much).
- *Revision.* Write "neglects" only, and add: if the consensus misweights the information it uses, its error is predictable from m, (K1) fails, and Sections 3.2–3.3 do not cover the case.

**N4. The constant-gain case is not an instance of Prop. 3.4 beyond one period.**
- *Location.* `sec3_solutions.tex` l.577, l.595–613 (p. 22–23); `sec1` l.156–158 and l.181–182; Table 2 l.223; Table 7, "How fast a gap closes".
- *Evidence.* The algebra of both profiles is right (S5). But when the payoff is T−t periods ahead, an analyst who knows the current state and the market disagree about E[y|v], so condition (ii) fails. The share closed by one signal is the gain K at every distance, while the market's R² about the payoff is K·P⁻/(P + (T−t)σ_w²), where P and P⁻ = P + σ_w² are the filtered and predicted variances of the state. With σ_w² = 1 and σ_n² = 4: K = 0.390, and the R² is 0.390, 0.152, 0.046 at 1, 5 and 20 periods (S4). K is the market's R² about next period's state.
- In the steady state the market's uncertainty does not shrink, so "share of the market's remaining uncertainty removed by the j-th signal" describes the fixed-fact case only. The filter is not "stated in full" (`sec1` l.182): the gain is never given.
- *Revision.* Add two sentences: in this case condition (ii) fails when the payoff is more than one period away, and ϱ̄ is the market's R² about next period's state; ϱ̄ = [−q + √(q² + 4q)]/2 with q the ratio of state to observation noise variance. Qualify §1.3 and Table 7 ("for one signal, under the two conditions").

**N5. §3.5: the mean formula needs normal shocks.**
- *Location.* `sec3b_solutions.tex` l.93–99; Table 11.
- *Evidence.* σ_z/√(2π) equals E\|z\|/2 only for a normal. At g = 0.4 the mean is −0.266σ (normal), −0.289σ (uniform), −0.236σ (Laplace), −0.212σ (Student t₃); simulation agrees (S7).
- *Revision.* Write "normal", or print E\|z\|/2.

**N6. Two notation tables and one summary sentence were not updated to the corrected results.**
- (a) `sec1` l.140–142: "an analyst who measures her accuracy against the published consensus must discount it by the transfer ratio τ … before it counts as κ". No condition is given. It is false for the blind forecaster (τ = 1, a² = 0.25, κ = 0.20), and "discount" is wrong for the stripped one (τ = 1.33). This restates C1 in the paragraph that announces the organizing claim.
- (b) Table 3 l.253 maps "Information share κ" to "loading γ of F on N" for KS and KP, which Prop. 3.3 now separates.
- (c) Table 3 l.254 maps "Recognition share ϱ_h" to "ω, measured at the print". The new paragraph "The clocks in the identity" concludes that only part of ω is recognition.
- (d) Table 2 l.224 and Table 3 l.259 define ξ as the "probability that a holder must resell". §3.4.1 now calls that reading "an interpretation and not an equivalence", and §2.6 and Prop. 3.5 use ξ as the Morris–Shin weight.
- *Revision.* (a) add "if she knows the market's expectation; otherwise the product is a loading that overstates κ"; (b) a dash with "γ equals κ only if the forecaster knows m"; (c) "ω in part"; (d) "weight on the average target in the Morris–Shin best response; read as a resale probability in §3.4.1".

### MINOR: fidelity and attribution

**N7. Lou and Polk (2022) is also reported by CH.** `sec3b` l.101–102 says the corpus cites the two crowding findings "both through F2"; Table 9 (`sec4` l.187) lists F2 alone. CH reports the paper at l.313 and l.656, with a stronger gloss ("violent crashes and reversals"). Correct both places.

**N8. CH does call the average action "the market-clearing price".** The author's record (`review_record.md` l.22) says the first draft attributed these words to CH wrongly. CH l.243 reads "yields the market-clearing price $P = \bar{a}$". The first draft's quotation was accurate; the revision replaced it by "CH writes the average target as the price P" (`sec3` l.776–777), which is true and weaker. Restore the quotation: it is the claim that qualification (1) answers. In the same list, qualification (3) (l.784–786) should say that the conflation is in the "see also" of CH's introduction (l.260); CH's dossier (l.628–629) describes the higher-order wedge and the resale option separately and correctly.

**N9. Dessaint et al. does not support "the whisper grows with data".** `sec3` l.461–469. As F2 reports it (l.182), analysts' short-term forecasts became *more* informative, so the published consensus improved, which lowers W. F2 uses the finding for the market's precision, that is, for κ. Only Bonelli and Foucault (KP l.210–216) supports a rising ω, for retailers covered by one kind of vendor. Drop "the complementary finding"; say the two findings pull ω in opposite directions and both lower κ for near-term numbers.

**N10. The reconstruction of CH's IC range is a conjecture and does not fit.** `sec3` l.228–229; Table 10, "Required skill" (`sec4` l.237). At TC = 0.8 the arithmetic gives 0.17 to 0.26, not 0.15 to 0.25; 0.15 needs TC ≈ 0.9, and then the top is 0.22 to 0.23 (S11). CH's own sentence asks for "TC near 1" (l.136). Say that no single TC reproduces both ends, and mark the sentence as the survey's.

**N11. Provenance (completes M7).**
- Three titled paragraphs carry no tag, although `sec1` l.160–161 says all do: "How the two assumptions fit together" (`sec2` l.189), "Three readings of one equation" (`sec3` l.49, which now holds the survey's own announcement example), and "The inverse problem and identification" (`sec3` l.511, tagged only inside its second paragraph).
- §4.5 (`sec4` l.262–267) places in neither list: the recognition profiles and CH's half-lives, Remark 3.5, eq. (20), eq. (23) and the fragility mapping. The author's script touches the profiles (CHECK 5) and Remark 3.5 (CHECK 12) without reporting either.
- The abstract's "checked numerically where a computation can check them" is not true of Remark 3.5.
- Unmarked inferences inside source passages: the sign rule for κ_ρ − κ (`sec3` l.235–238) and the CH range conjecture (l.228–229).

**N12. §4.2 l.113: "No strategy has that, so the product was never attainable."** An information ratio of 4 before costs at a breadth of 500 is not unknown for high-turnover strategies, and implausibility as an IR does not show unattainability. KP's argument (inputs nobody holds at the release) does. Rest the conclusion on it.

**N13. Small items.**
- `sec1` l.21–24 and `survey.tex` l.69: four of the five essay files carry a master equation (F1's is F2's); write "three master equations". "No manuscript cites another" is true of the essays only: KP cites KS (KP l.39, l.551).
- Symbols. a₁ is the risk capacity of investor 1 and the accuracy of forecaster (b) (`sec3` l.330), despite `sec1` l.194. n is a position, a bet index and a sample size. ς (`sec3` l.581) is not in Table 2. F2's demand x_{i,t} is renamed n_{i,t} without an entry in Table 3. CH has a fourth κ (l.243), so "three different quantities" undercounts.
- "Metaorder" (`sec3b` l.184) is undefined. The same line cites Tóth et al. (2011) where CH cites Bouchaud et al. (2018) and Bouchaud (2022) (CH l.344).
- `sec4` l.307–309 cites KP §5 for the three clocks; they are in KP §3 (priority 2) and §4. §5 has the anticipation leg only.
- `sec3` l.526 quotes F2 l.84 with a changed capital and without its inner quotation marks. Every other quotation attributed to a source is verbatim, up to the capital letter of a few short phrases.
- Figure 1 labels the fixed-horizon profile "resale chain", the name §3.4.1 gives to the random-horizon construction.
- Table 10, index effect: the row's figures are right (section 6). Its guess that 0.3% "is closest to the effective-date figure" is speculation. In the March 2024 working paper 0.3 appears as the net demand shock of migrations and as the multiplier. A6.2's figure is consistent with the published abstract ("less than 1%"), and the published tables were not read. Say so.
- §2.2 l.66 and §2.3 l.160–162 present agreement between F2 and A6 or A6.2 ("they write down the same one", "in almost the same words") without pointing to the provenance caveat of §1.2.
- Footnote 4: the upload snapshot of `synthesis_fable5.2` holds `syntesis_astra.tex` and a second copy of `newcommands.tex`, which no footnote names.

### Checked and found correct (items of the brief not mentioned above)

- Prop. 3.1(a)–(d) without the difference operator, and the announcement example: alpha 0.5, all in D[Ψ_{t+1}]; zero in F2's flows term; 0.5 in F2's beliefs term (S1).
- Cor. 3.1: position identity, cancellation of active positions state by state, both sums (S1, to 10⁻¹²).
- Sign of κ_ρ − κ (S2: 200,000 draws).
- Remark 3.4; the served-forecast penalties 0.1406, 0.0562, 0 with β = 0.75 and Var(Y) = 3.516 (S3).
- The failure example after Prop. 3.4: prices 1.333, 1.091, 1.474; probabilities 37% and 18%; view −0.333; expected change +0.0715 (S4). Eq. (20). The fixed-fact profile and CH's half-lives 4.5, 0.56, 3.3, 1.5 (S5).
- Eqs. (22)–(24): w_ξ = 0.2308, 6.7 rounds, 3.6 rounds, wedge coefficient 0.436, \$141 on \$49 (S6). The survey's account of CH l.220–260 is faithful apart from N8.
- The caveat after (27) and the definition of ν_h after (28).
- Prop. 3.8 and the J^{−1/2} scaling (S8: 0.268 at J = 16).
- Prop. 3.9, eq. (31), both parts of Example 3.3, Fig. 2, Table 6 (S9). Remark 3.6 to first order (S12).
- Table 7 against the sources.
- Table 10: latent-demand arithmetic (80.8%, 87.8%, 93%), fire sales and required skill (apart from N10).
- Every figure of Table 11 that I recomputed.

---

## 3. Minor findings of round 1 that I spot-checked

| # | Result |
|---|---|
| m1 | Note and Table 10 row added; the reconstruction does not fit (N10). |
| m2 | "Three sections earlier": correct (CH §6 against §3). |
| m3 | Resolved. "In the market" and "orthogonal to characteristics" restored; 80.8% and 87.8% recorded. |
| m4, m5, m6, m7 | Resolved. KP's wording used; four diagnostics with their numbers (KS l.469–495); "later papers dispute" kept; the news-day figure credited to the abstract. |
| m8, m9, m10 | Resolved. Table 7 is split; Table 4 has "W, E"; the level-plus-change point is marked as the survey's. |
| m11 | Mostly resolved; "Three of them" and "no manuscript cites another" need a word each (N13). The three bibliography entries are present. |
| m12 | Resolved; matches F1 l.36–48. |
| m13 | Marks separated and names given. Not verifiable from here; see N13 on the snapshot. |
| m14 | Mostly resolved; leftovers in N13 and N6(d). |
| m15 | Resolved except "metaorder". Rule (ii) is worked through Table 5 correctly. |
| m17, m18, m19, m21 | Resolved and verified numerically (S1, S2, S4, S9). |
| m20 | Acceptable: marked optional and confined to first order. |
| m22, m23 | Resolved; the added rows match KP l.240–243, 264–267, 276–282 and F2 l.182, 262, 265, 302; "is not fixed" is F2 l.249. |
| m24 | Resolved. Table 4 ends Section 2; Figure 2 follows Prop. 3.9, though it lands inside Example 3.3. |

---

## 4. The six questions

**1. Definitions and prerequisites.** Yes, with small exceptions: ξ is defined in the tables by a reading the text now disclaims (N6d), and a₁, n, ς and "metaorder" (N13). The prerequisites paragraph is accurate except "stated in full" (N4).

**2. Following the arguments.** Yes. The bridge between the two assumptions, the three forecasters with the γ_N column, the resale reading with its limits, and Example 3.3 make the central arguments followable, and limiting cases are given. Exceptions: Remark 3.5 (N1), the constant-gain profile's relation to Prop. 3.4 (N4), three stale rows of Table 3 (N6).

**3. Fidelity.** Largely. The changed attributions to Morris and Shin and to Clarke et al. are right, and quotations are verbatim. Exceptions: N7 to N10 and the Tóth citation. Disagreements that the corpus leaves open are recorded as open.

**4. Sequence and depth.** Yes. The order is unchanged and sound. Missing: the condition in Remark 3.5, one sentence on the moving-state case, the reported scale moments in §4.2. Expendable if space is needed: Remark 3.5, Remark 3.6, the bibliographic row of Table 10. At 48 of 50 pages the corrections should be length-neutral.

**5. Evidence.** Yes. Reported, reconciled and illustrative figures are kept apart, the grades of Table 9 are defined and applied, and Table 11 reproduces. Exceptions: N2, N12, and the incomplete accounting in §4.5 (N11).

**6. Scope, exclusions, attribution, organization.** Yes. One title, four numbered sections with abstract, corpus list and bibliography, 48 pages. The macro file is byte-identical to the corpus copy. Exclusions are named with reasons in four footnotes at the scope discussion. Provenance is disclosed, and the texts are consistent with it: F2 adds eleven references that F1 lacks and A6 or A6.2 cite, with the capacity weights, the odds-and-reaction split, the inverse-problem caveat and the double-counting warning.

---

## 5. Readiness

**ready after minor corrections**

No correction requires restructuring or a new derivation. N1 is rated MAJOR for its substance and is discharged by deleting one remark or adding the stated condition. M7 is closed by three tags and one extended sentence in §4.5. The rest are local edits to sentences and table rows. None of the corrections listed in section 2 is waived by this judgment.

---

## 6. Literature checks made for this review

Pages were read through a fetch tool that summarizes them. The Morris–Shin scan is poorly OCR'd.

1. Morris and Shin (2002), [scanned AER article](https://bpb-us-w2.wpmucdn.com/u.osu.edu/dist/7/36891/files/2017/07/Morris2002-1pxvcg4.pdf). The payoff has the loss terms L_i and L̄ and yields the best response the survey prints. Section I.D ("Uniqueness of Equilibrium") holds the series in iterated average expectations (their eq. 14) and Lemma 1. Section I.E is the island economy with r = b/(b+c).
2. Clarke, de Silva and Thorley (2002), [RePEc record](https://ideas.repec.org/a/taf/ufajxx/v58y2002i5p48-66.html). The abstract introduces the transfer coefficient and attributes TC² of the variation in realized performance to the signals.
3. Brown, Howard and Lundblad (2022), [RePEc record](https://ideas.repec.org/a/oup/rfinst/v35y2022i7p3231-3271..html). As the tool rendered it, the abstract has the three elements the survey reports: a sizable difference in average returns between high and low crowdedness, variation distinct from traditional factors, and larger drawdowns in distress for exposed funds. The survey claims no sign for the difference, and I saw none stated.
4. Greenwood and Sammon, [working paper of March 2024](https://dash.harvard.edu/server/api/core/bitstreams/647cc3b7-4803-4748-b181-e5ec8b343de7/content) (first 100,000 of about 119,000 characters) and [published abstract](https://ideas.repec.org/a/bla/jfinan/v80y2025i2p657-698.html). Table 1, additions in the 2010s: 1.02%, 0.26%, 0.83%. The published abstract says "less than 1%".
5. Wardlaw (2020), [RePEc record](https://ideas.repec.org/a/bla/jfinan/v75y2020i6p3221-3243.html). The abstract supports the fire-sales row of Table 10.

---

## Notes for the caller

- The author's record contains one false statement of fact (N8). The rest of it agrees with what I found, except where section 2 says otherwise.
- My files are in `/home/claude/synth/work/review2/`. I read nothing on the user's device and spawned no agents.
- No fact in this report comes from the memory snapshot, and nothing new about the user emerged that is worth saving.

---

# Addendum: targeted check of the corrections

Draft checked: `/home/claude/synth/review3_draft/` (49 pages; SHA-256 of all files the same before and after; nothing edited). My code and output: `work/review2/r3_checks.py`, `r3_horizon2.py` (cited as T1–T6). I re-derived each formula by hand, recomputed every number, simulated members of the family, re-ran the quotation audit on the corrected draft, and read the author's CHECK 12–14.

## 1. Section 4.2, "Illustrative implications" and "Reported"

**Verdict.** The restatement in correlations is correct and is an improvement on what I proposed. Three small corrections follow (A1–A3). The author was right not to adopt my 0.063.

**Verified.**
- The stated assumption suffices: the whisper model for (O, Y) with W, N, ε mutually uncorrelated, and Cov(X, ε) = 0. Nothing about scale is needed.
- (i) corr(X,N) = (r/b)√(1−ω) ≤ r/b = 0.0364 (s.e. 0.0244); R² at most 0.13%.
- (ii) corr(X,W) = [a − (r/b)(1−ω)]/√ω, and ω ≤ 1 − b² = 0.806.
- (iii) Removing the projection on W gives r/√(1 − corr(X,W)²). This is also the best linear use of X given W, so it answers "what subtracting the whisper could recover". Values: 0.0843, 0.0610, 0.0381, 0.0241, 0.0198, 0.0182 at ω = 0.17, 0.176, 0.2, 0.3, 0.5, 0.8; the range for ω ≥ 0.3 is 0.018 to 0.024 and is monotone (T1). Simulated members at five values of ω with arbitrary scales of X agree (T2).
- ω = 0.1762 is exactly the point with the proportions of the plug-in forecaster (corr(X,W) = √ω/a), and the value there equals b√(κ/(1−ω)) = 0.061 (T1).
- (iv) 0.344, 0.255, slope 0.741, raw loading 0.0213 (s.e. 0.0143), recalibrated 0.0158 (T4).
- "Reported" is faithful to KS l.191–198, l.414, l.430–435 and l.458–465.
- Every figure in the Table 11 row reproduces, apart from the bound (A1).

**On 0.063.** The author's 0.029 is right for the operation the text now defines, and the decision not to adopt 0.063 is right. The record describes correctly how 0.063 was formed (ω from the raw-unit restriction, κ from the recalibrated loading), but the gap between the two numbers is not a matter of units. I simulated the member with a raw loading of one on W (ω = 0.2388) and applied both operations to it (T3):
- the live score with its projection on W removed has correlation 0.029 with the return;
- the N-part alone, κ(N + ε_a), of the same member has 0.063.

The two differ by the noise of the whisper signal, which a projection on W leaves in the score. So 0.063 is not an error of units. It answers a different question, and one that needs the two-signal Bayesian structure the new text no longer assumes. I withdraw two statements of my N2: that 0.061 "remains a valid bound" and that the least stripped correlation is 0.063. Both hold only inside the calibrated two-signal family. There the N-part figure rises with ω (0.061, 0.063, 0.066, 0.124 at ω = 0.176, 0.24, 0.3, 0.8) while the projection figure falls (0.061, 0.029, 0.024, 0.018). The author's withdrawal of "0.061 is the least" is correct, and the acceptance of that sentence in rounds 1 and 2 was confined to that family.

**A1 (MINOR). The lower bound on ω is stated with the wrong inequality.**
- *Location.* `sec4_evidence.tex` l.101, l.111–112; Table 11, row "Section 4.2" ("Bound ω ≥ 0.1637").
- *Evidence.* W and N are uncorrelated, so the requirement is corr(X,W)² + corr(X,N)² ≤ 1, not corr(X,W) ≤ 1. The first gives ω ≥ 0.1639, the second 0.1637 (T1). The difference does not touch the "0.16" of the text. It matters for the next paragraph: the limit corr(N,Y) = 0.48 is attained at 0.1639, while between the two bounds the printed expression exceeds that ceiling (0.63 at ω = 0.1638, 21 at 0.16369).
- *Revision.* Write "the squared correlations of X with W and with N cannot sum to more than one, which requires ω ≥ 0.16", and print 0.1639 in Table 11.

**A2 (MINOR). "Better benchmarking" and "turns on one number" claim more than the projection shows.**
- *Location.* `sec4_evidence.tex` l.113–115.
- *Evidence.* The range 0.018 to 0.48 is for one operation, projecting W out of the existing score. A forecast rebuilt to target the innovation, which is what KP's layered benchmarks are for, is a different object. In the two-signal family it moves the other way in ω (T3), and in general its noise is not identified by the moments.
- *Revision.* "The reported moments therefore cannot say whether removing the priced part from this score would recover a little or a great deal. That gain turns on one number … A forecast rebuilt to target the innovation is a different object, about which the moments say less still."

**A3 (MINOR). "Either would be the information share κ" cannot hold for both loadings.**
- *Location.* `sec4_evidence.tex` l.123–124.
- *Evidence.* A Bayesian forecast is calibrated. If the live score were a rescaled Bayesian forecast, κ would be the recalibrated 0.016; the raw 0.021 is 0.016 divided by the slope 0.741 (T4).
- *Revision.* "The second would be the information share κ of Proposition 3.3 only for a Bayesian forecaster who knows the whisper; the first is a loading in the scores' units and not a share."

## 2. Remark 3.5 as rewritten

**Verified.** The recognition share rises and the news share need not; the reason given (bounded news variance for a fixed fact against (28)) is right; the sufficient condition for IC_h² to rise and the interior peak are right. The second piece of advice (hold to the horizon that maximizes ϱ_hν_h) is right: with half-life 50, φ = 0.9 and cap 1/τ_m the maximum is at the longest horizon, and with half-life 1 and cap 2/τ_m it is at h = 3 (T6). The Table 11 row reproduces.

**A4 (MINOR). The first piece of advice misplaces the optimum.**
- *Location.* `sec3b_solutions.tex` l.330–332: "the optimum is short: at the shortest horizon, or just past the one at which transient pressure stops dominating the return."
- *Evidence.* Under (21) and (28), write H = τ_m/ι and cS_h = τ_mσ_Ψ²(h), with S_h = 1 − φ^h. Then d ln[ϱ_hν_h/h]/dh = (H−h)/(h(H+h)) − (ϱ' + cS')/(ϱ + cS), which is negative for every h ≥ H. So the optimum never exceeds the half-life of recognition (40,000 random parameter draws: none above the half-life rounded up). It is at h = 1 when pressure is slight or still building, and it approaches the half-life when a saturated pressure dominates: half-life 10, φ = 0.5, cap 50/τ_m gives h* = 10 with a news share of 1%. Pressure never "stops dominating" there. In the author's own instance in Table 11 the peak at h = 5 has a news share of 0.41. In 64% of the random draws the interior optimum had pressure above half of the return variance (T6).
- *Revision.* "… the optimum is no longer than the half-life of recognition under (21): the shortest horizon when pressure is slight or still building, and close to the half-life when a saturated pressure dominates the return."

**A5 (MINOR; the imprecision is in the wording I proposed in N1). The threshold is exact only for a continuous horizon.**
- *Location.* `sec3b_solutions.tex` l.325–327; Table 11, "Threshold 2/|ln φ| confirmed in three cases".
- *Evidence.* 2/|ln φ| is the condition on the derivative as h → 0, which is what the author's check and mine in round 2 tested. For whole periods, ν₂ > ν₁ exactly when τ_m/ι > 2φ/(1−φ), about one period less: 18 against 18.98 at φ = 0.9. For half-lives in between, the news share rises from the first period although the remark's "only if" excludes it (T5). The author's three cases do not discriminate between the two thresholds.
- *Revision.* "only if the half-life of recognition exceeds about 2/|ln φ| periods (2φ/(1−φ) when the horizon is counted in whole periods)".

## 3. Spot checks of N3, N4, N5, N7, N8, N9, N12

- N3, N4, N5, N7, N8: applied faithfully and correct. The gain formula gives 0.3904 at q = 0.25, and the redefined per-signal share still yields (21). The two restored quotations are verbatim (CH l.243, l.260). Table 9 now lists F2 and CH for Lou and Polk.
- N9: faithful. "Which raises ω" is KP's own reading (KP l.213–214); "pulls ω the other way" is the survey's and is covered by "the inference is ours".
- N12: applied. One residual overstatement (**A6, MINOR**): `sec4_evidence.tex` l.130–135 says implausibility "is not what shows that the product was out of reach" and that KP "supplies the argument". KP only "suggests", on a comparison it calls loose. *Revision.* "… implausibility does not show that the product was out of reach. KP gives a reason to think it was: …".

Nothing else in the checked passages is wrong. The corrected PDF has no unresolved references, and the quotation audit of the corrected draft finds no new departure from the sources.

## 4. Readiness

Unchanged: **ready after minor corrections**. A1 to A6 are one-clause edits with the wording given. None touches a proposition, a number in the running text or the length; the only number that changes is the bound in Table 11. None of them is waived.

Note for the record file: its entry for N2 could add that 0.063 is the N-part of a two-signal Bayesian member, a different operation from the projection; the decision it records is right.
