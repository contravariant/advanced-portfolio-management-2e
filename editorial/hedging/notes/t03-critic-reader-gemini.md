# Turn 3 — `critic-reader` (Gemini) — Chapter 10: Manage Portfolio Risk

Target files reviewed (read-only): `chapter_hedging_wiley.tex` (§10.1–§10.1.1) and `chapter_limits_wiley.tex` (§10.2–§10.7), checked against `AGENTS.md`, `editorial/hedging/brief.md`, `../../newcommands.tex`, and the full book in reading order.

---

### 3.1 · error · §10.1 Table 10.2 - recommended trades have the wrong sign for Table 10.1's momentum exposure and lack a walkthrough

**What I found.** Every single recommended action in Table 10.2 (`tab:stockloadingsandcontributions`) moves the book *further* into its negative 12-Month Momentum exposure from Table 10.1, while the only stock that improves both factor risk and momentum exposure is labeled `DO NOT TRADE`. In addition, the prose introduces Table 10.2 and immediately moves to Box 10.1 without walking the reader through a single row.

**Evidence.** Table 10.1 (`tab:riskdecomposition`) reports `12 Mo Momentum` `$Exp = -320` ($M) and `MCFR = -5.76`. Reducing factor risk requires trades with $\Delta\text{NMV} \times \text{MCFR} < 0$; reducing the magnitude of a $-\$320$M Momentum exposure requires trades with $\Delta\text{NMV} \times \text{12-Mo Mo} > 0$. Checking every row of Table 10.2:
- `ADBE` (`NMV 123.3`, `MCFR -0.4`, `12-Mo Mo -0.32`, `BUY`): buying reduces factor risk, but makes Momentum *more* negative.
- `MSFT` (`NMV -13.2`, `MCFR 0.3`, `12-Mo Mo 1`, `SELL SHORT`): shorting reduces factor risk, but makes Momentum *more* negative.
- `CSCO` (`NMV 38.2`, `MCFR 0.5`, `12-Mo Mo .5`, `REDUCE`): reducing a long cuts factor risk, but makes Momentum *more* negative.
- `IBM` (`NMV -83.5`, `MCFR 1.4`, `12-Mo Mo 0.25`, `SELL SHORT`): shorting reduces factor risk, but makes Momentum *more* negative.
- `NVDA` (`NMV 5.0`, `MCFR -0.12`, `12-Mo Mo 1.2`, `DO NOT TRADE`): buying `NVDA` is the *only* row that both reduces factor risk ($\Delta\text{NMV}>0, \text{MCFR}<0$) and shrinks the $-\$320$M Momentum exposure ($\Delta\text{NMV}>0, \text{Mo}>0$), yet it is marked `DO NOT TRADE`.
- `INTC` (`NMV -51.9`, `MCFR -2.3`, `12-Mo Mo -0.52`, `COVER`): covering reduces factor risk, but makes Momentum *more* negative.

Every label in Table 10.2 is consistent with a portfolio that is *long* (`+$320M`), not short (`-$320M`), 12-Month Momentum. In the prose ("Table 10.2 contains the relevant information... The table further expands the risk decomposition at the stock level."), the reader is never told how to combine the signs of `NMV`, `MCFR`, and `12-Mo Mo` to arrive at `BUY`, `SELL SHORT`, `REDUCE`, `COVER`, or `DO NOT TRADE` — a hard stop on the chapter's first core skill.

**Proposed change.** Reconcile the signs across Tables 10.1 and 10.2 (either flip the signs of the `12-Mo Mo` loadings in Table 10.2 — preserving the existing `Action` column — or make `12 Mo Momentum` positive in Table 10.1 and adjust its `MCFR` sign and Example 10.2/prose accordingly; also align decimal formatting `.5` → `0.5`). Add a brief walkthrough directly below Table 10.2 explaining two or three rows explicitly (one trade that fixes both metrics, one trade that reduces/covers an existing position, and one conflicting row that explains `DO NOT TRADE`), and state the sign convention for stock-level `MCFR` (positive `MCFR` means buying increases factor risk).

---

### 3.2 · error · §10.1 Table 10.1 and column definitions - corrupted `$Vol` figures, missing units, inverted group labels, and undefined `MCFR` sign convention

**What I found.** Table 10.1 (`tab:riskdecomposition`) and its three explanatory bullets contain two corrupted volatility entries, an impossible group-name typo, a wrong cross-chapter reference, a mismatched `%Var` correlation explanation, and an undefined sign/unit shift for `MCFR` that trips the reader later in Example 10.3.

**Evidence.**
- In Table 10.1, `INDUSTRY` `$Vol` is printed as `392` instead of `3.92` (or `3.8`–`3.9` in `$M`, matching `7.4%` of $14.1^2 \approx 198.8$, whose square root is $\sqrt{14.7} \approx 3.84$). `Semi HW` `$Vol` is printed as `3.36` despite `$Exp = -33` and `%Var = 0.12%`; every other row implies roughly $1\%$ factor volatility (`329` → `3.25`, `154` → `1.54`, `131` → `1.31`), so `Semi HW` `$Vol` should be around `0.33`–`0.36`, not `3.36`. Column headers omit units (`$M` for `$Exp` and `$Vol`; `$K` per `$1M` for `MCFR`), and an empty third column separates `%Var` from `$Exp`.
- Under `%Var` ("The main groups are idio and total, and sum up to 100\%."): should be **idio and factor**, not "idio and total". In the same bullet ("as you may recall from Chapter 1"), variance additivity of independent returns is taught in **Chapter 3** (`§3.4.2`), not Chapter 1. Footnote 3 ("see the end of the chapter") points to the end of Chapter 10 for `% idio var`, whereas the discussion now sits in Section 9.6 (`sec:howmuchidio`) and Section 10.2.1 (`ssc:factorrisklimit`).
- Under `%Var` ("However, you may notice that the style factors sum to 7.3\%... The reason is that style and industry factors are slightly positively correlated."): in Table 10.1, `STYLE` (`7.6%`) + `INDUSTRY` (`7.4%`) *already* sum exactly to `FACTOR` (`15.0%`). The discrepancies are *within* groups: the ten individual style rows sum to `7.30%` vs. `7.6%` (`+0.30%` from within-style correlations), and the four individual industry rows sum to `7.70%` vs. `7.4%` (`-0.30%` from within-industry correlations). Explaining the `7.3%` vs. `7.6%` gap via style–industry correlation does not match the numbers in the table.
- Under `$Exposure and $Vol` ("via the relationship (factor risk) = (factor exposure) $\times$ (factor vol)"): omits absolute value around factor exposure (giving negative volatility for negative exposures like `-$320M` Momentum).
- Under `MCFR` ("Consider 12 Month Momentum. We want to reduce its exposure by \$10M... The answer is $5.76\times 10 =\$57.6\text{K}$"): the table entry is `-5.76`, yet the bullet silently drops the minus sign without ever stating what the sign of `MCFR` means (namely: the change in factor risk in `$K` from a `+$1M` increase in exposure, so reducing a negative exposure by moving from `-$320M` to `-$310M` is a `+$10M` change giving `-5.76 × (+10) = -$57.6K`). Without this rule, the reader stops cold in Example 10.3 (`§10.4.1`), where adding `+$8M` of Market Sensitivity (`MCFR = -2.20`) yields `-2.20 × 8 = -17.6K`. Finally, the chapter uses the single acronym `MCFR` for both factor-level sensitivity (Table 10.1) and stock-level sensitivity (Table 10.2; Appendix 14.1.1 defines only the stock-level version) without explicitly flagging the change in meaning.

**Proposed change.** Fix the `392` and `3.36` entries in Table 10.1, remove the blank column, and add units to headers. Correct "idio and total" → "idio and factor", "Chapter 1" → "Chapter 3", and footnote 3's pointer. Reconcile the `%Var` correlation explanation with the actual subtotals (`7.30%` vs. `7.6%` within styles; `7.70%` vs. `7.4%` within industries). Add absolute value to the `$Vol` formula, state the signed convention of factor-level `MCFR` cleanly using `-5.76` on the `-$320M` Momentum row, and explicitly note the step from factor-level `MCFR` (Table 10.1) to stock-level `MCFR` (Table 10.2).

---

### 3.3 · error · §10.1.1 - lower bound on factor risk contradicts the NP-hardness paragraph directly above it

**What I found.** The prose immediately above the qualitative optimization problem proves that imposing a *lower* bound on risk is NP-hard and concludes "Therefore, we cannot use this constraint" — and four lines later the displayed optimization prints `(factor risk is bounded below and/or above)`. The section also contains two terminology errors against earlier chapters and standard usage.

**Evidence.**
- In `§10.1.1` ("It seems natural to want a portfolio with a *minimum* total risk... Therefore, we cannot use this constraint."), the text rules out a lower bound on risk (and Appendix `§14.7`, `ssc:tacticaloptimization`, imposes only the convex upper bound $\bb\transpose\bOmega_\bff\bb \le \sigma_f^2$). Yet the qualitative display directly below reads `(factor risk is bounded below and/or above)`.
- In bullet 2 ("Long- and Medium-term Momentum exposures will grow"): Chapter 5 (`chapter_factoradvanced_wiley.tex`) defines *Medium-Term Momentum* (12-to-1 month) and *Short-Term Momentum*, whereas multi-year horizons are *Long-Term Reversal*, not Long-Term Momentum. Elsewhere in Chapter 10, the same factor is called `12 Mo Momentum` (Table 10.1), `long-term momentum` (`§10.2.1`), and `Medium-Term Momentum` (`§10.6`).
- In bullet 4 ("ESG (Environment, Governance and Sustainability) scores"): ESG stands for **Environmental, Social, and Governance**. Also, the prose says "These are the subject of Section 11.5" without noting that Section 11.5 is in the *next* chapter, and "We need to introduce custom factor loadings" sounds mandatory when custom-factor constraints are optional.

**Proposed change.** Change `(factor risk is bounded below and/or above)` to `(factor risk is bounded above)`. Align momentum naming with Chapter 5 (`Medium-Term Momentum`, noting when `12-Month Momentum` is the vendor label in Table 10.1). Fix the ESG expansion, clarify that custom-factor bounds are optional, and note "Section 11.5 in the next chapter".

---

### 3.4 · error · §10.2.1 and §10.7 - inverted floor statement ("hard to argue against a $p$ lower than 75%") and conflicting 75% vs. 70%/50% limits

**What I found.** The main recommendation sentence in `§10.2.1` says the exact opposite of what the author intends, and the Takeaway box gives two different floor numbers that never appear in the section.

**Evidence.**
- In `§10.2.1` ("Given all these considerations, what is the right $p$? If you are really targeting idio returns, and have access to a good risk model, it's hard to argue against a $p$ lower than 75\%..."): "hard to argue *against* a $p$ lower than 75%" means a low $p$ is easy to defend, contradicting the very next sentence ("Provided that you... are above 75\%") and Insight 10.1.
- In `§10.7` Takeaway 6(b) ("Don't go below 70\% idio var; and almost never below 50\%."): neither 70% nor 50% appears anywhere in `§10.2.1`, which sets the benchmark floor at 75%. (Meanwhile, Section 9.6's Table 9.2 starts at 70% and emphasizes choosing a sensible range rather than a rigid cutoff.)

**Proposed change.** Flip "hard to argue against" to "hard to argue for" (or "hard to defend a $p$ below 75\%"). Reconcile the floor/range consistently across Section 9.6, Section 10.2.1, and Takeaway 6(b).

---

### 3.5 · error · §10.2.2 - contradictory second formula for market GMV share, notation drift, and typos

**What I found.** Section 10.2.2 prints two stacked equations for the exact same quantity $GMV_m / GMV_{\text{total}}$; the first is correct and matches both numerical examples and Appendix 14.3.1, while the second is mathematically wrong (Sharpe ratio inverted and denominator missing). The surrounding lines also drift across four notations for portfolio Sharpe and include two misleading wording errors.

**Evidence.**
- In `§10.2.2` ("The optimal percentage GMV allocated to the market is"), two `align*` blocks appear back-to-back:
  1. $\dfrac{GMV_m}{GMV_{\text{total}}} = \dfrac{1}{1 + \frac{\sigma_m \times \text{SR}_{\text{port}}}{\sigma_{\text{port}} \times \text{SR}_m}}$ — with $\sigma_{\text{port}}=3\%$, $\sigma_m=15\%$, $\text{SR}_m=0.5$, $\text{SR}_{\text{port}}=1.5$, this gives $1/(1+15)=6.25\%$; with $\sigma_{\text{port}}=0.6\%$, $\text{SR}_{\text{port}}=2$, it gives $1/(1+100)=1.0\%$. Both match the text and Appendix `§14.3.1`.
  2. $\dfrac{GMV_m}{GMV_{\text{total}}} = \dfrac{\sigma_{\text{port}}}{\sigma_m}\times\dfrac{\text{SR}_{\text{port}}}{\text{SR}_m}$ — gives $60\%$ and $16\%$ on those same two examples, and moves in the *wrong direction* (claiming a higher portfolio Sharpe calls for *more* market exposure!).
- Notation changes four times within twenty lines: $\text{Sharpe}_{\textit{port}}$ → $\text{SR}_{\textit{port}}$ → $\text{SR}_w$ → $\text{Sharpe}_w$ (with `w` never defined in the main text).
- Item 2 ("we are being paid a healthy slope for returns that an investor could buy elsewhere") has a typo (`slope` instead of `fee` or `cut`).
- The large-portfolio example ("assuming percentage idio of a stock 20\%") reads as "% idio variance" (the concept just defined in `§10.2.1`) rather than "annualized idiosyncratic volatility of 20\% per stock".
- The setup ("The total variance is equal to the sum of the portfolio variance and of the market variance") does not spell out that $GMV_{\text{total}} = GMV_{\text{port}} + GMV_m$ treats the book as a market-neutral sleeve plus a separate market sleeve, nor does it link the Sharpe-maximization framing early to Chapter 3's three investor-mandate reasons (`§3.6`), which currently appear only as a two-sentence afterthought at the end.

**Proposed change.** Delete the erroneous second `align*` equation. Standardize on one notation throughout `§10.2.2` (e.g., $\text{Sharpe}_{\text{port}}$ and $\text{Sharpe}_m$, or $\text{SR}_{\text{port}}$ and $\text{SR}_m$, matching Chapter 3 and spelling symbols in words where appropriate). Fix "healthy slope" and "percentage idio of a stock 20\%", explicitly define $GMV_{\text{total}} = GMV_{\text{port}} + GMV_m$, and flag mandate constraints (`§3.6`) before optimizing Sharpe so the reader knows the regime in which the formula applies.

---

### 3.6 · error · §10.2.4 - inverted "lenient worst-case", missing absolute value on negative factor return, and no worked example

**What I found.** When explaining how structural shifts make history too benign, the text calls for a *"slightly lenient"* worst-case (the opposite of what is meant). The exposure-limit formula then plugs a negative worst-case factor return ($r_{\text{factworst}} = -5\%$) into an unsigned ratio without absolute value, and stops without a single worked numerical calculation.

**Evidence.**
- In `§10.2.4` ("Assume, for example, that a partial ban on shorts becomes permanent in certain countries; or that margin requirements become stricter. In this case, history becomes less relevant, and we may want to consider a slightly lenient worst-case."): stricter margins and short bans increase squeeze/tail risk, requiring a *stricter* (more severe) worst-case, not a more lenient one.
- Directly below ("say, $r_{\text{factworst}} = -5\%$ over a month... $b_{\max}/GMV = r_{\text{portloss}} / r_{\text{factworst}}$"): with $r_{\text{portloss}} > 0$ (stated as a "maximum percent loss") and $r_{\text{factworst}} = -5\%$, the ratio yields a *negative* upper bound on exposure.
- Teaching craft: this is a general formula with no worked special case, even though $r_{\text{factworst}} = -5\%$ is already sitting in the paragraph.
- Minor consistency: the closing paragraph refers to `Hedge Fund Ownership`, whereas Table 10.1 uses `HF Ownership` and Chapter 5 (`§5.2.8`) calls the factor `Active Manager Holdings (AMH)` (and `Liquidity` is mentioned here without appearing in Table 10.1).

**Proposed change.** Change "slightly lenient" to "stricter" or "more severe". Take absolute values in the formula ($|b_{\max}|/\text{GMV} = r_{\text{portloss}} / |r_{\text{factworst}}|$) and follow immediately with a two-sentence worked example (e.g., $r_{\text{portloss}} = 1\%$ and $|r_{\text{factworst}}| = 5\%$ gives a limit of $20\%$ of GMV, showing how it would compare against the `-$320M` Momentum or `$85M` HF Ownership rows of Table 10.1). Harmonize the `HF Ownership` / `Active Manager Holdings` label with Chapter 5.

---

### 3.7 · error · §10.3.4 and Procedure 10.2 - "t-statistic below one" fails for negative exposures, including Example 10.2

**What I found.** Insight 10.3 defines the $t$-statistic as signed ($t = \hat b / s$), while both the main text and Procedure 10.2 state that you do not hedge when $t$ is "below one" — omitting absolute value. Applied literally, that rule would prohibit hedging *any* negative theme exposure, including Example 10.2's own $-\$42.18$M short exposure ($t = -1.73$).

**Evidence.**
- In `§10.3.4` ("and zero when the t-statistic is below one") and Procedure 10.2 Step 5 ("nothing if $t$ is below one"): Insight 10.3 defines $t = \hat b / s$ with $\hat b$ carrying the sign of the exposure. In Example 10.2 (`§10.3.2`–`§10.3.4`), $\hat b = -\$42.18$M and $s = \$24.4$M, so $t = -1.73 < 1$. The worked paragraph ("The t-statistic is $42.18/24.4=1.73$") silently switches to $|\hat b|/s$ without warning the reader.
- In addition, Insight 10.3 ("Put $\hat b^2 - s^2$ in place of $b^2$...") does not explain in one sentence *why* the rule clamps $1 - 1/t^2$ at zero when $|t| \le 1$ (since $b^2$ cannot be negative, $\hat b^2 \le s^2$ means estimation noise dominates the signal and reversing the hedge would add variance).

**Proposed change.** State explicitly in Equation `eq:hedgefraction`, the following sentence, Insight 10.3, and Procedure 10.2 Step 5 that the threshold uses the *absolute value* of the $t$-statistic ($|t| \le 1$, or define $t = |\hat b|/s$ consistently), and add one sentence in Insight 10.3 explaining the zero floor.

---

### 3.8 · error · §10.4.2 and Procedure 10.3 - hedging factor exposures before selling the peer basket double-hedges the IPO

**What I found.** Procedure 10.3 Step 4 tells the reader to hedge the IPO's factor exposures via Box 10.1 *first*, and then sell the peer basket. Doing both in that order double-hedges Country, Software, Market Sensitivity, and Volatility, directly contradicting the ordering principle taught one section earlier in `§10.3.3`.

**Evidence.**
- In `§10.3.3` ("Hedge in order, from the instrument that brings the most exposures along to the one that brings the fewest, and recompute the exposures of the book after each step"): the text establishes the right rule.
- Yet Procedure 10.3 Step 4 (`proc:iporisk`) reads: "4. Hedge the factor exposures with the trades of Box 10.1. For a large position, sell the peer basket: NMV times beta, starting from a beta of one."
- In Example 10.3 (`§10.4.1`), the `$10M` IPO adds `+$10M` Country, `+$10M` Software, `+$8M` Market Sensitivity, and `+$10M` Volatility. A `$10M` short peer basket of software companies already removes roughly those same four exposures (by construction, since the IPO's loadings came from those peers!). If the reader already traded Box 10.1 to offset them and *then* sells `$10M` of the peer basket, the book ends up short those factor exposures by `~$10M`.

**Proposed change.** Reverse the order in Procedure 10.3 Step 4 (and state the relationship clearly in `§10.4.2`): for a large position, sell the peer basket *first* (which already offsets most of the IPO's country, industry, and style exposures), recompute the book's factor exposures with the IPO and peer basket together, and only then clean up any remaining unwanted factor exposures with Box 10.1.

---

### 3.9 · error · §10.6 opening - false contrast claims earlier tools all use the risk model and scenarios take none of its inputs

**What I found.** The opening two sentences of `§10.6` (`Scenario-Based Risk Management`) misstate both the preceding sections and the rest of `§10.6` itself.

**Evidence.**
- In `§10.6` ("Every tool in this chapter so far takes its inputs from the risk model: its factors, its volatilities, its correlations. A *scenario* takes none of them."):
  1. Sections 10.3 (non-factor themes) and 10.4 (IPO peer loadings and earnings/lock-up event scenarios) immediately precede `§10.6`, and neither takes its inputs from the risk model. (Even `§10.2.4`'s static single-factor exposure limit explicitly drops the model's volatilities.)
  2. Sections 10.6.2 and 10.6.3 (`Tables 10.5–10.7`) *do* take the risk model's factor definitions, portfolio factor exposures, and historical factor returns as their inputs.
- What a scenario actually drops is the risk model's **covariance forecast** (its predicted volatilities and calm-market average correlations), replacing it with an explicit vector of returns that can include both model factors and unmodeled lines.

**Proposed change.** Rewrite the opening contrast so it accurately states what changes here: volatility-based tools rely on the risk model's forecast of volatilities and average correlations (which can break in stress and omit unmodeled risks), whereas a scenario replaces that covariance forecast with an explicit list of returns — using the risk model's exposures where they exist and adding non-factor or single-stock lines where the model is blind.

---

### 3.10 · error · §10.7 - "perfect hedges" claim is false, Takeaway #2 slips into Chapter 7 sizing with a typo, and new sections are compressed into one line

**What I found.** The closing `takeawayenv` box has one outright false claim, one typo repeating Chapter 7 ("Must not cover" in `brief.md`), the floor inconsistency flagged in 3.4, and barely acknowledges the three substantial new sections (non-factor risk, IPOs, scenarios) that make up more than half the chapter.

**Evidence.**
- Takeaway #7 ("consider implementing an automated hedging program. This will generate perfect hedges that you can choose to include in your portfolio."): false. Section 9.5, Section 10.3.3, and Appendix 14.8 all show that hedges carry basis/idiosyncratic noise, transaction and financing costs, and cannot touch unmodeled themes.
- Takeaway #2 ("Turn them into positions using a proportional of vol scaling rule."): typo (`of` for `or`), repeats Chapter 7 alpha sizing (explicitly listed under `brief.md`'s "Must not cover"), and blurs Chapter 7's actual conclusion favoring proportional sizing over naive volatility scaling.
- Takeaway #8 ("A risk model sees only the risks on its list. Hedge the themes that it misses, model an IPO on its peers, and pair volatility with scenarios."): reduces 250+ lines covering non-factor hedging (`1 - 1/t^2`, $\rho^2$), IPO peer-proxy/shrinkage/vol-scaled limits, and multi-factor historical replays and custom scenarios to a single 23-word sentence.

**Proposed change.** Remove "perfect hedges" from Takeaway #7 (replace with accurate benefits: lower transaction costs and broader stock universe at higher infrastructure/capital cost). Drop or fold Takeaways #1–#2 so the box starts with Chapter 10's own material rather than Chapter 7's. Give non-factor hedging, IPO modeling/hedging, and scenario replays/formulation distinct, actionable takeaways so the closing box reflects the whole chapter.

---

### 3.11 · clarity · §10.5 - move Systematic Hedging directly after §10.2, link Section 9.5, and add a five-level comparison table

**What I found.** Section 10.5 (`Systematic Hedging and Portfolio Management`) is stranded between `§10.4` (IPOs) and `§10.6` (Scenarios), breaking the chapter's natural arc and severing an explicit hand-off from `§10.4.3` straight into scenarios. Inside `§10.5`, the discussion of Factor-Mimicking Portfolios omits the required reference to Section 9.5 (`brief.md`) and omits a side-by-side comparison of the five management levels.

**Evidence.**
- Order: `§10.1` (tactical factor trades), `§10.1.1` (tactical optimization), `§10.2` (strategic factor limits), and `§10.5` (systematic factor hedging, FMPs, automated portfolio construction) are all **inside the factor model**. Meanwhile `§10.3` (non-factor themes), `§10.4` (IPOs), and `§10.6` (scenarios) are all **beyond the factor model**. Right now, `§10.4.3` ends with "For dates like these the right tool is a scenario (Section 10.6), not a volatility", and then the reader is detoured into organizational scaling and multi-PM platforms (`§10.5`) before finally reaching scenarios.
- Brief & teaching craft: `brief.md` instructs "Refer to Sections 9.5, 9.6, 14.5, 14.7 and 14.8; do not repeat them." Yet `§10.5` describes FMPs ("Reducing factor risk is as simple as trading a well-crafted factor ETF") without referring to Section 9.5 (`sec:factorbasketdecision`, *When Should You Use a Factor Basket?*) for life-cycle costs, or noting FMP idiosyncratic noise (discussed in `§10.3.3` and Appendix 14.8). Also, the five management levels are listed only as bare titles followed by four general bullets rather than compared side by side.

**Proposed change.** Relocate `§10.5` directly after `§10.2` so the chapter divides cleanly into two halves: *Managing Risk Inside the Factor Model* (§10.1 Tactical → §10.2 Limits → §10.3 Systematic Management) and *Managing What the Factor Model Misses* (§10.4 Non-Factor Risk → §10.5 IPOs → §10.6 Scenarios). Add an explicit pointer to Section 9.5 in the FMP paragraph, and add a compact comparison table of the five management levels (impact on core positions, capital/GMV use, required tooling/quants, and typical book size/complexity).

---

### 3.12 · clarity · §10.2.1 - repeats Section 9.6 wholesale instead of referring to it, with leftover first-edition pointers

**What I found.** Section 10.2.1 (`Setting an Upper Limit on Factor Risk`) repeats almost all of Chapter 9's Section 9.6 (`How Much Idiosyncratic Risk Is Enough?`) from scratch without once citing it, violating `brief.md`'s explicit instruction ("Refer to Sections 9.5, 9.6, 14.5, 14.7 and 14.8; do not repeat them"). It also retains stale first-edition cross-references.

**Evidence.**
- In `chapter_managingportfolio.tex` (`§9.6`, `sec:howmuchidio`), the reader *already* learned the definition $p = \sigma_{\text{idio}}^2 / \sigma_{\text{total}}^2$, the formula $\text{SR} = \text{IR}\sqrt{p}$, the retention table (`Table 9.2`, `tab:idiofrontier`), the ~2.5%-per-5-points rule of thumb, and the practical costs of pushing $p \to 100\%$ (turnover, alpha distortion, attention/cognitive cost, model error).
- One chapter later, `§10.2.1` ("We introduce a few definitions: The *% idio variance* (which we also denote $p$)...") introduces $p$ as new, prints a second degradation table (`Table 10.3`, `tab:sharpedecay`) plus `Figure 10.1` (`fig:sharpedecay`), repeats the 2.5%-per-5-points rule of thumb, and repeats the exact same three objections — never mentioning Section 9.6 (even though the newer `§10.3.4` *does* cite `Section \ref{sec:howmuchidio}`!).
- Leftover first-edition pointers in `§10.2.1`: "as we saw in the previous chapter" (now Chapter 9, not Chapter 3/4 where variance additivity was introduced) and "(I will go over this in detail in a later question)" (leftover from an old FAQ format; the leverage link is now Chapter 13, `ch:leverage`).
- Note for the author's Turn 4 decision: `brief.md` has a minor internal tension between line 34 ("Refer to Sections 9.5, 9.6...; do not repeat them") and line 52 ("Do not remove material. Keep the jokes.").

**Proposed change.** Condense the repeated derivation and three-objection list in `§10.2.1` into a brief recap pointing explicitly to Section 9.6 (`sec:howmuchidio`), while **preserving** the material unique to `§10.2.1`: Example 10.1 (converting a 20% variance limit into a `$4.5M` dollar volatility limit), the explicit link to fund leverage (pointing to Chapter 13 instead of "a later question"), Insight 10.1, and the closing six-question checklist (including the "best friend forever" joke). Fix "in the previous chapter" to point to Chapter 3/4, and decide in Turn 4 whether to keep or retire the duplicate `Table 10.3` / `Figure 10.1` in favor of `Table 9.2`.

---

### 3.13 · clarity · §10.1 Box 10.1 and §10.1.1 - duplicate Steps 6–7, repeated Chapter 7 steps, and unglossed optimization objectives

**What I found.** Box 10.1 (`proc:test`, *Tactical portfolio construction*) opens by restating Chapter 7 rather than starting from an existing portfolio, and ends with two nearly identical final steps. In `§10.1.1`, the closing paragraph introduces two alternative optimization objectives without intuitive glosses or guidance on when to pick each.

**Evidence.**
- In Box 10.1 (`chapter_hedging_wiley.tex`): Steps 1–2 ("1. Start with a set of fundamental theses (Section 7.1). 2. Convert these theses into a dollar position using Procedure 7.1.") repeat Chapter 7 ("Must not cover" in `brief.md`), whereas the chapter is about managing an existing portfolio (or a proposed trade batch). Step 6 starts with `"Finally, identify the trades by asset that both reduce overall factor risk and the specific factor exposure..."`, and Step 7 immediately repeats the same instruction (`"Change the positions in a direction that is a) compatible with your convictions; b) reducing factor risk...; c) reducing exposures..."`).
- In `§10.1.1` (final paragraph): defines idiosyncratic tracking error as `"the idiosyncratic variance of the trade vector"` without explaining in plain words what that measures (how much idiosyncratic risk the adjustment trades themselves inject — i.e., penalizing trades in high-idio-vol names more heavily than trades in low-idio-vol names), and never compares when a PM should minimize transaction cost vs. squared NMV distance vs. idiosyncratic tracking error. Similarly, footnote 7 drops `"NP-hard"` without a brief plain-English gloss (e.g., no known algorithm is guaranteed to solve it quickly as the number of stocks grows).

**Proposed change.** Trim Box 10.1 so Step 1 starts from the current (or pro-forma) portfolio from Chapter 7 and Steps 6–7 are merged into one clean final step. In `§10.1.1`, add a plain-English gloss of "NP-hard" and "idiosyncratic variance of the trade vector", and briefly contrast the three objectives (minimizing trading dollars vs. preserving raw NMV sizes vs. preserving idiosyncratic risk weights) so the reader knows which to pick.

---

### 3.14 · clarity · §10.6.2 and §10.6.3 - unframed Chapter 5 attribution seam, abrupt book-switching, and mixed-portfolio shock lines

**What I found.** Because `§10.6.2` (`Replaying History`) moved over from Chapter 5, it still reads like an attribution tutorial tacked onto the front of scenario analysis, switches portfolios without warning, and in `§10.6.3` mixes dollar losses from the technology portfolio into a paragraph analyzing the `$100M/$100M` book. Two smaller steps in `§10.6.3` also need a one-line explanation.

**Evidence.**
- Unframed attribution seam (`§10.6.2`, "In Chapter 5 we examined factors one by one... *Reading an attribution.*"): under a subsection titled *Replaying History*, the reader first encounters a full ex-post attribution (`Table 10.5`, Feb–Mar 2016) with no upfront sentence explaining why an attribution sits inside Scenario-Based Risk Management (namely: it demonstrates how correlated factors move as a single bet — Insight 10.4 — which motivates multi-factor replays rather than single-factor shocks). Also note the subsection header inside `§10.6.2` is italicized `*Formulating a scenario.*` even though `§10.6.3` is literally titled *Formulating a Scenario of Your Own*.
- Abrupt book switch and mixed books: `§10.1`, `§10.3`, and `§10.4` use the technology portfolio (`Table 10.1`, `$14.1M` vol, `12 Mo Momentum = -$320M`). Then `§10.6.2` switches to a generic `$100M/$100M` book (`Medium-Term Momentum = +$40M`) with no signpost explaining why we switched (so we can pair it with Chapter 5's 1998–2020 daily factor return dataset). Worse, in `§10.6.3` ("*Add the lines that the model does not have.*"), right after deriving `-$5.5M` for the `$100M/$100M` book, the next sentence writes: "In the technology portfolio, a rally of 15\% in the theme costs \$6.3M, and a fall of 30\% in the newly listed stock costs \$3M." A reader scanning the flow can easily add `-$6.3M` and `-$3M` onto the `-$5.5M` book.
- Two minor stops in `§10.6.2`–`§10.6.3`:
  1. Tables 10.5–10.7 add daily factor returns rather than compounding them (unlike Chapter 3's buy-and-hold replay). Adding one clause — that summing daily returns is exact when dollar exposures are held fixed day by day — removes a subtle stop.
  2. In `§10.6.3` ("You can also let the risk model fill in the blanks with its correlations"): never says *how* a correlation fills in the blank (multiply the shocked factor's return by each other factor's regression beta to it: correlation times the ratio of their volatilities).
  3. Procedure 10.5 Step 3 (`proc:formulatescenario`) lists only historical windows and scaled episodes, omitting pure judgment / forward-looking shocks (such as the 15% theme rally, 30% IPO drop, or a tariff shock with no close precedent).
- Outside this unit's writable files (for author awareness): `chapter_factoradvanced_wiley.tex` (Chapter 5, line 13) still says `"Section \ref{sec:factorsynthesis} works through an example of both"` without adding "in Chapter 10" now that the section moved.

**Proposed change.** Add a two-sentence bridge at the start of `§10.6.2` explaining why we switch to the `$100M/$100M` book with Chapter 5's 1998–2020 factor returns and why starting from an ex-post attribution motivates multi-factor replays; rename the inline lead-in `*Formulating a scenario.*` to `*Replaying historical regimes.*`. In `§10.6.3` ("*Add the lines that the model does not have.*"), separate the technology-portfolio numbers clearly from the `$100M/$100M` book (e.g., explicitly say "Returning to the technology portfolio of Sections 10.1–10.4...") so the two books cannot be added together. Add one-clause explanations for fixed-exposure daily return sums and correlation-based fill-in (correlation times volatility ratio), and include forward-looking judgment shocks in Procedure 10.5 Step 3.

---

### 3.15 · gap · Chapter opening - `introboxenv` lacks a unified thesis, `\chaptermark` is stale, and `\chapternotice` is missing

**What I found.** The chapter opening still reads like a first-edition chapter on factor risk with the three new topics tacked onto the end of each bullet, missing the brief's single unifying thesis and two standard chapter-layout elements from `AGENTS.md`.

**Evidence.**
- In `chapter_hedging_wiley.tex` `introboxenv`: `"Three things. First, ... Second, ... Lastly, ... And three more: non-factor risks, IPOs, scenarios."` The second bullet ends abruptly with `"And no risk model sees every risk."` and the third with `"You will run scenarios regularly."`
- `\chaptermark{Factor Risk}` is stale for a chapter now titled `Manage Portfolio Risk`.
- `\chapternotice` is omitted (whereas `AGENTS.md` and neighboring chapters such as Chapters 3 and 5 include it directly after `\chaptermark`).
- Immediately after `introboxenv`, `§10.1` opens ("If you are a fundamental investor, factor returns are the cross-currents that can wreak your portfolio." — note typo `wreak` for `wreck`) without any chapter roadmap telling the reader how the two halves (inside vs. outside the factor model) fit together.

**Proposed change.** Rewrite `introboxenv` around the brief's unified thesis (keep factor risk low, know which trades and limits control it, and hedge or stress-test what the risk model does not see: themes, IPOs, and scenarios) without tacked-on clauses. Update `\chaptermark{Manage Portfolio Risk}` (or `Portfolio Risk`), add `\chapternotice`, fix `wreak` → `wreck`, and add a short roadmap paragraph before `§10.1` announcing the two halves of the chapter.

---

### 3.16 · gap · §10.2.3 - CPR derivation conflates universe size with portfolio size, skips a volatility step, and contains typos

**What I found.** The Conviction Profitability Ratio (CPR) derivation in `§10.2.3` silently swaps "stocks in the universe" for "stocks in the portfolio", skips the one-line step behind the 5-stock portfolio volatility, uses *realized* rather than *expected* return inside a Sharpe ratio, and finishes with an example that contradicts the section's own empirical bound.

**Evidence.**
- In `§10.2.3` ("If the portfolio manager has an investment universe of 100 stocks, and a maximum single-stock limit of 20\% of GMV, then the smallest number of stocks in the portfolio is 5... Then the volatility of the portfolio is $(GMV/5)\times\sqrt{5}\sigma$."):
  1. For a reader with one introductory statistics course, jumping straight to $(GMV/5)\times\sqrt{5}\sigma$ skips the one-line bridge: five equal uncorrelated positions each have volatility $(GMV/5)\sigma$, so variances add to $5(GMV/5)^2\sigma^2$, whose square root is $(GMV/5)\sqrt{5}\sigma$.
  2. The derivation labels $\alpha_h$ and $\alpha_\ell$ as "realized average return" rather than *expected* idiosyncratic return when computing Sharpe Ratios.
  3. The generalized inequality reads $\alpha_h > \alpha_\ell\sqrt{\text{(\# stocks in the universe)}/(1/\text{(max percentage)}}$ (missing a closing `)`), and the very next line switches the denominator to `# stocks in the portfolio`. Then the commentary says `"you can put 50\% of your capital in a 20-stock portfolio; in a 200-stock portfolio, maybe not."` A 50% single-stock cap leaves room for as few as 2 positions (not a "20-stock portfolio"), and under the CPR formula with $N=20$, a 50% cap requires $\alpha_h/\alpha_\ell = \sqrt{20\times 0.5} = 3.16$ — exceeding the `"even the best PMs don't exceed 2"` ceiling stated two paragraphs later!
- Typos in `§10.2.3`: `"What should a fundamental investor be any different?"` → `"Why should..."`; `"its ADTC is \$10M/day"` → `"ADTV"`.
- Cross-reference precision: `"We devote Section 11.4 to the measure of this important dimension of performance"` — `Section \ref{sec:selectionsizingtiming}` (in Chapter 11) decomposes sizing PnL via XSE rather than estimating CPR directly; worth noting "in the next chapter" and phrasing accurately ("measures sizing skill").

**Proposed change.** Keep the denominator consistently defined as **coverage breadth / number of covered stocks $N$** throughout both equations, Table 10.4, and the prose (replace the 50%-in-20-stocks sentence with a realistic example that obeys $\text{CPR} \le 2$, such as 16%–20% in a 20-name coverage vs. 2% in a 200-name coverage). Add the missing closing parenthesis, insert one sentence bridging $(GMV/5)\sqrt{5}\sigma$ from sum of variances, change "realized" to "expected" in the Sharpe derivation, fix `What should` → `Why should` and `ADTC` → `ADTV`, and clarify the Chapter 11 cross-reference.

---

### 3.17 · gap · §10.3.1–§10.3.4 - missing intuitive bridges for stock-by-stock theme subtraction, FMP noise, SE formula, and imperfect-instrument hedging

**What I found.** Section 10.3 is well structured and concrete, but an unstarred reader with one introductory statistics course hits four compact leaps where a single intuitive sentence (or two-line worked continuation) would make the argument completely transparent.

**Evidence.**
- **`§10.3.1` (rates as a theme):** The intro mentions `"the yield of the ten-year Treasury"` and `§10.3.1` wisely specifies `"the return of... a Treasury future"`. Adding one clause warning against regressing stock percentage returns on raw yield changes (basis points) instead of a tradable return series prevents a common practitioner mistake.
- **`§10.3.2` (`13.0^2 - 18.0 = 151.00`):** In `"and what is truly stock-specific, with $13.0^2 - 18.0 = 151.00$"`, the reader may pause on *why* we subtract `18.0` rather than adding `25.60` on top of `169.0`. One sentence makes it click: each stock's historical idiosyncratic variance in the risk model already embedded its standalone share of the omitted theme, so moving the theme out subtracts those six standalone variances (`18.0`) and puts back the correlated total (`25.60`). Also, footnote 16 (`"With $n$ positions of equal theme exposure, the count stock by stock gives $1/n$ of the true theme variance"`) is too important to hide in a footnote — it explains *why* a broad book gets blindsided far more severely than a concentrated one.
- **`§10.3.3` (FMP noise and exact cancellation):** Two stops in `"The same rule answers a question left open in Chapter 4..."`:
  1. The expression $0.4^2/(0.4^2+0.57^2)=0.33$ jumps straight to the answer without the one-line connection to Insight 10.2: when the FMP return equals factor plus independent noise, $\text{var}(\text{FMP}) = 0.4^2 + 0.57^2$, so $\rho^2$ (and the regression beta of factor on FMP) is simply the signal's share of the FMP's variance.
  2. `"If the portfolio comes from your own risk model and its universe includes your stocks, selling it partly unwinds your own positions, and the exact hedge is still the best one (Section 14.8)"`: an unstarred reader immediately asks why the noise from the other 2,900 stocks in the FMP doesn't still drag down $\rho^2$. Adding one clause explaining the scope (this holds for the unrestricted minimum-variance FMP weighted inversely by stock idiosyncratic variance, whose noise cancels against your holdings' risk in expectation, whereas any constrained or external basket follows the $\rho^2$ shrinkage rule) keeps the reader from tripping and accurately states the regime in which the result holds.
- **`§10.3.4` (SE formula & imperfect instrument):**
  1. `"approximately, the idiosyncratic volatility of the stock, divided by the volatility of the theme and by the square root of the number of days (Section 3.8.1)"`: Section 3.8.1 (`sec:tourappendix`) is a **double-starred appendix**, outside the unstarred reader's path (`AGENTS.md`). Give a one-sentence intuition right here (noisier stock returns make the slope harder to pin down; bigger theme swings give more leverage to measure it; more days average out noise by $\sqrt{n}$) and note that annualized volatilities work because $\sqrt{252}$ cancels in the ratio.
  2. Example 10.2 only works the $\beta = 1$ case (`"In the example it is one"`), so the reader never sees Insight 10.2 (imperfect instrument) and Insight 10.3 (estimation shrinkage) applied together. Also, footnote 17 (`"The two corrections multiply..."`) loosely calls the beta of the theme to the instrument a "correction", even though $\beta = \rho\,\sigma_{\text{theme}}/\sigma_{\text{inst}}$ combines volatility scaling with correlation shrinkage (so a lower-volatility instrument can have $\beta > 1$).

**Proposed change.** Add the brief bridges above in `§10.3.1`–`§10.3.4`, promote footnote 16's $1/n$ point into the main text, clarify footnote 17's wording, and add a two-sentence follow-up at the end of Example 10.2 showing how the `$28M` trade changes if the only available instrument is an imperfect ETF/basket (e.g., $\rho = 0.8$ and $\sigma_{\text{inst}} = 15\%$, giving $\beta = 0.8 \times 12/15 = 0.64$ and a trade of `0.665 × 42.18 × 0.64 ≈ $18M`).

---

### 3.18 · gap · §10.4.1 and §10.4.2 - day-1 Short Interest and HF Ownership left unaddressed, unbridged precision-weight ratio, and missing early-trading caveats

**What I found.** Section 10.4 (`Modeling and Hedging the Risk of an IPO`) is crisp and practical, with three specific gaps where a reader applying it on a real listing will stop or make a mistake.

**Evidence.**
- **`§10.4.1` (Short Interest and HF Ownership on day 1):** The opening paragraph lists `"Short Interest and HF Ownership from the positions that other investors report"` as missing on day 1. The next paragraph says `"For each missing loading, use the average of the peers... Two inputs need care. For Momentum, use zero... For the idiosyncratic volatility, use the high end..."` By omission, that assigns established peers' Short Interest and HF Ownership to a brand-new IPO — which makes no sense on day 1 (there are no 13F filings yet, and IPO shares typically have negligible initial short interest or hard-to-borrow mechanics).
- **`§10.4.2` (precision-weight ratio $w$):** The text jumps straight to $w = \text{disp}^2 / (\text{disp}^2 + \text{se}^2)$ citing `Section \ref{sec:variant}` (`§6.2`). Checking `§6.2`, it states precision-weighting (`1/variance`) only in words, not the variance-ratio algebra. Without one line showing why *peer dispersion* sits in the numerator (`(1/se^2) / (1/disp^2 + 1/se^2) = disp^2 / (disp^2 + se^2)` — wider dispersion means a less informative peer guess, so the regression estimate gets more weight), a reader with one statistics course will pause and think the numerator is upside down.
- **`§10.4.2` (regime where early regression breaks down):** `"Every day of trading then gives you one more return, and after a few weeks you can estimate the beta by regression."` Teaching craft requires saying where a tool stops holding: early IPO returns include the offer-to-open pop (which should be excluded) and the initial underwriter stabilization / greenshoe window (typically the first few weeks), which artificially dampens downside beta relative to peers.

**Proposed change.** Explicitly tell the reader what to do with `Short Interest` and `HF Ownership` on day 1 (e.g., set to zero/neutral initially and watch borrow availability separately until filings and short-interest reports arrive). Add a one-sentence intuitive bridge for why $\text{disp}^2$ sits in the numerator of $w$. Add two sentences warning to exclude the offer-to-open IPO return and treat the first few weeks of regression betas cautiously during underwriter stabilization.

---

### 3.19 · idea · §10.3.3 - add a compact comparison table of the four non-factor hedging instruments

**What I found.** Section 10.3.3 introduces four hedging instruments (your own stocks, a future or ETF, a bank thematic basket, and a custom FMP) in one dense paragraph. Adding a compact four-row comparison table would make the trade-offs scannable at a glance and directly reinforce the teaching principle of comparing available methods by what each lets the reader do.

**Evidence.** In `§10.3.3` ("You can trade four things against a theme..."), the four choices differ along four clear dimensions that the prose scatters across two paragraphs: basis risk ($\rho^2$), unintended factor exposures introduced, capital/GMV footprint, and trading/borrow/implementation cost.

**Proposed change.** Add a compact 4-row table directly below the opening paragraph of `§10.3.3` summarizing the four instruments across those four dimensions. (Editorial housekeeping note unrelated to content: the three footnotes reading `"Reference added by Claude on December 30, 2026."` in `§10.3.3` and `§10.4` properly satisfy `brief.md` for editorial review and should be flagged for removal before final publication.)

---

VERDICT: fix-first

The three new/relocated sections (`§10.3`, `§10.4`, `§10.6`) are clear, concrete, and close to the book's voice, but the chapter currently has ten outright errors that would actively mislead a fundamental PM — most urgently the inverted trade signs in Table 10.2, corrupted `$Vol` values in Table 10.1, a contradictory second formula in `§10.2.2`, an inverted 75% floor sentence in `§10.2.1`, a signed `$t < 1$` rule that breaks Example 10.2, and a backward hedge order in Procedure 10.3 that double-hedges an IPO. In addition, `§10.2.1` repeats `§9.6` against the brief, `§10.5` sits in the wrong place between IPOs and Scenarios, and the opening/takeaways still read as a first-edition factor-risk chapter with new sections grafted on.
