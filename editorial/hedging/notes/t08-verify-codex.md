# Chapter 10 verification · hedging-v1 to hedging-v2

H and L are LF line numbers in `chapter_hedging_wiley.tex` and `chapter_limits_wiley.tex` at `hedging-v2`, unless marked v1. Pages refer to the 10pt PDF with the deputy notes visible. The [read-only checks](t08-verify-codex-check.py) use the tagged sources and the 23 annual files in `../../factordata/`. The `--pdf` option checks the printed rulings.

### 8.1 · gap · Table 10.1, pp. 219–221, H39–83 (2.2–2.4, 4.1) — industry volatility and the missing rows

The note after the Momentum example derives the industry's standalone volatility from its 7.7% contribution to total variance. H80 allocates half of the cross term to each group. For industry PnL $I$ and style PnL $S$, the industry contribution is $\operatorname{Var}(I)+\operatorname{Cov}(I,S)$. Taking its square root assumes away the covariance.

Keep the reported $3.9$ million. Subtracting the **two** contributions cancels the covariance, so the printed figures give $\sqrt{3.8^2+(0.077-0.073)\,14.1^2}\simeq3.903$ million, to the accuracy of the inputs. The four visible industries already contribute all 7.70 points and sum to $+581$ million. The omitted industries must total $-580$ million in exposure and contribute approximately zero **in aggregate** at the displayed precision. State the second assumption with the first. Move the 2.3/4.1 note to the sentence introducing the table at H71, correct its rationale and the matching calculation in the changelog (450–451, 513), and keep the separate Semi HW query.

### 8.2 · clarity · §10.1.1, p. 225, H149 (2.10, 3.13) — risk of the trades

“The stock-specific risk that the trades themselves add” reads as the increase in the book's risk. Closing your only position makes its entire specific variance disappear, yet the squared tracking error is positive. With specific covariance $\Omega_\epsilon$, trade $d$ has variance $d^\top\Omega_\epsilon d$ from stock-specific returns. The change from holdings $w$ is $2w^\top\Omega_\epsilon d+d^\top\Omega_\epsilon d$. Call the objective “the variance of the difference between your new and old stock-specific PnL.” The comparison of a volatile and a quiet stock can stay.

### 8.3 · error · §10.2.3, pp. 231–232, L79 (2.16) — fixed capital and average volume

“For the same capital” still leaves “lower than the risk of any one bet” false. Put half in each of two independent stocks with 10% and 40% volatility. The portfolio has $\sqrt{10^2+40^2}/2\simeq20.62\%$ volatility, more than investing it all in the first stock. Use the assumption made just below. “Split the same capital equally among independent bets of equal volatility and the risk falls by a factor of $\sqrt n$.”

The new “at least 50 trading days” caps participation at 4% of **actual** volume. With historical ADTV of \$10M, actual volume could rise to \$20M a day. At the cap the \$20M position would take only 25 days to sell. Say “At \$10M of volume a day, trading at most 4% lets you sell at most \$400,000 a day, so you need at least 50 trading days.”

### 8.4 · error · §10.2.3, Table 10.3 and takeaway 4(c), pp. 232–234, 257, L81–113, L458 (2.17, 2.18, 3.16, 4.5) — which average and which count

L85 now includes all 100 stocks, but L95 again compares the best names with the low-conviction ones. If the other 95 average $a$, the full average is $(5\alpha_h+95a)/100$. Break-even against the full book gives $\alpha_h/\alpha_\ell=\sqrt{20}\simeq4.472$, or $\alpha_h/a=1+\sqrt{20}\simeq5.472$ against the remaining 95. Change “exact” to “about 4.5” in note 2.17.

Use expected **position** returns on both sides, reversing the stock return on a short. A long expected to gain 1% and a short whose stock is expected to lose 1% average 1% on equal gross dollars, though the two stock returns average zero. Call GMV times that rate expected dollar PnL at L81. Define CPR as the selected average divided by the positive all-coverage average, including the selected names. Carry that definition through L95 and the table caption. The new L93 denominator also conflicts with takeaway 4(c). With CPR 2, covering 100 and holding 50 gives a 4% limit using coverage and 8% using holdings. Write “the number of stocks you cover” in the takeaway.

### 8.5 · error · §10.4.3, pp. 241–242, L214 (2.24, 3.17) — selling one factor portfolio or all of them

Equation (14.48), p. 318, lets you trade **all** the model's factor portfolios together. With inverse specific-variance regression weights and a slack size limit, Chapter 4's ten stocks give optimal signed sales of $(10,-25,87.5)$ million for Country, Size and Value. If you can trade only the very same Value portfolio, Insight 10.2 gives a sale of $31.272996/0.403208\simeq77.56$ million. The numerator is the covariance of its return with core PnL. The denominator is its return variance. Both use daily returns in percentage points. Country and Size are still in the book.

“This does not hold for any other basket” also goes too far. Give three stocks unit loadings on one factor, unit factor variance and independent unit specific variances. With holdings $(0.6,0,0.4)$ and basket $(0.5,0.3,0.2)$, covariance and basket variance both equal $1+0.38$. Selling one unit is optimal even though the model basket is equal-weighted.

Say that the full hedge is optimal when you can trade the whole set in §14.8 without a binding limit. For one instrument, use the regression slope. Overlap alone gives no guarantee. Label the 0.33 calculation as an isolated Value exposure with unrelated hedge noise. Chapter 4's 0.57% noise is for the ordinary least-squares example. Correct the 2.24 note to include the joint trade.

### 8.6 · gap · §10.4.4 and Procedure 10.2, pp. 243, 245, L225, L243 (2.23) — the return used for both estimates

The deputy note says step 5 gives the same instruction as the prose. Step 5 mentions only beta. The ruling explicitly includes correlation in both places. If a basket earns $T+F$ with independent unit-variance theme and factor returns, the raw correlation with $T$ is $1/\sqrt2$ and the slope is $1/2$. Once you offset $F$, both are one.

Use “Measure both correlation and beta using the theme return and the instrument return after your factor offsets. Regress the theme return on that net return.” This also fixes the units of “the slope of Insight 10.2” at L225. That insight regresses dollar PnL and gives dollars to sell. The 0.64 in the ETF example is a return-on-return slope, multiplied by dollar exposure once.

### 8.7 · error · §10.4.4 and takeaway 6, pp. 243–245, 257, L225, L231, L243, L462 (2.28, 3.7, 3.10) — the takeaway loses the zero floor

The new takeaway instructs the reader to hedge $1-1/t^2$ unconditionally. At $t=0.5$ it gives $-3$, adding three times the exposure with a unit-beta basket. At zero it divides by zero. The bare “Below one, do not hedge” at L225 also remains ambiguous for the example's $t=-1.73$, which calls for a purchase of about \$28M.

Give the cutoff first in the rule and step 5. Hedge zero for $|\hat b|\le s$ and $1-(s/\hat b)^2$ otherwise. For $s>0$ this gives the $|t|\le1$ cutoff, and for $s=0$ it gives a full hedge of any nonzero exposure. To keep the takeaway on one page, use “Measure the theme exposure. Hedge only if its magnitude exceeds its standard error, using the fraction in §10.4.4.”

### 8.8 · clarity · §10.5.2 and Procedure 10.3, pp. 248–249, L280, L286, L297–298 (2.32, 2.33) — target versus order

An unchanged \$10M IPO position fixes the new target at $10\times1.375=\$13.75$M short. “You sell \$3.75M more” also assumes the **current** peer short is still \$10M. It can have moved with prices or with the weekly revisions in step 5. If the short is now \$12M you sell \$1.75M. State both starting values in the example and note 2.32. In step 5, trade the difference from the current short and recheck the remaining factor exposures as in step 4.

### 8.9 · error · §10.6.3 and Procedure 10.5, pp. 255–256, L419, L427 (2.39) — a name can also be in the theme

The new instruction removes a stock's modeled factor return but leaves any theme return already counted on a separate line. Suppose the \$10M IPO has zero modeled factor PnL, a theme beta of one, a theme rally of 10% and a total stock loss of 30%. Its share of the theme line is $+1$ million. Adding the full $-3$ million gives $-2$ million for the name, one million too high.

In both places, use the stock return left after **all** factor and theme moves already counted. Here the residual is $-40\%$, so $1-4=-3$. Alternatively, exclude the name from those lines and apply its total return once. To keep the printed \$6.3M and \$3M, say the IPO has zero theme loading in this example. Otherwise recompute the book’s theme exposure including the IPO and make the 30% fall residual to both.

### 8.10 · error · Deputy notes on pp. 232, 245, 255, L81, L243, L419 (3.16, 2.30, 2.39) — what v1 said

- **3.16.** V1 L146 promised a measure of “this important dimension of performance.” It never expressly said Chapter 11 estimates CPR. Say the revision clarifies what was ambiguous.
- **2.30.** V1 L246 already said “trade minus” and included “times the beta of the theme to the instrument.” The note drops both and says stale inputs always make the basket too large. For a unit-beta hedge, reducing the exposure and standard error from $(10,8)$ to $(9,3)$ increases the required hedge from $3.6$ to $8$. Replace the note with “Step 5 used the original exposure and t-statistic after the stock trades. It now repeats steps 3 and 4 before sizing the remaining hedge.”
- **2.39.** V1 L452 already said “In the technology portfolio.” It left the hedge state and the meaning of the stock return unclear. Say that the revision identifies the pre-hedge case, separates the two books and specifies the residual shock. V1 listed the losses separately.

### 8.11 · gap · §10.3, p. 236, L128 (3.11) — the reason for omitting the five-level table

The footnote says the chapter “has no room” at 12pt. That conclusion is an estimate for a different setting. The root at `hedging-v2` specifies 10pt. Turn 7 reports 38 pages at 10pt without review notes and estimates 43 pages at 12pt (changelog 469–487). The present 42 pages including notes and the blank verso do not settle whether the table fits. The ruling made the table conditional on space.

Identify 12pt as an estimate in the note and check the compact table against the author's intended setting without the temporary notes. If the 10pt text with the table stays within 40 pages, include it under 3.11. Otherwise record the measured constraint.

### 8.12 · clarity · Turn 7 changelog, lines 335, 382, 403, 406 (2.31, 3.13, 3.16) — wrong pointers

The parenthetical at 335 equates `9f33eca` with `hedging-v1`. That commit is the deputy turn. The tag resolves to `57fb4b4`. The two chapter files match at both commits. Identify `9f33eca` as the task base and `57fb4b4` as the chapter tag’s commit.

The day-one zeroes are in **step 2** of Procedure 10.3, p. 249. H115 prints **§7.2 and Procedure 7.2** on p. 223. L113 prints **§11.3.1** on p. 233. Correct “step 1,” “7.1” and “11.4” in the record. Keep the live `\ref` targets.

## Build and references

`latexmk -pdfxe APC_2nd.tex` returned 0 and reported the targets up to date. The 378-page build has no compile errors or overfull boxes.

**Chapter 10 warnings.** Four citations still print as question marks. They are `ederington1979` on p. 241, `field2001` on pp. 246 and 249, and `rock1986` on p. 247. The log records the second `field2001` on p. 248, but the revised sentence actually prints on p. 249. The three entries are in the Turn 1 changelog and absent from the shared bibliography. The unit has seven underfull vertical boxes and one underfull horizontal box.

**Elsewhere.** The unresolved `tab:stress_scenarios` on p. 55, `unicode-math` and `mathtools` command warnings, Lucida Sans Typewriter italic substitution and other underfull boxes are outside this revision.

VERDICT: fix-first
The single-instrument hedge and the new takeaway can produce the wrong trades. A scenario can still count a stock's theme return twice, and the concentration rule gives different limits depending on which passage the reader follows.
