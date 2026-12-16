# Referee report, round 1: "Fundamental Alpha as a Chain of Transfers"

Draft reviewed: `/home/claude/synth/synthesis_fable5.2/` as built at 12:57 (41 pages). The draft's files were byte-identical at the start and end of the review (SHA-256 compared). A working copy in `/home/claude/synth/rev2/` changed while I worked; I did not read it, so some points below may already be addressed there.

What I did: read the complete LaTeX source and inspected the rendered pages that carry tables and figures (all 41 pages were checked for margin overflow; none); read the seven corpus documents in full; re-derived every proposition and corollary and checked each numbered equation, by derivation or against the source where it is a quotation; reran a copy of `verify.py` (output identical to `checks_output.txt`); wrote my own checks in `/home/claude/synth/work/review/ref_checks.py` (output in `ref_checks_output.txt`, cited below as R1–R10); checked three literature points on the web; listed (names only) the connected device folder to test the exclusion footnotes.

Found correct as stated, and not discussed further: Prop. 2.1; Prop. 3.1(a)–(d) and its proof; Cor. 3.1 (algebra); Prop. 3.2(a)–(d); Prop. 3.3 as worded in the proposition itself; Prop. 3.4 under its two conditions; the algebra of eq. (24); Props. 3.6–3.9; eqs. (15), (16), (18), (21)–(23), (25)–(28); every number in Examples 3.1–3.2, Table 5, Figure 1 and Table 11; every Swordfish figure in §4.2 against KS §4.1–4.2 and KP Table 1; the section and equation locations cited for the sources, with two slips (m2, m24).

Line numbers refer to the `.tex` files of the draft and of the sources.

---

## Findings

### CRITICAL

**C1. "κ = τa²" is asserted outside the case in which it is proved.**
- *Location.* Abstract (`survey.tex` l.71–72); §3.3 after Table 5 (`sec3_solutions.tex` l.361–369); Figure 2 node and caption (`sec3b_solutions.tex` l.241, 250–256); §3.7 (l.228–231); §4.2 "Illustrative implications" (`sec4_evidence.tex` l.71–79).
- *Evidence.* Prop. 3.3 proves eq. (17) for forecaster (b) only, and its last sentence proves γ_N = τa² for any calibrated forecast. γ_N equals κ when the forecaster holds a signal on N separate from whatever she knows about W, as she does when she knows m; it does not when one signal mixes the two. The paper's own Table 5 is the counterexample: the blind forecaster is calibrated (Cov(F₀,S) = Var(F₀) = k₀σ_S²), has a = 0.5 and τ = 1, so τa² = ra/b = 0.25 = k₀, while κ = 0.20 (R1). She satisfies the condition in the Figure 2 caption ("a calibrated forecast against the published consensus"). For this type ra/b overstates κ by the factor (1−ωk₀)/(1−ω). §4.2 then reports κ̂ = ra/b = 0.016 "under two assumptions"; a third is required, that the score's loading on N is a Bayesian weight on a signal about N alone. Without it ra/b estimates γ_N.
- *Revision.* In the abstract, §3.3, Figure 2 and §3.7 write "γ_N = τa² for a calibrated forecast; γ_N = κ for a forecaster who knows the market's expectation (Prop. 3.3b, c)". In §4.2 rename the estimate γ̂_N, state the third assumption, and say in which direction it fails. Add a τa² column to Table 5 so the blind row shows the failure.

### MAJOR

**M1. §4.2: 0.061 is not an upper bound, and κ̂ is compared with the wrong benchmark.**
- *Location.* `sec4_evidence.tex` l.78–87 (pp. 30–31).
- *Evidence.* The formula √κ̂·b/√(1−ω) increases in ω and is evaluated at the lower bound ω ≥ 0.18 that the same paragraph has just derived. A calibrated family F = c_W(W+ζ) + κ(N+ε_a) reproduces (a, b, r) = (0.435, 0.440, 0.016) for every ω from 0.176 up; its stripped correlation is 0.061 at ω = 0.176, 0.064 at 0.25, 0.088 at 0.6 and 0.124 at 0.8 (R2). So 0.061 is the smallest value the model admits for exact stripping; it is an upper bound only if the forecast contains the whole whisper (γ_W = 1), which is not stated. The bound ω ≥ 0.18 needs γ_W ≤ 1 as well: the projection of S on a signal 2W + N is calibrated and has a² = 0.893 against ω + γ_N(1−ω) = 0.786 at ω = 0.25 (R2b). Separately, "the order of magnitude, one or two percent, that Section 3.2 associates with a viable diversified strategy" compares an information share about a KPI innovation with §3.2's share about the return. By the paper's own chain the return-level figure is κ̂·corr(N,Y)² = 0.016 × 0.235 = 0.0037, an IC of 0.061 against the 0.10 of §3.2.
- *Revision.* Say "0.061 under exact stripping if the forecast holds the whole whisper; more if it holds part". State γ_W ≤ 1 with the bound on ω. Replace the comparison with the IC comparison.

**M2. "2,500 independent events a year" has no source and contradicts KP.**
- *Location.* §4.2 (`sec4_evidence.tex` l.89–96); Table 7, row "Is an IC of 0.02 a success?" (`sec3b_solutions.tex` l.382–385).
- *Evidence.* The only 2,500 in the corpus is KP l.438–439: "0.020 for one quarter of 2,500 events". No source gives the period of the 8,692 events. At KP's rate breadth is 10,000 a year and the two information ratios are 19 and 1.6, not 9.5 and 0.8 (R3). The paper itself notes two paragraphs earlier that earnings dates cluster (l.63–64), so independent breadth is unknown.
- *Revision.* State the breadth as an assumption with a range (e.g. 500 to 10,000 gives 0.36 to 1.6 for IC = 0.016), cite KP's rate, and correct Table 7.

**M3. The organizing claim is stated five inconsistent ways.**
- *Location.* Abstract (l.66–70); §1.3 (`sec1_topic.tex` l.105–119); Prop. 3.9 and eq. (31); Figure 2; Table 6.
- *Evidence.* (a) "Each link is a variance share between zero and one." τ is a ratio of loadings with range up to 1/(1−ω) > 1 (the paper's Remark 3.4) and it is negative in one KP cell (−0.13); TC is a correlation that multiplies IR while the other factors multiply IC². (b) The abstract and §1.3 have three transfers, Prop. 3.9 three factors, Figure 2 four arrows starting from a², Table 6 five rows starting from κ. (c) Table 6 lists κ and τ as separate "shares"; since κ = τa² in the paper's reading, multiplying the column counts τ twice. (d) Eq. (31) mixes an unsquared TC with squared shares.
- *Revision.* Adopt one statement: IC² = κ·ϱ_h·ν_h (three variance shares, Prop. 3.9); upstream, κ is replaced by τa² for a forecaster of type (b) graded against the published consensus; downstream, IR² ≈ TC²·Σ. Make the abstract, §1.3, Figure 2 and Table 6 match it, and stop calling τ and TC variance shares.

**M4. The resolution on crowding is not supported by the model or by the evidence cited.**
- *Location.* §3.5 "What ownership predicts" (`sec3b_solutions.tex` l.82–93); Table 7 row 2 (l.346–348).
- *Evidence.* F2 l.260–262 reads "a premium in normal times that is repaid in stress" and reports from Brown et al. "a sizable return spread that standard factors do not explain" as well as larger drawdowns; l.265 reports that momentum profits persist or revert with comomentum. The survey cites only the drawdown half and concludes "the evidence cited is of the same kind". Second, eq. (27) is one-sided. With symmetric shocks the mean price change is −[ΛcH/(1−ΛcH)]·σ/√(2π), which is −0.27σ at ΛcH = 0.4 (R4). "Moves the variance and skewness, not its mean" therefore does not follow; a zero mean needs a premium in the entry price, which is F2's "higher mean".
- *Revision.* Report both halves of the evidence. State the resolution as: no directional sign without a forecast of the shock; a premium for the amplified left tail may be present and is benchmark-dependent (Cor. 3.1). Amend Table 7.

**M5. Assumption 2.2 is not connected to Assumption 2.1, and (K1) is an unlabelled reformulation.**
- *Location.* `sec2_problems.tex` l.168–174; §3.3 opening (`sec3_solutions.tex` l.273–278); Props. 3.4 and 3.9; Table 2 entries for v and m.
- *Evidence.* (K1) describes one Bayesian "market" whose error is independent of all it knows. Assumption 2.1 has many investors with unrestricted beliefs; there Ē_t[v] is nobody's conditional expectation and nothing makes v − Ē_t[v] orthogonal to public information. The paper never says how m relates to Ē_t[v] or to p_t; from Prop. 3.4 on it uses p_t = m, which needs B = Ψ = π = 0. F2 states the model as a signal, m = v + e with e independent of v (`fable2v2` l.117), which coincides with (K1) only under a flat prior. Three consequences. "Fits inside Assumption 2.2 without further assumptions" covers Cov(W,N) = 0 only; Y = ψN + ε with ε uncorrelated with W and N is a further assumption, and Table 7's last row relaxes it. Eq. (15) derives τ_m from investor errors correlated through a shared narrative or incentive, a consensus that need not be anyone's rational expectation, beside an assumption that makes it one. And in §2.5 and §3.3 v is a reported KPI mapped to price by ψ, while Table 2 defines v as the terminal payoff.
- *Revision.* After Assumption 2.2 add: outside §3.1 and §3.4.1 the fundamental investors share one information set (or priors are flat), so Ē = E^M, B ≡ 0 and p_t = m when π = Ψ = 0; (K1) restates F2's signal form. Say in §2.5 that v is the reported number there. Replace "without further assumptions".

**M6. Prop. 3.5: the result is Morris and Shin's own, and part (i) does not deliver the market it claims.**
- *Location.* `sec3_solutions.tex` l.566–666; abstract l.73–74; Table 7 row 6.
- *Evidence.* (a) Attribution. Section I.D of Morris and Shin (2002) expresses each player's equilibrium action as a geometric series in iterated average expectations (their eq. 14), and a lemma there gives the k-th average expectation the weights 1−μ^k and μ^k with μ = β/(α+β) ([scanned copy](https://bpb-us-w2.wpmucdn.com/u.osu.edu/dist/7/36891/files/2017/07/Morris2002-1pxvcg4.pdf); its displayed equations are poorly OCR'd, so confirm equation numbers against the AER text). Eq. (24) and its proof are therefore theirs, with eq. (22) as the lemma. Only the reading of the weight as a resale probability is new. (b) Part (i). Risk-neutral holders with different beliefs do not produce an average-expectation price; that needs the finite risk capacities of Assumption 2.1 with zero net supply. In a stationary chain the next price is the same function of (y, v) as today's, so a holder who sees the price she trades at knows it. The fixed point of p = (1−ξ)Ē[v] + ξp is p = Ē[v]: weight 0.667 on the truth, not 0.231, and no wedge (R5). "No learning from the price" has to mean here that demands ignore the current price altogether. "Makes the analogy exact" overstates.
- *Revision.* Tag eq. (24) [source: Morris and Shin 2002] and the resale reading [deduction]. Restate (i) with Assumption 2.1 demands, zero net supply and forecasts that do not condition on the price, and call it an interpretation. Reword the abstract. Scope "One model" in Table 7 to the example without learning from prices.

**M7. Provenance tags do not separate source from deduction where it matters.**
- *Location.* §1.3 (`sec1_topic.tex` l.128–133); §3 throughout; §4.5 (`sec4_evidence.tex` l.220–224).
- *Evidence.* "Every displayed result is tagged": displays (15), (16), (20), (26) and (31) carry no tag, and (20) and (31) are the survey's. Eq. (23), the survey's own closed form, sits under the heading "The example [source]". The paragraph "Three clocks [source KP §2]" (`sec3_solutions.tex` l.395–408) ends with four sentences that are not KP's: the three routes are the first term of Prop. 3.1(b); ω is a recognition share; "priced in" and "recognized" are one variable at two dates. KP's own conjecture (l.356–358) is that much of the priced part is the habitual beat, a known bias and not information arriving between two dates. "Fragility [source]" contains the survey's mapping to Var(Δu) and M². "A level is not an alpha", "What ownership predicts", "Capacity" and "The practitioner's list, re-read" are deductions with no tag. §4.5 says each tagged deduction was checked numerically; Remarks 3.1, 3.2 and 3.4, the identification paragraph, the recognition profiles and q_impl are not in Table 11.
- *Revision.* Tag at sentence level where a [source] paragraph turns to inference; tag the four untagged paragraphs; correct the claim in §1.3; in §4.5 say which deductions were checked and which cannot be.

**M8. Table 9's "Checked" does not mean what the paper says for ten of fourteen rows.**
- *Location.* §4.3 (`sec4_evidence.tex` l.108–109); Table 9; §4.4 l.172–175.
- *Evidence.* The paper defines "Checked" as compared with the publisher's abstract or text "in the course of this work". The author's notes (`work/evidence_notes.md` l.56–58) record Gabaix–Koijen, Bordalo et al., Haddad et al., Berk–van Binsbergen, Antón et al., von Beschwitz et al., McLean–Pontiff, Brav et al. (2008), Cohen–Frazzini, Mitchell et al. and Wardlaw as "checked earlier ... while drafting F2". F2 is a corpus source written by the same system (§1.2), and its bibliography dates its Crossref checks to 25 November (`fable2v2/sources_of_alpha.bib` l.3–4). These are a source's checks on itself. The sentence that the checks "found no discrepancy" in F1 and F2 is not independent for the same reason.
- *Revision.* Give these rows their own status ("checked when F2 was drafted, by the same system") or re-check them now; qualify the sentence in §4.4.

**M9. Implementation link: the sign of q_impl is asserted, and the identity is not new.**
- *Location.* §3.6 (`sec3b_solutions.tex` l.124–139).
- *Evidence.* "Both are a negative q_impl": neither study observes the position the manager's forecasts called for. Sales that underperform random sales are equally a zero IC on exits, a forecast problem. On attribution, the abstract of Clarke, de Silva and Thorley (2002), which the paper cites for the law, already sets out an ex post relation in which signals account for TC² of the variation in realized performance and constraint-induced noise for the rest ([RePEc record](https://ideas.repec.org/a/taf/ufajxx/v58y2002i5p48-66.html)).
- *Revision.* Attribute the ex post relation to Clarke et al.; write "consistent with q_impl < 0 if the manager's own forecasts called for holding; the studies cannot separate this from low IC on exits".

### MINOR

*Fidelity to sources*

- **m1.** §3.2 (`sec3_solutions.tex` l.205–207). CH prints "IC ≈ 0.15 to 0.25" (`carbon_high` l.136); the survey prints 0.13 to 0.21 with no note (R7). Say "recomputed at TC = 1" and record it in Table 10.
- **m2.** §4.4 (l.208–209). "Two sections earlier": the 81% is in CH §6 and Vuolteenaho in §3. Three.
- **m3.** Quotations cut without ellipsis. §3.4.1 (l.656–657) drops "in the market" (CH l.260). Table 10 drops "orthogonal to characteristics" from CH's gloss on latent demand (CH l.343), words that bear on the criticism made in that row. The same CH sentence attributes about 81% to AUM, characteristic loadings and latent demand together, which is 87.8% on the figures the row lists; record it instead of "the figures in CH are right".
- **m4.** §4.2 (l.91–93). KP says "larger than every explanatory figure in this section" and "the comparison is loose" (KP l.317–320); the survey says "every explanatory fit in the published literature".
- **m5.** §4.2 (l.45–49). "Three diagnostics are reported without numbers": KS l.483–494 gives a 50/50 split, "no block takes more than 20%" (which the survey itself renders as "a fifth"), 0.203–0.372 and 0.1–0.6 z-points, and a fourth diagnostic that is omitted.
- **m6.** Table 9, Martineau row. F2 l.152 adds "a claim later papers dispute". Keep it.
- **m7.** Table 9, Engelberg row. "50% higher on news days" is credited to F2, which reports only "six times" (l.157). Credit the published abstract.
- **m8.** Table 7. Two rows are not disagreements between sources. CH's own pricing equation is linear in the flow (l.333–337) and it cites Bouchaud (2022) as the bridge to the square-root law (l.344–348, 676), so write that CH asserts the bridge without deriving it; F2 ties M ≈ 1 to Berk and Green (l.316). CH cites the Allen–Morris–Shin chain beside the static game (l.252–259). Move both to a list of points left unconnected within a source.
- **m9.** Table 4. A6 and A6.2 cite evidence on Knowledge (A6 l.47; A6.2 l.30, 53, 55): "W, E", as Table 9 itself shows.
- **m10.** §3.1 (l.93–96). The sources warn against adding labels from two bases for one price change (A6 l.80; F2 l.103; A6.2 l.93). Level added to change is the survey's own point; say so.
- **m11.** §1.1 (l.20–22), §1.3 (l.99–103), §2.4 (l.164–166). "All start from one or both lists" and "Four themes recur in every document" are false for KS and KP, as Table 4's dashes show; A6.2 has no master equation. A6 credits Marks's 2022 memo and A6.2 that memo and a 1995 Steinhardt interview, not the books cited; both use the 2021 edition of *Expectations Investing*.
- **m12.** §1.2. F1 "is cited only where the two differ" but is never cited for a difference. One difference matters for §2.2: F1 has a unit mass with common γσ² and an equal-weighted Ē (`fable2` l.36–48); capacity weights are F2's.
- **m13.** §1.2, footnotes 3–4. The device folder now holds `synthesis_astra/`, `synthesis_carbon/` and `synthesis_fable5.2/`; there is no folder `syntesis_astra` (it is a file name), and `01_topic.tex`, `working` and `figures` sit inside those folders, not loose. Name the items as they are, including `fable2/sources_of_alpha_presentation.html` and the five PDFs. The four footnote marks print as "1234".

*Notation and definitions*

- **m14.** Collisions inside the survey: N (innovation; number of names in eq. 16 and §3.6); ς (σ_a² in the proof of Prop. 3.3; signal accuracy in §3.4); a_i (risk capacity; Morris–Shin action in §2.6 and Prop. 3.5, despite "a_i always carries an index"); x (view; demand x_{i,t}); Δ (residual; CH's disagreement in eqs. 12 and 20; difference operator); V (volume; fair value; anchor); H (constrained holdings; A6's horizon in eq. 1); K (budget; gain); τ beside τ_a and τ_m, so that "κ = τa²" invites misreading; ν_h defined by two formulas (after eq. 28, and in eq. 30). Table 3 omits F2's S→n̄, H→𝓗, τ₀→τ_m, d→x, g→μ_V, Δ→ℓ, n→h, ω_s→P_j and CH's Y→C and θ→v.
- **m15.** Undefined on first use: "teacher", "perfect prog", "surrogate paradox", "negative stub", "depth", "filters with a constant gain" (no model is stated for the moving-state profile), exclusion restriction. "Design responses" packs six rules into thirty lines; work rule (iii) through Table 5's numbers or cut (ii) and (v).
- **m16.** Table 1 credits A6.2 with the retailer example; the survey never uses it.

*Mathematics and exposition*

- **m17.** Cor. 3.1 adds subjective alphas held under different beliefs. The content is the position identity x_i = w_i(n̄ − u_t) + a_i·D^i_t[p_{t+1}] with Σ a_i·D^i_t = 0, which makes realized active profit zero-sum. State it.
- **m18.** Table 6, row 1. κ_ρ − κ = ρσ_eσ_ε(σ_e² − σ_ε²) / [(σ_e²+σ_ε²)(σ_e²+σ_ε²−2ρσ_eσ_ε)]. So κ_ρ < κ holds for positive correlation only when the analyst is less precise than the market. Add the condition.
- **m19.** Prop. 3.4. Add a case where condition (ii) fails, so that students do not take the result for a law: with payoffs (0, 1, 3) and a non-monotone binary signal, a view of −0.23 comes with an expected price change of +0.65 (R9).
- **m20.** Remark 3.5. Table 11 prints a growth gain of 0.00505 above the mutual information of 0.00503; ½IC²/(1−IC²) exceeds −½ln(1−IC²) for every IC (R6), so the mean–variance gain is not the quantity the cited bound concerns. The remark is outside the stated prerequisites. Cut it or confine it to "equal to first order".
- **m21.** Prop. 3.9 has no worked example in the text. Add one (κ = 4%, ϱ_h = 25%, ν_h = 50% gives IC = 0.07) and show the KPI case in the same terms, where ϱ_hν_h is corr(N,Y)².
- **m22.** Table 9 omits KP's evidence for the "early" and "yardstick" routes (Johnson–Kim–So; Christensen et al.) and F2's Brown et al., Lou–Polk, Barber et al. and Dessaint et al. Call the table "principal findings" or add rows.
- **m23.** §3.5, eq. (27) and Prop. 3.7. Forced selling makes the non-fundamental position respond to the price, and "losses raise Λ" makes risk capacity state-dependent; (M3) and (M2) rule out both. Say that these are reduced forms outside Assumption 2.1, as F2 does (l.249: membership of the non-fundamental group "is not fixed").

*Presentation*

- **m24.** Table 4 lands mid-sentence in §2.7 (p. 11); Figure 2 precedes §3.7 (p. 26); Tables 10–11 follow the end of the text. §1.1 cites [KS §4.1] for "near 0.4", a KPI-level figure from KS §4.2.
- **m25.** Nine findings are reported in §3 and again in Table 9. Keep magnitudes in one place.

---

## Answers to the six questions

**1. Definitions and prerequisites.** Mostly yes for the core objects (alpha, the market, the legs, the wedge, the anchor). No for the bridge between the two market models (M5), for the jargon of the KPI notes (m15), and for the survey's own symbol collisions (m14). The stated prerequisites do not cover filtering, instrumental variables or information theory, each of which is used.

**2. Following the arguments.** Proofs are complete and the limiting cases are given. Three arguments cannot be followed as written: how (K1) sits inside Assumption 2.1 (M5); why eq. (17) extends to any calibrated forecast, which it does not (C1); and how a resale chain of risk-neutral holders yields an average-expectation price (M6). Table 3 is useful but incomplete, and several F2 symbols are renamed silently (m14).

**3. Fidelity.** Equations and reported figures are reproduced accurately in the great majority of cases. The exceptions are selective reporting on crowding (M4), the event rate (M2), the survey's inferences presented under KP's name (M7), and m1–m12. Table 7 records three disagreements as unresolved, which is right, but two of its ten rows are not disagreements between sources (m8) and one resolution is unsupported (M4).

**4. Sequence and depth.** The order (identity, then links in the order information travels, then the chain, then disagreements) is teachable. Missing: the bridge of M5; a worked example of the chain law; the KPI model restated in chain terms; a failure case for Prop. 3.4. Expendable: Remark 3.5; the bibliographic row of Table 10; half of "Design responses"; the duplication between §3 and Table 9. Simpler routes: state Cor. 3.1 through positions (m17); show Prop. 3.1(d) against F2's identity with a two-date numerical case instead of the regrouping argument.

**5. Evidence.** §4.1 states plainly that the corpus has no simulation and one data set, and §4.2 separates reported, reconciled and illustrative figures. All reported figures trace to KS and KP, and the numerical checks reproduce. Not traceable or not sound as stated: the "illustrative implications" (C1, M1), the 2,500 events (M2), and ten "Checked" statuses (M8). On the paper's account of its own checks, the index-effect row of Table 10 holds up: my read of the March 2024 working-paper text of Greenwood and Sammon finds 0.8% for additions in 2010–2020, with 0.3% occurring only as a demand shock and as a multiplier ([Harvard DASH copy](https://dash.harvard.edu/server/api/core/bitstreams/647cc3b7-4803-4748-b181-e5ec8b343de7/content); I read the first 100,000 of about 119,000 characters).

**6. Scope, exclusions, attribution, organization.** Four numbered sections, one title, 41 pages, and `newcommands.tex` byte-identical to the corpus copy: met. Including all seven documents and excluding wrappers, the macro file, derived artifacts and parallel syntheses is defensible; the footnotes need exact names (m13). Attribution is the weak point: two "deductions" are in papers the survey cites (M6, M9), tags blur inside paragraphs (M7), and the disclosure that F1 and F2 share an author with the survey must extend to Table 9 (M8).

---

## Readiness

**substantial revision required**

The structure can stand. The revision is local: the scope of κ = τa² in five places, the implications in §4.2, one canonical statement of the chain, the crowding paragraph, two added sentences on the market model, the statement and attribution of Prop. 3.5, the tags, and the status column of Table 9.

---

## Notes for the caller

- The device-side folder `synthesis_fable5.2/` currently contains another synthesis's files (`syntesis_astra.tex`, `sections/01–03`, `working/`, `figures/`). Check before committing output there.
- I listed the connected device folder (names only) and read nothing on the device; I edited nothing under `synthesis_fable5.2` or the corpus. My files are under `/home/claude/synth/work/review/`.
- No fact in this report comes from the memory snapshot, and nothing new about the user emerged that is worth saving.
