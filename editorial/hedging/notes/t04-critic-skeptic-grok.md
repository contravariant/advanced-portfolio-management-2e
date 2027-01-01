# Critic-skeptic · hedging · turn 4

Reviewed `chapter_hedging_wiley.tex` and `chapter_limits_wiley.tex` against the current book, `appendix_thematicfactors_wiley.tex` (the proof cited for the market-weight formulas), `chapter_leverage_wiley.tex`, and the daily factor files for 1998–2020. Arithmetic and the factor-file sums are in `editorial/hedging/notes/t04-checks.py`. The scenario tables match those files; they are not among the items below.

### 4.1 · error · tab:riskdecomposition - industry volatility of 392, and the groups that "sum to 100%"

The industry row prints a volatility of 392 in a book whose factor volatility is 5.5 and whose style volatility is 3.8. The same paragraph says the main groups are idiosyncratic and total and that those two sum to 100%.

Evidence. Style and industry are the two pieces of factor risk, so the volatility of their sum is the factor volatility, 5.5. For any two random variables the volatility of the sum is at least the difference of the volatilities. `|392 − 3.8| = 388`, which is already larger than 5.5. The printed industry volatility cannot be the volatility of that row. Idiosyncratic volatility 13 and factor volatility 5.5 do combine: `sqrt(13² + 5.5²) = 14.12`, which is the printed total of 14.1, so the rest of the group rows are on one scale and 392 is not. The percentage column is internally consistent and should be left alone: the style rows sum to 7.30 against a group of 7.6, the industry rows sum to 7.70 against a group of 7.4, and `7.30 + 7.70 = 15`, which is the equal split of covariance the paragraph describes. On the sentence: idiosyncratic is 85 and total is 100. The two groups that sum to 100% are idiosyncratic and factor, 85 and 15. One cell to check in the same pass: every other factor is built as `$Vol ≈ |exposure| × 1%` (Momentum 3.11 on 320 is the largest departure, at 0.97%). Semi HW prints 3.36 on an exposure of −33, a factor volatility of 10%, with a variance share of 0.12. That pair is not impossible on its own, because a marginal share can be small when the factor hedges another industry, but it is the only row that breaks the rule the rest of the table follows.

Change. Replace 392 with a volatility on the scale of the style group. If the 7.4% is read as a standalone share of total variance it is about `$3.8M` (`sqrt(0.074 × 14.1²)`). Rewrite the group sentence so that idiosyncratic and factor are the two groups that sum to 100%. Confirm whether Semi HW is meant to be a 10% factor or a 1% factor like the three industries above it.

### 4.2 · error · tab:stockloadingsandcontributions - every recommended trade enlarges the momentum short

The page says 12-month momentum, exposure −320, is the factor to cut: its dollar exposure exceeds the guideline, and it contributes 5.05% of variance. Procedure `proc:test` then tells the reader to pick trades that reduce overall factor risk and that specific exposure. The Action column does the first and undoes the second.

Evidence. The change in momentum exposure from a trade is the stock's momentum loading times the change in net market value. Taking each action one million dollars in the direction the table names:

| Stock | Action | Loading | Change in momentum exposure |
| --- | --- | --- | --- |
| ADBE | BUY | −0.32 | −0.32 |
| MSFT | SELL SHORT | +1 | −1.00 |
| CSCO | REDUCE | +0.5 | −0.50 |
| IBM | SELL SHORT | +0.25 | −0.25 |
| INTC | COVER | −0.52 | −0.52 |
| NVDA | DO NOT TRADE | +1.2 | 0 |

The book is already short 320 of momentum. All five trades that have a direction make that short larger. The one trade that would shrink it, buying NVDA, is the row marked do not trade. The actions follow the sign of stock MCFR (negative MCFR, increase the net market value; positive MCFR, decrease it). That is the direction that reduces total factor risk. It is the wrong direction for an exposure that is already the largest short in the book.

Change. Either replace the Action column with trades that cut the absolute momentum exposure (buy high momentum, cover high-momentum shorts, sell low-momentum longs), or say in the paragraph above the table that these trades cut total factor risk and make the momentum short larger, so a second pass is required for the exposure limit in `ssc:signlefactorexposures`. The procedure's "both" cannot stand next to this table as written.

### 4.3 · error · ssc:factorrisklimit - "hard to argue against a p lower than 75%"

The sentence endorses a percentage of idiosyncratic variance below 75%. The same page, the takeaway, and Chapter `ch:managingportfolio` treat 75% as a floor.

Evidence. "Hard to argue against X" accepts X. Here X is "a p lower than 75%." The index entry on that sentence is "Percentage Idio Variance!Minimum targets." The insight immediately above says that beyond 75% the benefits of a higher idiosyncratic share may be offset by costs. The next clause of the same sentence tells the reader who is already above 75% what to ask next. Takeaway item 6 says "Don't go below 70% idio var; and almost never below 50%." Section `sec:howmuchidio` discusses tightening from 70% toward 80%, and its table keeps 70% as the bottom row. The identity and Table `tab:sharpedecay` are right: with no factor skill, `(IR − SR) / IR = 1 − sqrt(p)`, and the printed losses 2.5, 5.1, 7.8, 10.6, 13.4 match. The dollar example `0.2 × (10)² = 20`, square root 4.47, printed as `$4.5M`, matches. Only the recommendation is reversed.

Change. Write the sentence as a floor: it is hard to argue for a `p` below 75% when the book is aimed at idiosyncratic returns and the model is a good one. Leave the identity, the table, and the cost caveats.

### 4.4 · error · ssc:marketrisklimit - the second GMV formula inverts the Sharpe ratio

The subsection displays two formulas and calls each the optimal percentage of gross market value allocated to the market. The examples match the first. The second contradicts the examples and the appendix the footnote cites.

Evidence. Appendix `ssc:mvo`, for two uncorrelated assets, gives the ratio of gross market values and then the share of the total:

`g_m / g_p = (σ_p / σ_m) × (s_m / s_p)`,

`g_m / (g_m + g_p) = 1 / (1 + σ_m s_p / (σ_p s_m))`.

The first display in the chapter is that share. With Sharpe 1.5 against a market Sharpe of 0.5 it is `1/(1+9) = 10%` of variance, as printed. With `σ_port = 3%`, `σ_m = 15%`, the same Sharpes, the gross-market-value share is `1/16 = 6.25%`, as printed. With `σ_port = 0.6%` and Sharpe 2 it is `1/101 ≈ 1%`, as printed. The second display is

`GMV_m / GMV_total = (σ_port / σ_m) × (Sharpe_port / Sharpe_m)`.

On the two examples that product is 60% and 16%. The Sharpe ratio is upside down relative to the appendix: the appendix multiplies the volatility ratio by `s_m / s_p`, and the chapter multiplies it by `s_p / s_m`. Labeled as a share of the total, it is neither the share nor the ratio `g_m / g_p` (6.7% in the first example). The examples then switch to a subscript `w` (`\sharpe_w`, `\text{Sharpe}_w`) that the formulas never define; the numbers are the portfolio Sharpe under another name.

Change. Delete the second display. Keep the share formula, which is the one the examples and `ssc:mvo` use. If a ratio of the two gross market values is useful, print the appendix's `g_m / g_p`, with the market Sharpe in the numerator, and label it as a ratio of the two books rather than as a share of the total. Use one subscript for the portfolio Sharpe.

### 4.5 · error · ssc:singlestocklimit - the displayed test puts the ratio outside the square root, and the 50% sentence

The solved limit and Table `tab:idioconcentration` are right. The inequality displayed between the derivation and the solution is a different test, and the sentence that follows the solution quotes a concentration the page's own ceiling does not allow.

Evidence. The derivation, for 100 names and a 20% cap, requires `α_h > α_ℓ × sqrt(100/5)`. `sqrt(20) = 4.47`, which is the "four and a half times" in the prose. The general test is `α_h > α_ℓ × sqrt(N × max percentage)`, with `N` the number of names and the max percentage equal to `1 / n_h`. The displayed line closes the square root after the name count, leaves the parenthesis after `1/` unclosed, and so reads

`α_h > α_ℓ × sqrt(N) / (1 / max percentage) = α_ℓ × sqrt(N) × (max percentage)`.

At the example that is `10 × 0.20 = 2`, twice the undifferentiated alpha, where the prose requires four and a half times. The next line solves the correct relation, `max percentage = (α_h / α_ℓ)² / N`, and the table matches it (the 2.2 and 2.7 and 0.7 entries are 2.25, 2.667 and 0.667 rounded). The sentence after that solution says you can put 50% of your capital in a 20-stock portfolio. At the conviction-profitability ratio of 2, which the same paragraph says even the best managers do not exceed, the solved formula gives `4/20 = 20%`. A 50% cap on 20 names would require a ratio of `sqrt(10) ≈ 3.2`.

Change. Put the whole ratio under the radical, `sqrt( N / (1 / max percentage) )`, and close the parenthesis. Replace 50% with the number the formula gives at the ratio the paragraph treats as the high end, 20% for 20 names at a ratio of 2, or drop the illustration and point at the table.

### 4.6 · error · Optimize If You Must - the program puts back the constraint the paragraph rejects

The prose says a minimum-risk constraint is unusable, and the program printed immediately underneath includes a lower bound on factor risk. The paper cited for the hardness claim is about a different problem. The appendix formulation of the same program has the upper bound only.

Evidence. The paragraph says the natural size constraint would be a minimum total risk, then rejects it: "a quadratic program with a single greater-than constraint on risk is NP-hard" (`pardalos1991`), and adopts a minimum gross market value instead. Pardalos and Vavasis, "Quadratic programming with one negative eigenvalue is NP-hard" (Journal of Global Optimization, 1991), prove that a quadratic objective with one negative eigenvalue is NP-hard. That is an indefinite objective, not a constraint of the form risk `≥` a number. The displayed program then lists "factor risk is bounded below and/or above" next to "GMV is bounded below." A lower bound on factor risk is the greater-than constraint just set aside. An upper bound, risk `≤` a number, is the convex constraint the paragraph called "the maximum tolerable factor risk." Section `ssc:tacticaloptimization` already writes that convex constraint and no lower bound: `b' Ω_f b ≤ σ_f²`, together with the minimum gross `∑ s_i v_i ≥ g`.

Change. In the qualitative program, bound factor risk from above only, matching the appendix. Keep the lower bound on gross market value, which is the substitute the paragraph argues for. Point the footnote at what Pardalos and Vavasis actually prove, or replace the citation; the contradiction in the display does not depend on which paper is named.

### 4.7 · error · takeaway item 7 - "this will generate perfect hedges"

The takeaway says an automated hedging program generates perfect hedges. The body of the same chapter, its appendix, and the tour it extends all say a hedge leaves something behind.

Evidence. Takeaway item 7: "This will generate perfect hedges that you can choose to include in your portfolio." The systematic-hedging section, which is what item 7 is summarizing, says the optimization minimizes transaction costs while bringing factor exposure, factor risk, and single-factor exposures within limits. Insight `ins:hedgecorrelation` gives the minimum-variance result: the best hedge removes a share `ρ²` of variance and leaves volatility `sqrt(1−ρ²)`. At `ρ = 0.9` that is 44% of the volatility still there (`sqrt(0.19)`); the prose's "only 56% of the volatility" is the complementary reduction, `1 − sqrt(0.19)`. At `ρ = 0.5` the reduction in volatility is 13%. The ten-stock Value example keeps two thirds of the variance, because `0.4² / (0.4² + 0.57²) = 0.33`. Procedure `proc:nonfactorhedge` hedges only the fraction `1 − 1/t²` of an estimated exposure. Appendix `ssc:basicoptimization` says factor-mimicking portfolios contain idiosyncratic risk "and this risk should not be ignored." An internal hedge can zero the model's factor exposures; that is a zero inside the model, and Chapter `ch:risktour` already lists what it does not fix: basis risk against the model's market factor, a tolerance band rather than exact zero, and betas that drift (the `$3.35M` gap by the end of 2020). The tour says Chapter `ch:managingfactorrisk` extends that calculation.

Change. Replace "perfect hedges" with the claim the section actually makes: hedges that bring the model's factor exposures inside the limits, chosen by the manager, and still short of the risks in `ins:hedgecorrelation` and `sec:nonfactorhedging`.

### 4.8 · error · proc:iporisk step 4 - the peer basket double-counts the factor hedge

Step 4 hedges the IPO's factor exposures and then sells a basket of peers. For the software IPO in the example, the peers carry the same country and industry exposures the first hedge just removed.

Evidence. The example gives the new stock a loading of 1 on Country and on Software and a `$10M` allocation. Procedure `proc:test`, applied to those exposures, shorts about `$10M` of country and `$10M` of software. A basket of listed software companies in the same country has loadings of the same kind. Selling `$10M` of it, at the starting beta of one, shorts country and software a second time. The subsection heading calls the peer basket "the natural hedge" of what the stock has in common with its peers, which is the industry and the country, so the basket is a substitute for that part of the factor hedge. Nothing in the section says the basket is factor-neutral. Two sections earlier the chapter already has the order that avoids the double count: "Hedge in order, from the instrument that brings the most exposures along to the one that brings the fewest, and recompute the exposures of the book after each step: the theme basket first," and a bank basket "has exposures of its own to the market, to industries and to styles, and you will have to offset them." The rest of the IPO arithmetic holds: the MCFR line `−0.37×10 − 2.20×8 − 1.03×10 + 2.46×10 = −7.0`; idiosyncratic volatility `sqrt(13² + 6²) = 14.3`; `36/205 ≈ 18%`; the shrinkage weight `n/(n+36)` and the blend `0.625×1.6 + 0.375×1 = 1.375`. The inputs are marked illustrative. The peer-average beta of one is the beta of a basket to itself under the weighting that defines the basket; say so if the hedge stays one-for-one on the first day.

Change. Give step 4 one action. Sell the peer basket first and then run `proc:test` on the combined book, so the factor trades offset what the basket did not remove. Or require the basket to be the factor-neutral mimicking portfolio of `sec:customfactors`, and then hedge the IPO's factor exposures once.

### 4.9 · error · ssc:factorrisklimit - a lower p does not let you run at a lower leverage

The section says that a lower risk-adjusted performance means a lower leverage ratio, and that a lower `p` means you can have lower leverage because the Sharpe ratio is lower. The leverage chapter, which is the "later question" promised in the same paragraph, has the floor and the ceiling moving in opposite directions.

Evidence. Section `ssc:factorrisklimit`: "a lower risk-adjusted performance means, among other things, a lower leverage ratio," and "a lower `p` means that you can have lower leverage, since your SR is reduced." With no factor skill the Sharpe ratio is `IR × sqrt(p)`, so a lower `p` does lower the Sharpe ratio. Equation `eq:leverage_lowerbound` then raises the leverage you need for a return target, `L ≥ (√n / σ) × (minimum return) / Sharpe`. Equation `eq:leveragebounds_ir` writes both sides in `p`: the floor has `sqrt(p)` in the denominator and the ceiling has `sqrt(p)` subtracted in the denominator. When `p` rises, the text of that chapter says the lower admissible leverage decreases and the highest admissible leverage increases, "allowing sufficient leverage." Table `tab:leverage`, at 100 stocks, a 15% return target and a 10% drawdown, prints the floor at 7.50 when the Sharpe ratio is 1, at 5.00 when it is 1.5, and at 3.75 when it is 2. The lower Sharpe ratio forces a higher minimum. In those same rows the maximum is below the minimum, so there is no leverage that satisfies both. "You can have lower leverage" describes neither bound.

Change. Point forward to `eq:leveragebounds_ir` and say what it says: a lower `p` raises the leverage required to hit a return target and lowers the leverage a drawdown limit will bear, and the two bounds can cross. Delete "a lower leverage ratio" and "you can have lower leverage."

VERDICT: fix-first

Each of the nine items is a statement the same chapter, or the appendix and the leverage chapter it points to, already contradicts; the identity for the Sharpe decay, the concentration table, the non-factor and IPO arithmetic, and the scenario tables are consistent with the factor files and can stand. The next revision should correct the nine statements in place. Semi HW's `$3.36M` and the three citation keys named in the done-file are questions for the author, not further charges against the arithmetic.
