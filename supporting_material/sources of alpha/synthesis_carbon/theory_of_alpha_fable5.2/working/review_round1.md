# Referee report, round 1

**Paper:** "An Integrated Theory of Alpha in Fundamental Investing" (19 pages; `theory_of_alpha.tex`, 1,159 lines).
**Date of review:** 27 November 2026.
**Read:** the LaTeX source in full, the compiled PDF (all pages rendered; Figures 1 and 2 and Tables 2 to 6 inspected as printed), `references.bib`, `working/verify_theory.py`, `working/checks_output.txt`, `working/design_notes.md`; the reference survey's `sec2_problems.tex`, `sec3_solutions.tex` (to the recognition profiles), `sec3b_solutions.tex`, `sec4_evidence.tex`, and its `working_fable5.2/evidence_notes.md`.
**My computations:** `/home/claude/theory/review_scratch/referee_checks.py`, `extra_checks.py`, `extra_checks2.py`, with their `*_output.txt`. They were written from the paper's statements. Unlike the author's script, which draws the four components directly, they simulate a market (a Kalman-updating market belief, an AR(1) inelastic position, prices from market clearing) and build returns from prices.

Equation and table numbers are those of the PDF: (1) pricing, (2) recognition share, (3) information share, (4) value, (5) two sources, (6) price, (7) anatomy, (8) shares, (9) gap, (10) position, (11) forecast quality, (12) book, (13) the estimator of kappa. Tables: 1 notation, 2 assumptions, 3 components, 4 checks, 5 estimators, 6 published findings.

Marks used below: **[C]** verified by my own computation; **[D]** re-derived by hand; **[R]** read only, not independently verified.

---

## 1. Readiness judgment

**Ready after minor corrections. It should not be taught as it stands.**

Every numbered result is correct as derived. I re-derived each one and reproduced each in an independent simulation; no proof has to be redone and the structure of the paper should stay. Four passages, however, teach something the model does not support: the estimator table, the statements about the horizon, a silent assumption that every part of the market's error is recognized at one rate, and the abstract's account of who pays. Each is a local correction of a paragraph or a table. The other findings concern precision, leftover references to the sources, and one misstatement of how a published finding was checked.

Severity: **major** means wrong or misleading as it stands, on a point the reader's instructions made central. **Minor** means precision, completeness or presentation.

---

## 2. Findings, most serious first

### Finding 1 (major). Five of the seven rows of the estimator table do not recover the term they name, or do so only under conditions the table omits

**Where:** Section 4.2, Table 5 (tex l.1013–1045); the paragraph on the published consensus (l.1047–1066); Section 4.4, items 1 and 2 (l.1142–1148).

The reader asked for alpha to be defined operationally and its terms identified. This table is where that is delivered, so it has to be exact.

| Row | Under the paper's own model | Evidence [C] |
|---|---|---|
| Reliability, information share | The slope is beta only for a view measured against the market's belief m_t, which l.1047 says is not observed. Against the price the slope at resolution is (σ_Q²+σ_Ψ²)/Var(G). The "R² at resolution" is κσ_N²/(σ_N²+σ_Ψ²), not κ. The first formula needs σ_N², for which no estimator is given. | Slope on the view against m_t 0.1996 (beta 0.20); on the gap against the price 0.2377 (closed form 0.2381). R² 0.01753 against κ = 0.0180 and κσ_N²/(σ_N²+σ_Ψ²) = 0.0176. |
| Kappa-hat, eq. (13) | Equals κ only for a forecaster who knows what is priced and whose forecast is calibrated. For one who cannot see the priced part it is a loading that overstates both κ and her own R² about the unpriced part. It is not scale-free. The row label, "when only a published consensus is observed", suggests the opposite. | Knows m_t: 0.200 and 0.200 (κ = 0.20). Blind, calibrated: 0.250, while her R² about N is 0.187. With the paper's analyst (coverage 9%): 0.044 against κ = 0.018 and a true R² of 0.012. Forecast doubled: kappa-hat 0.399 while τ·a² stays 0.1995. |
| Recognition | The slope ratio is ρ_h for views against m_t. Against the price it is c_h/(ω_Q+ω_Ψ), which mixes ρ_h with δ_h. | At 12 months 0.498 for the view against m_t and 0.549 for the gap against the price (ρ = 0.50). All six horizons in output block J. |
| News share, decay, σ_Ψ | The stated reason is false in this model. News variance measured from date t is ρ_hσ_N², which is bounded by σ_N² and concave, like the pressure term. Variances at three horizons do not separate the two. What identifies pressure is the autocovariance: Cov(R_{t,h}, R_{t+h,h}) = −δ_h²σ_Ψ². | News variance 7.7, 50, 83, 95, 99 at 1, 12, 60, 240, 1,200 months; pressure variance 0.5, 3.4, 4.5, 4.5, 4.5. Var(R_12)/(12 Var(R_1)) is 0.544 with pressure and 0.542 with none. Autocovariance over five seeds of 2×10⁶ paths: −1.269 (s.e. 0.013) against −1.266 at 12 months; −0.0245 (s.e. 0.0038) against −0.0268 at one month. |
| Pressure in place | The slope of the return on −Ψ-hat is δ_h only if Ψ-hat is a conditional expectation of Ψ_t (its error uncorrelated with it) and the impact Λ is right. No estimator of Λ is given. | 0.747 in that case; 0.373 with a classical measurement error of equal variance; 0.500 with Λ overstated by half (δ = 0.75). |
| κ_η | The R² of her forecast against the announced number, net of the market's expectation, is (1−ρ_h)κ_η. That is the product that enters (11), but it is not κ_η. | 0.0248 against κ_η = 0.05 and (1−ρ)κ_η = 0.025. |
| Implementation | Correct as stated. | Proposition 3.3(c) holds to 10⁻¹⁶. |

Derivation of the autocovariance [D]: increments of m_t over disjoint periods are uncorrelated because m_t is a martingale, and Cov(Ψ_{t+h}−Ψ_t, Ψ_{t+2h}−Ψ_{t+h}) = σ_Ψ²(2φ^h − 1 − φ^{2h}) = −δ_h²σ_Ψ².

**Revision.**
1. Add a "Conditions" column to Table 5.
2. Reliability and recognition rows: say that the views must be measured against m_t; that with only the price the slopes estimate ω_Q+ω_Ψ and c_h; and that m_t has first to be recovered from an estimate of Ψ_t.
3. Kappa-hat row: relabel it "for a calibrated forecast by a forecaster who knows what is priced; otherwise a loading that overstates κ". Give τ·a² as the scale-free form. The reference survey's Table 6 carried this warning ("priced and unpriced cannot be told apart, and τ·a² exceeds κ") and the rewrite dropped it.
4. Replace the fourth row: "−Cov(R_{t,h}, R_{t+h,h}) = δ_h²σ_Ψ². Two horizons give φ and σ_Ψ. Then ν_h = 1 − 2δ_hσ_Ψ²/Var(R_{t,h}). Record: returns over adjacent periods at two or more horizons." Delete "news variance grows with the horizon".
5. Pressure row: add the two conditions and say that Λ needs flows with a source of exogenous variation.
6. κ_η row: say that the R² estimates (1−ρ_h)κ_η.
7. Section 4.4, item 1 is circular as written, because Table 5 defines ρ_h by this slope ratio. State the restriction that can fail: slope at h divided by slope at resolution equals [Var(R_{t,h}) − 2δ_hσ_Ψ²]/σ_N², where σ_N² is the news variance at resolution. Item 2 attributes τ to "the estimator (13)", which defines kappa-hat; and its prediction is not derived, since attention is not in the model. Say that it is a conjecture.

### Finding 2 (major). The statements about the horizon are properties of the calibration, not results of the model

**Where:** Section 1.1, result 2 (l.100–101: "noise dominates short horizons and truth long ones"); Implication 5 (l.910–911: "The share of truth in the return rises with the horizon, and the share of noise falls").

Equation (8) is correct. What is general is that ρ_h rises, so truth's share of the *news* variance rises. Shares of the *return* variance also depend on ν_h, which is not monotone.

Evidence [C], shares from (8):

| Parameters | h = 1 | 3 | 12 | 36 | 120 | 600 |
|---|---|---|---|---|---|---|
| σ_N 10, σ_Ψ 10, H_ρ 1, half-life 100: truth | 0.487 | 0.711 | 0.787 | 0.669 | 0.464 | 0.336 |
| σ_N 10, σ_Ψ 10, H_ρ 100, half-life 0.15: noise | 0.005 | 0.014 | 0.045 | 0.086 | 0.097 | 0.043 |
| same: pressure (decay plus flows) | 0.995 | 0.986 | 0.949 | 0.883 | 0.786 | 0.700 |
| σ_N 10, σ_Ψ 4, H_ρ 24, half-life 2: noise | 0.287 | 0.311 | 0.343 | 0.261 | 0.120 | 0.029 |
| Paper's calibration: ν_h | 0.9400 | 0.9382 | 0.9368 | 0.9442 | 0.9528 | 0.9561 |

Truth's share can peak and fall. Noise's share can rise. Pressure, not noise, can dominate short horizons, and truth need not dominate long ones. Even in the paper's calibration ν_h falls before it rises.

The limits [D]: as h grows, truth's share tends to σ_N²/(σ_N²+2σ_Ψ²). As h shrinks, with ρ_h = h/(h+H_ρ), noise's share tends to (σ_N²/H_ρ)/(σ_N²/H_ρ + 2|ln φ|σ_Ψ²). The reference survey's Remark on the horizon had the condition for ν_h to rise from the start, H_ρ greater than about 2/|ln φ|. That is 17.3 months here, against H_ρ = 12.

**Revision.** In result 2 and Implication 5 write "in the calibration" and add the two limits: noise dominates short horizons when news variance arrives faster than pressure variance, σ_N²/H_ρ > 2|ln φ|σ_Ψ², and truth dominates long ones when σ_N² > 2σ_Ψ². Say that ρ_hν_h can peak at an intermediate horizon when recognition is fast and pressure is large and persistent. The rule "hold to the horizon that maximizes ρ_hν_h" then has content.

### Finding 3 (major). The theory assumes that every part of the market's error, including the part the investor has found, is recognized at the same rate; the paper does not say so

**Where:** Assumption 2.2(c) (l.243–246); its row in Table 2 (l.393–396); Theorem 3.2 case (a); the first term of (11) and (12).

The public news is one signal about v. So Q_t is recognized at the market-wide rate ρ_h. That is harmless in the textbook case of coverage one. The paper's own generalization, reliability times coverage (eq. 3), is the case where it bites: an analyst with a narrow thesis wants the rate at which *her* part is recognized.

Evidence [C]. Split the payoff into the part she researches (sd 3) and the rest (sd √91), each with its own public signal, and hold the overall share of the market's uncertainty removed at 0.50:

| Recognition of her part | IC² of her best forecast | ν_hρ_hκ of (11) | Slope of the return on x_t |
|---|---|---|---|
| 0.50, uniform as in the paper | 0.0085 | 0.0084 | 0.50 |
| 1.00, a catalyst for her thesis within the horizon | 0.0343 | 0.0084 | 1.01 |
| 0.10, her part recognized slowly | 0.0004 | 0.0084 | 0.11 |

The first term of (11) is off by the factor (ρ_{Q,h}/ρ_h)², here 4 and 1/25 [D].

**Revision.** Add to Assumption 2.2(c): "The news is about the payoff as a whole, so every part of the market's error is recognized at the same rate." Add to Table 2: "If the part she has found is recognized at its own rate ρ_{Q,h}, replace ρ_h by ρ_{Q,h} in (10), and the first term of (11) becomes ν_hρ_hκ(ρ_{Q,h}/ρ_h)². The general statement of Theorem 3.3 still holds with truth split by part." Note in Table 5 that the slope ratio on her own views estimates ρ_{Q,h}. That is the rate that matters for her alpha, and it is not the ρ_h in the variance share ν_hρ_h.

### Finding 4 (major). The abstract's account of who pays contradicts Proposition 3.1, Table 3 and Implication 4

**Where:** Abstract, l.50–54.

The abstract maps the two sources onto "two expected changes: the market's belief moves, and pressure on the price decays or arrives", and says of the second that it "is the return to risk capacity, and it is paid by those who trade for other reasons". In the body only the *decay* of pressure in place is a premium paid by inelastic holders. A forecast of pressure that *arrives* is a disagreement about the next price. It is zero-sum among fundamental investors: Table 3 has "Fundamental investors who did not expect the flow", and Implication 4 has "Truth, noise and flows are disagreements". The split of Proposition 3.1 is disagreement against premium, not belief against pressure [D].

**Revision.** "An investor's alpha over a holding period is her expectation of two changes, in the market's belief and in the pressure on the price. Where her expectation differs from the market's, about the payoff, the coming news or demand yet to arrive, the return is to information and is zero-sum among investors who trade on value. The expected decay of pressure already in place is the return to risk capacity, and it is paid by those who trade for other reasons."

### Finding 5 (minor). Theorem 3.2 uses four things that are not in the numbered assumptions

**Where:** Section 3.3, l.627–679; Assumption 2.4 (l.270–289).

1. **Q_t independent of what the market knows.** Only ε_a and N_t are assumed independent of F_t. The proof needs Q_t independent of Ψ_t ("a sum of three independent normal variables that is independent of Ψ-hat"). N_t independent of Ψ_t does not imply it: Q_t and N_t−Q_t can load on Ψ_t with opposite signs [D]. Fix: "Q_t, N_t−Q_t and ε_{a,t} are independent of each other and of everything the market knows."
2. **The diffuse prior about m_t.** It is stated in the theorem and absent from Assumption 2.4 and Table 2. It is strong: an investor who follows the price history and public news has a prior about m_t, and the price level is then informative about pressure. Evidence [C], best linear forecast from the valuation and the price at 12 months:

   | Prior sd of m_t | IC² | Weights on (valuation, price) |
   |---|---|---|
   | diffuse | 0.0152 | +0.131, −0.131 (case b) |
   | $10 | 0.0155 | +0.130, −0.144 |
   | $5 | 0.0165 | +0.129, −0.180 |
   | $2 | 0.0211 | +0.120, −0.347 |
   | 0, she knows m_t | 0.0321 | +0.100, −0.750 (case a) |

   Fix: make it Assumption 2.4(d), and give it a row in Table 2 with the two limits.
3. **How the valuation is formed.** Assumption 2.4(b) writes s_t = m_t + Q_t + ε_{a,t}. With coverage below one, the valuation inherits the market's belief on everything she has not researched. Case (b) then has an analyst who uses m_t for the unresearched part and cannot see m_t. If she anchors on the *price* and adjusts for what she has found, the gap is Q_t + ε_{a,t} with no pressure in it, and c_h = ρ_hβ: simulated slope 0.0994 against 0.100, and the slope of −Ψ_t on the gap is 0.000 [C]. If she values from scratch, coverage is one. Fix: one paragraph after Assumption 2.4 naming the three constructions and saying which one Corollary 3.1 describes.
4. **She knows the parameters, including her own reliability.** Theorem 3.2 gives the alpha of a calibrated investor. See Finding 6.

Also stated before the theorem and not in an assumption: the pressure estimate has an error independent of the estimate. That is the posterior form, and it matters for Table 5 (Finding 1).

### Finding 6 (minor). Definition 2.1 uses one symbol for the investor's stated forecast and for the correct conditional expectation

**Where:** l.316–343; Proposition 3.1 (alpha under any beliefs); Section 3.5, l.811–813 ("her alphas when her forecasts are correct").

The definition says alpha is "the investor's expectation". The three properties are then said to hold "for any correct conditional expectation", and a slope below one is read as "alphas are overstated". Two objects are in play. Evidence [C]: alphas overstated threefold have a calibration slope of 0.333 and the same correlation (IC² 0.0321), but Var(stated)/Var(R) = 0.289, and E[wR] = 0.050 against E[w·stated] = 0.150. Resolution and realized alpha fail for the stated forecast.

**Revision.** Define α_{t,h} = E[R_{t,h} | her information] under the true law. Call her number the stated alpha. Say that the calibration slope maps one into the other, that Theorems 3.2 and 3.3 compute the first, and that Proposition 3.1 concerns subjective expectations.

A sentence would also complete the claim that the definition is one object for a position, forecasts and a book. For J independent positions the risk-limited book earns E[IR*²]/γ, so equation (4) and Proposition 3.3(b) are the same statement [D].

### Finding 7 (minor). Table 2: three entries are inaccurate and three readings are incomplete

**Where:** l.367–414.

| Row | "What it says" | "If it fails" |
|---|---|---|
| 2.1(a) | Accurate. | Accurate. With λ = 0 the premium is zero too, so "less the premium" is vacuous. |
| 2.1(b) | Accurate. | Fair. |
| 2.2(a) | Incomplete. The assumption removes all disagreement among the investors who set the price. After it, the zero-sum identity of Proposition 3.1 is 0 = 0 inside the group, and all information alpha belongs to an investor who is outside the clearing condition. Say that investor A is the limit of a fundamental investor whose capacity goes to zero, so that her counterparties are the others in proportion to w_i. | Fair statement of Allen, Morris and Shin [R]. |
| 2.2(b) | Accurate. | Fair to first order. |
| 2.2(c) | "Cash paid out counts" is not in the model: there is no interim cash, and Definition 2.1 has no cash term. Mark it as interpretation. The reading omits uniform recognition (Finding 3). | Accurate. |
| 2.3 | Omits "fundamental investors know u_t": the price-setters never mistake pressure for news. | "If pressure is permanent, δ_h = 0: it earns no premium" contradicts Proposition 3.1, by which every fundamental investor expects −λu_t per period whatever the process of u_t. With φ = 1 the proof of Proposition 3.2 gives c_k = kλ: the footprint is (T−t)λu_t and the expected one-period change is −λu_t [D, C]. The premium survives as carry; what disappears is the reversal. The reference survey said this ("the reward is the carry and not a reversal"). The sentence on flows that respond to news is accurate. |
| 2.4(a) | Accurate. | Accurate. |
| 2.4(b,c) | "Her error" must mean ε_a only. Her valuation error shares the market's error on everything she has not researched. | "β falls and can be negative" holds only when σ_a > σ_Q, that is β < 1/2. With σ_Q = 6 and σ_a = 3, a correlation of −0.5 between ε_a and Q_t *raises* β from 0.80 to 1.00; with σ_Q = 3, σ_a = 6 it lowers β from 0.20 to 0 [C]. The reference survey had the condition (the sign depends on who is more precise). |

**Revision for 2.3:** "If the position is permanent, its price impact is λ times the periods remaining. The carry of λu_t per period is still earned, but nothing reverses before the payoff, and a given footprint pays a negligible amount per period when the payoff is distant."

### Finding 8 (minor). Five implications claim more than the model delivers

**Where:** Section 3.6, l.886–941.

- **Implication 7** (l.930–936). Entry, the cost of research and the Grossman–Stiglitz argument are not in the model. There is no private information among the price-setters, and they know u_t, so pressure hides nothing from them. Pressure confounds only the outside investor of case (b). Label the paragraph as an argument from the literature.
- **Implication 4** (l.903–908). The erosion statements are comparative statics that are not derived. With κ = reliability × coverage, a rise in the market's precision on parts she has *not* researched raises her coverage and her κ [D]. Say "competing research on the same part".
- **Implication 3** (l.899–901). "Shrunk twice", by β and then ρ_h, gives 0.2 × 0.5 × $10 = $1.00, or 1.8% of the price. The example cited, 2.4%, is case (b): it shrinks by ω_Q, not β, and adds a pressure term [C]. Cite the $0.70 on the $7 view, or reword.
- **Implication 6** (l.921–928). The invariance K/τ_m is exact only at resolution with no pressure in place. At twelve months the sum of IC²/(1−IC²) rises from 0.02281 at J = 1 to 0.02341 at J = 50 [C]. The effect is second order, and the sentence does begin "for research held to resolution", but "however it is spread" and "does not multiply" should carry "to first order". It also assumes precision proportional to effort, which the reference survey stated.
- **Implication 5.** See Findings 2 and 9.

### Finding 9 (minor). The fundamental law: the treatment respects the reader's position, with three loose ends

**Where:** l.844–880, l.915–919.

Proposition 3.3 is exact [C], and the law is presented as part (c) without its second term, with its conditions. That is the right treatment. But:

1. "The law is not used in this paper" (l.867–868) sits next to equation (12) and Example 3.3, which have the law's form. The example's 0.30 is 0.6 × 0.0918 × √30 = 0.302 [C]. The difference is real: the coefficient is against the best book, the ratio is a root-mean-square ceiling, and independence and correct alphas are assumed. Say this where (12) is displayed, because a reader will recognize IR ≈ TC·IC·√J in it. Say also that (12) treats TC* as a constant across realizations of her information.
2. Example 3.3 gives a number, 0.6, to a quantity the paper says cannot be measured. Say that it is hypothetical.
3. Implication 5 uses breadth arithmetic, "the number of views times κρ_hν_h", without the conditions the paper has just stated for it: independence across names and across successive holding periods. The reference survey's Remark carried them. Restore them, and say that the comparison is of attainable ratios.

### Finding 10 (minor). "Resolution" is used outside the approximation on which Proposition 3.2 rests

**Where:** Proposition 3.2 (l.475–490); Example 3.2 (l.798–799); Example 3.3 (l.877); Implication 6 (l.921–922); Table 5.

Equation (6) holds up to terms of order φ^{T−t}; the exact coefficient is Λ(1−φ^{T−t}) [D, C]. At the payoff date the return is N_t − Ψ_t: decay is complete and no flows remain, so Var(R) = σ_N² + σ_Ψ². That is not the limit of (8) at ρ = δ = 1, which is σ_N² + 2σ_Ψ². Hence IC² at resolution is κσ_N²/(σ_N²+σ_Ψ²) = 0.0176 (simulated 0.0175), not κ = 0.0180; the formula's limit is 0.0172. The thirty-name ratio is 0.733, not 0.74. And IC²/(1−IC²) = κ/(1−κ) needs no pressure in place at t [C].

The numbers barely move. The statements need "pressure aside", and Proposition 3.2 should say "up to terms of order φ^{T−t}" in its statement and not only in its proof.

### Finding 11 (minor). Slips in the worked numbers

All other worked numbers reproduce [C].

- **Example 3.3** (l.876). (30 × 0.0084/0.9916)^{1/2} = 0.504, not 0.51. The unrounded IC² of 0.008431 gives 0.5051. The mean of IR* is 0.5006, and the unconditional ratio of the best book across periods is 0.499. Print 0.50. The 0.30 stands.
- **Example 3.2** (l.798). 0.47 × 0.018 is 0.00846, which rounds to 0.0085. The unrounded product 0.4684 × 0.018 = 0.00843 gives the printed 0.0084. Print 0.468.
- **Example 3.1, last sentence** (l.711). "The same gap is worth more than twice as much once she knows what it is made of" holds for the $3 of forced selling she happens to find. Had she found no pressure, the same $10 gap would be worth $1.00, less than $1.31. Averaged over what she might find it is worth $1.31. Knowing raises IC², not the alpha of a given gap [D, C]. Reword: "once she knows that $3 of it is pressure".
- **Example 3.1 and Section 1.1.** By (9) the gap is the valuation *less the premium still to be earned* less the price. "$65 against $55 is a $10 gap" therefore requires the $65 to be a value discounted at the benchmark rate. Say so once.
- **Figure 2.** The bar segments have widths 1.90, 0.43 and 7.57 against 1.90, 0.48 and 7.62 in the table beneath, because of the two gaps of 0.05. Not visible; noted for completeness.

### Finding 12 (minor). The claim "in one sentence" covers two of the four components

**Where:** l.89–91; abstract l.57–60.

"Alpha is the expected closure ... of the gap between an investor's valuation and the price" is Theorem 3.2 without its last line. An investor with no gap and a signal about the coming news or about flows has alpha by Definition 2.1 and by (11). Add "plus what she can forecast of the coming news and of flows".

### Finding 13 (minor). Two of the four identifications with the practitioner's list are partial, and the abstract and introduction state them flatly

**Where:** abstract l.56–57; l.81–87; Table 3.

"Positioning" is identified with the decay of pressure in place. The practitioner's meaning, crowded holders and the distribution of flows to come, is outside the model, as the caption of Table 3 concedes. "Expectations, the beauty contest" is identified with noise in public news, while higher-order beliefs are assumed away by 2.2(a), as Table 2 concedes. Both readings are defensible. Write "correspond to" in the abstract and add a clause on what each leaves out.

The paper should also turn its statement that alpha depends on the benchmark into a formula. Against a benchmark that conditions on pressure, the return is ρ_h(N_t+η_h) + ξ_h, the decay term leaves (10) and (11), and the shares are of ρ_hσ_N² + δ_h(2−δ_h)σ_Ψ² [D]. It is one line, and it answers "alpha against which benchmark".

### Finding 14 (minor). Section 4.2 reuses v for the reported number without saying so, and drops the reaction coefficient

**Where:** l.1047–1066.

Here v is "the number to be reported" and ρ_h = 1 at the release. Table 6 says "ρ_h at one release is small". Both are right for different objects, and a student will see a contradiction. Separately, "Cov(S,Y) = σ_N²" holds only if the return responds one for one to the number. In general it is ψσ_N²: 30.0 at ψ = 0.4 with σ_N² = 75 [C]. The ratio (13) is unaffected: kappa-hat is 0.200 at ψ = 1 and 0.200 to 0.201 at ψ = 0.4. State both points. The reference survey flagged the first explicitly.

### Finding 15 (minor). Table 6: one row was not "verified for the reference survey", and several glosses go beyond the finding

**Where:** l.1083–1086, Table 6 (l.1088–1135), `design_notes.md` ("checked items only").

Row-by-row comparison with the reference survey's Table 9 [R, except where noted]:

| Row | Faithful to Table 9? | Status in Table 9 | Comment on "what it bears on" |
|---|---|---|---|
| McLean–Pontiff | Yes | Checked | The 26% out-of-sample decline is at least partly statistical. In the model's terms it bears on calibration (an overstated β). Only the further decline after publication bears on erosion of κ. |
| Cohen–Frazzini | Yes | Checked | Fair. |
| Engelberg et al. | Yes | Checked | Fair. |
| Ball–Shivakumar | Yes, and closer to the abstract than the survey's row | **KP grade "a". The survey's evidence notes list "all KP-graded items other than the Schafhäutle–Veenman abstract" as not checked.** | A share of a year's information is not the share of the market's uncertainty removed. The direction holds; the identification with ρ_h is loose. |
| Mitchell et al. | Yes | Checked | These cases have no contractual payoff date. Write "convergence can fail even where the mispricing is an arbitrage relation". |
| Schafhäutle–Veenman | Yes, shortened | KP "v"; abstract checked | Fair. |
| Gabaix–Koijen | Part of the row | Aggregate figure checked; stock-level figures "checked earlier" | The survey's row gives about 1 for an individual stock and about 5 for the aggregate market. The paper keeps the aggregate figure to say "λ is large" in a one-stock theory. The multiplier corresponds to Λ, not λ, and the stock-level figure is the relevant one. Give both, with the second marked as not rechecked. |
| Greenwood–Sammon | Yes | Checked | One of several explanations. Write "is consistent with". |
| Wardlaw | Yes | Checked | Fair. |
| Brown et al. | Yes, shortened | Checked | The finding concerns drawdowns when the fund industry is in distress, not bad news about the stock. Write "pressure is correlated across holders in distress". |
| Akepanidtaworn et al. | Yes | Abstract checked | Fair. |
| von Beschwitz et al. | Yes, shortened | Checked | Fair. |

The sentence "Each is as stated in the paper's abstract or text, as verified for the reference survey" is therefore false for the Ball–Shivakumar row, and so is the design note. I compared that row with the abstract on RePEc (ideas.repec.org/a/bla/joares/v46y2008i5p975-1016.html) [C]: the figure of 1% to 2% and the words "average quarterly announcement" are there, and the journal, volume, issue and pages match the bibliography. The content stands; the statement of provenance should be corrected, or the row marked as checked at this review.

Otherwise the paper is clear about what is simulation (Section 4.1, "say nothing about markets"), what is at second hand (Section 4.3) and what is illustration (the calibration, both figures, the one data set).

### Finding 16 (minor). Leftover baggage from the sources

The instruction was to remove the baggage of the original sources and everything that does not matter. The comparison of sources is gone. These remain and can go without loss to a PhD reader, who will not have the survey:

- Section 1.2 "Scope" and its footnote (l.110–126). They are about the survey and the seven manuscripts, with a file name. Keep at most "Results that belong to the published literature are cited where they are used; the rest is derived here."
- l.851–858, the mapping to "that survey's summary table". It is a note to the commissioning reader and belongs in the design notes.
- l.946–947 ("The seven manuscripts behind the reference survey contain no simulation and one data set"); l.1140 ("in the material behind this paper"); l.1084–1085 ("as verified for the reference survey").
- "The one data set" (l.1068–1079). A proprietary sample known only by three correlations, scored by an undefined model against an undefined return target, with "KPIs" undefined. It illustrates (13) and by the paper's own account validates nothing. Cut it, or reduce it to two sentences labeled as an illustration. The Monte Carlo row of Table 4 already illustrates the estimator.
- Table 4, row "Recognition, eq. (2)": the claim paying 120 or 80 is an example from a source that appears nowhere else in the paper. Its payoff is binary, so it is not an instance of (2) as printed. It is an instance of the survey's more general proposition (variance removed 0.25; view $6.00; expected price change $1.50 [C]).
- Bibliography entry `paleologo2026ictc`: "supplied in two drafts" is a note on process.

### Finding 17 (minor). The descriptions in Table 4 overstate the independence of three checks

My simulations confirm all the results, so nothing turns on this. But:

- The Proposition 3.2 row evaluates the recursion at the closed form. That checks the identity Λ(1−φ^k) = φΛ(1−φ^{k−1}) + λ, not "the clearing condition for the conjectured price". A backward induction that does not use the conjecture is in `extra_checks.py`.
- The Theorem 3.1 row draws the four components with the stated variances and adds them. It checks the arithmetic of the shares, not that returns built from prices decompose that way. The author's CHECK 5 does the latter for Var(R) and the slopes.
- The Eq. (4) row compares the simulated profit with a "closed form" evaluated at the *simulated* IC² (0.03226, giving 0.01667). The theory's IC² of 0.03214 gives 0.01661. I obtain 0.01660 against 0.01661.

All the numbers in Table 4 match `checks_output.txt` [R].

### Finding 18 (minor). Notation, definitions and layout

- **Missing from Table 1:** c_h (central to Theorem 3.2, and never named in the text), σ_Q, σ_a, σ_e, Ψ-hat, e_t, m-hat, H_ρ, ι, τ_a, τ_m, n-bar, w_i, F_t, E^M, E^A, y_h, σ_η, ζ_t, γ, V, J, Σ, the paper book, the overlay d, TC, m^pub, a, b, r, τ, K.
- **Overloaded symbols:** τ (the precisions τ_a, τ_m and the exchange rate τ); a (the capacity a_i, the subscript of ε_a and σ_a, the correlation a); w (weights w_i, a position w_t, a book); d (the raw view d_t and the overlay); k (the index in c_k and the response of flows to news).
- l.291: "Three numbers summarize her research" introduces a random variable, the calibrated view, and then a fourth quantity, coverage. Two numbers suffice: reliability and coverage.
- The superscripted alpha of Proposition 3.1 is not covered by Definition 2.1.
- "Variant perception", "the beauty contest" and "KPIs" are used without a line of explanation.
- Table 6 floats into the enumerated list of Section 4.4 (p.17) and splits it between items 2 and 3.

---

## 3. Mathematics: result by result

"Correct" means correct as stated. All simulation differences are within sampling error.

| Result | Verdict | Evidence |
|---|---|---|
| Eq. (1), pricing | Correct | [D]. [C] Prices found by a root search on excess demand at every node of a random four-period trinomial tree with five investors holding different beliefs satisfy (1) to 3×10⁻¹⁴. |
| Proposition 3.1, eq. (5) | Correct | [D]. [C] Same tree: the alpha identity, including for the outside investor, to 3×10⁻¹⁴; positions to 6×10⁻¹⁴; active positions sum to zero to 2×10⁻¹³; weighted alphas to 7×10⁻¹⁵; realized active profits cancel state by state to 5×10⁻¹². |
| Eq. (2), recognition share | Correct | [D]. [C] Share of posterior variance removed at 12 months 0.5002; Var(m_{t+12}−m_t)/σ_N² = 0.5000; the profile h/(h+H_ρ) at six horizons. |
| Eq. (3), information share | Correct | [D]. [C] Var(x)/Var(N) = 0.01800; corr(x,N)² = 0.0179; slope of N on the raw view 0.1996. |
| Eq. (4), value | Correct for a correct conditional expectation with constant conditional variance | [D]. [C] Expected profit 0.01660 against 0.01661 at γ = 2; certainty equivalent 0.00828 against 0.00830; profit equals the covariance of positions with returns. |
| Proposition 3.2, eq. (6) | Correct up to terms of order φ^{T−t}, which the statement omits and the proof gives | [D]. [C] Backward induction by regression on 4×10⁵ simulated paths, without the conjectured form: coefficient on m_t between 1.001 and 1.005; coefficient on u_t within 0.004 of Λ(1−φ^k) for k = 1 to 30 (values 0.05 to 0.44). Thirty months from the payoff the coefficient is 3.1% below Λ. See Finding 10. |
| Theorem 3.1, eqs. (7), (8) | Correct | [D]. [C] Returns built from prices, 2×10⁶ paths, horizons 1, 3, 6, 12, 24, 60: the four shares match (8) to the third decimal at every horizon (12 months: 0.4681, 0.4680, 0.0237, 0.0395 against 0.4684, 0.4684, 0.0237, 0.0395). Var(R) 53.40 against 53.375. Largest correlation between components 0.0016. Mean return −0.005 (s.e. 0.005). |
| Theorem 3.2, eq. (10) | Correct under its stated suppositions and two unstated ones (Finding 5, items 1 and 3) | [D]. [C] Regression of the return on (s−m-hat, Ψ-hat): none of the pressure identified 0.1304 against c_h = 0.1310; 30% identified 0.1215 and −0.748 against 0.1220 and −0.750; 70% identified 0.1091 and −0.748 against 0.1096 and −0.750; all identified 0.0994 and −0.7503 against 0.1000 and −0.750. Calibration slopes 0.996 to 0.999. |
| Corollary 3.1 | Correct | [C] Slopes of the three parts on the gap 0.1906, 0.7617, 0.0477 against 0.1905, 0.7619, 0.0476. |
| Reference point (l.745–757) | Correct | [C] Slope 0.0642 against 0.0643. |
| Theorem 3.3, eq. (11) | Correct; its first term rests on uniform recognition (Finding 3) | [D]. [C] Research only 0.00832 against 0.00843; with decay 0.03207 against 0.03214; with a noise signal 0.03156 against 0.03185; all four 0.05725 against 0.05754. Case (b): 0.01505 against 0.01518, which is 0.00803 + 0.00113 + a cross term of 0.00602. |
| Proposition 3.3 | Correct | [D]. [C] (a) and (c) to 10⁻¹⁶ over 2,000 random pairs of books; no random book beats IR*; the overlay earns nothing when the paper book is the best book. (b) Mean of IR*² 0.25482 against 0.25508. |
| Eq. (12) | Correct to first order, given independence, correct alphas and a constant TC* | [D]. See Finding 9. |
| Eq. (13) | Correct under conditions only partly stated: the forecaster knows what is priced, and the forecast is calibrated | [D]. [C] See Finding 1. |
| Calibration paragraph (l.568–577) | Correct | [C] ρ 0.50, δ 0.75, sd $7.31 (13.3%), ν 0.9368; shares 46.8%, 46.8%, 2.4%, 4.0%; one month 86.8% noise and 7.2% truth; five years 79.1% truth. |
| Example 3.1 | Numbers correct; last sentence overstated (Finding 11) | [C] 0.20, 9%, 1.8%; 47.25; $1.90, $7.62, $0.48; $1.31 = 2.38%; upside 18.2%; $0.70 + $2.25 = $2.95. Conditional means in the simulation: 1.28 (s.e. 0.05) given a gap near $10; 2.94 (s.e. 0.21) given also pressure near −$3. |
| Example 3.2 | Correct to rounding | [C] 0.00843 (IC 0.092); 0.134; +0.0237, IC 0.179; +0.0234, 2.78 times research; 0.0152, 47% of 0.0321. |
| Example 3.3 | 0.51 should be 0.50; the rest correct | [C] Finding 11. |
| The one data set | Arithmetic correct | [C] a² 0.189; ab 0.1914, which is 11.96 times r; τ 0.0836; τ·a² 0.0158; r is 1.49 standard errors from zero under independence. |
| Figure 1 | Correct and legible | [C] The plotted functions equal (8) to 2×10⁻¹⁶ at 200 horizons. As printed, the decay band is not visible below about six months, where it is 0.3% to 1.6% of the variance. The caption's "two thin bands" is accurate from there on. The white label "Truth" on blue reads clearly. |
| Figure 2 | Correct | [C] Finding 11. |
| Table 3 | Shares correct; "who pays" consistent with Proposition 3.1 | [D] |
| Table 4 | Entries match the author's output; results confirmed independently | [R] for the match; [C] for the results. |
| Table 5 | See Finding 1 | [C] |

---

## 4. Format

| Requirement | Status |
|---|---|
| Four numbered main sections | Met: 1 Topic description; 2 Problem statement; 3 Proposed solution; 4 Simulations and empirical analysis. |
| Abstract | Present, one paragraph. See Findings 4, 12, 13. |
| Title | Single descriptive title, no subtitle. |
| Length | 19 pages (pdfinfo). |
| Notation table | Present; incomplete (Finding 18). |
| Bibliography | 27 entries and 27 distinct keys cited; none unresolved and none uncited [C]. The 25 entries shared with the survey are identical to the survey's [C]. BibTeX and LaTeX logs show no warnings; no "??" in the PDF [C]. The two new entries (Lo 2008; Poterba and Summers 1988) are [R]. |

---

## 5. What I verified and what I only read

**By my own computation [C]:** equations (1) to (13) and every numbered proposition, theorem and corollary; every worked number in Examples 3.1 to 3.3, the calibration paragraph and the paragraph on the one data set; the functions plotted in Figure 1 and the bar of Figure 2; each row of Table 5 against the model; the counterexamples of Findings 2, 3, 5 and 7; resolution of citation keys and identity of the shared bibliography entries; the Ball–Shivakumar row against the RePEc abstract.

**By hand [D]:** all proofs; the autocovariance identity; the limits in Finding 2; the factor (ρ_{Q,h}/ρ_h)²; the case φ = 1; the direction of β under a shared error; the benchmark that conditions on pressure.

**Read only [R]:** the agreement of Table 4 with `checks_output.txt`; the rows of Table 6 other than Ball–Shivakumar, which I compared with the reference survey's Table 9 and its status column but not with the original papers; the bibliographic details of Lo (2008) and Poterba and Summers (1988); the characterizations of Allen, Morris and Shin, of Grossman and Stiglitz, of Shleifer and Vishny and of Lo's "active component", which match my knowledge of those papers but were not checked against them here.
