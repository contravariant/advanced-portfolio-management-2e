# Turn 6 · A Tour of Risk and Performance

Line numbers refer to `chapter_tour_wiley_edited.tex` at `riskperformancetour-v2`. Ruling numbers refer to turn 4.

## Content

### 6.1 · error · §3.2, line 76 (2.6) - When expected return equals alpha

“Only when its beta is zero” is too strong. The preceding sentence implies $E[r_p]-\alpha_p=\beta_p E[m]$. If $E[m]=0$, even a portfolio with beta one has expected excess return $\alpha_p$. With beta zero, realized PnL still includes residual surprises. Say that zero beta eliminates the market term for every market move and leaves weighted alpha **in expectation**.

### 6.2 · error · §3.3, line 89 (2.8) - The proposed calculation misses the market adjustment

“To estimate a year of alpha we add up the daily returns” gives the wrong number. For BAC in 2018, the 251 daily excess returns sum to −15.480%. Annualizing their mean gives −15.54167%. The annualized fitted market contribution is −4.67643%, leaving $252(\bar r-\widehat\beta\bar m)=-10.86524\%$, which rounds to the −10.9% in Table 3.1. See the [recomputation](t06-verify-codex-check.R).

Tell the reader to subtract the fitted market contribution each day, average what remains and multiply by 252. The roughly 16% annual noise estimate can stay.

### 6.3 · error · §§3.3 and 3.12.1, lines 87 and 788–792 (1.20, 3.7) - What the 95% calculation assumes

Footnote 5 says “exact only if” and appeals to the tail counts of §3.5.1. Those counts measure returns. A heavy-tailed market plus independent Gaussian regression errors can produce heavy-tailed stock returns while the conditional $t$ intervals are exact. Even under the classical model the fitted residuals sum to zero, so they cannot be independent. The converse also fails. Multiplying all independent standard normal errors by a shared, independent positive random scale produces dependent errors but leaves the $t$ statistic unchanged.

Give the sufficient conditions directly. Conditional on the observed market series, independent zero-mean normal **errors** with common variance give exact 95% coverage. Otherwise call the figures conventional intervals. Replace the blanket assurance about robustness with a specific check or drop it. For example, using HC3 standard errors with the same critical value widens KO’s 2018 beta interval from $[0.361,0.550]$ to $[0.324,0.588]$, still below one.

### 6.4 · clarity · §§3.2–3.4 and 3.9, lines 76, 89, 141 and 611 (1.26, 2.9) - Definitions still arrive late

The new alpha calculation already asks the reader to scale “daily residual volatility” on p. 25. The definition as a standard deviation arrives in §3.4. Give it at “comparable volatility” on p. 24. In the new replay formula, “holding $n$” uses an unexplained $n$ that later counts days in §3.12.1. Use “last holding” or define the number of holdings there.

### 6.5 · gap · Example 3.1 and §3.12.2, lines 194–196 and 795–799 (2.9, 2.1) - Assigning the entire beta to one source

The two 12% price declines illustrate what happened in a single scenario. Even if the total response is always proportional to the market, that fixes only the sum of the two covariance terms in (3.8). Adding the same market-correlated revision to both news terms on other days leaves their difference unchanged and shifts beta between the terms.

To justify “all in the first term” and “all in the second”, specify that across market outcomes the first company’s required return stays fixed and the second company’s expected payouts stay fixed. Keep the 1.2 calculation identified as the simple-return illustration.

### 6.6 · error · §3.5.1, lines 237–252 (1.16, 2.11) - What survives rescaling

The paragraph before Insight 3.1 asserts that individual stocks have approximately the same standardized shape. [Plerou et al., eqs. (10)–(11) and Fig. 7](https://arxiv.org/pdf/cond-mat/9907161#page=4) compare pooled size groups. Present the common shape for individual stocks as an assumption here too.

The same paragraph gives “a leveraged position” as a reason the shape changes. With fixed leverage $a>0$ and deterministic financing $c$, standardizing $aR+c$ gives exactly $(R-E[R])/\operatorname{sd}(R)$. Give an example where exposure changes with losses, such as a margin call forcing a sale, or keep just the option example.

### 6.7 · error · §3.5.2, line 370 (2.16) - NAV changes with performance

“The capital that investors have put in” describes contributions. [NAV is current assets less liabilities](https://www.investor.gov/introduction-investing/investing-basics/glossary/net-asset-value). With \$25M subscribed and a \$1M loss, ignoring other flows, NAV is \$24M while subscriptions remain \$25M. Define NAV as the investors’ current equity in the fund and identify \$25M as **opening** NAV for each test.

### 6.8 · gap · §3.5.2, line 409, footnote 20 (1.13) - Which pairs the median covers

“Across all such pairs of US stocks” overstates the sample. The [Axioma check](t01-axioma.py) gives 0.7281 for BAC–JPM and a median of 0.1383 for 110,325 same-industry pairs among 2,642 US common stocks. The screen requires complete daily USD returns and membership in the AXUS4-SH estimation universe with the same single industry at both 2019 endpoints. Of these pairs, 64.9% had a correlation below 0.20.

Keep the qualification in the footnote as directed. Name the sample and say explicitly that the strong correlation in the bank example cannot be assumed for industry peers. This matters because the adjacent Insight 3.2 still says “almost always”.

### 6.9 · error · Procedure 3.1, step 3 and §3.12.4, lines 419, 859 and 869–871 (2.15) - Shorts and zero residuals

A \$1M short with 1% residual volatility has a residual dollar standard deviation of **\$10K**. The signed input to the covariance calculation is −\$10K. Calling both quantities “volatility” risks losing the sign in (3.13). Also, the ideal market position in Tables 3.6 and 3.9 has zero residual variance. Its correlation with any residual is undefined, so the instruction to compute a correlation for every pair fails on the chapter’s own book.

Use $s_i=w_i\sigma_{\epsilon,i}$ as the signed input, $|s_i|$ as residual dollar volatility and $2\rho_{ij}s_i s_j$ for each pair. Skip zero-volatility positions in this step. Their residual covariances are zero.

### 6.10 · error · §3.5.2, line 441 (2.16) - Industry tilts and long–short risk

The caveat says “the risk is higher” whenever longs and shorts occupy different industries. Keep the example’s 50 longs, 50 shorts and \$10K residual volatility per position. Give each standardized residual 9.9% common variance, 0.1% from its own industry and 90% independent variance, with independent drivers. Correlations are 0.100 within industries and 0.099 across them. The 2,450 same-side pairs add covariance and the 2,500 opposite-side pairs subtract it. The result is

$$
\$10{,}000\sqrt{100+2[2450(0.100)-2500(0.099)]}
=\$10{,}000\sqrt{95}\simeq \$97{,}468.
$$

Say that industry concentration **can** raise risk above \$100K when the signed covariance terms add up to a positive amount.

### 6.11 · gap · §3.6, lines 508–511 (2.2, 1.18) - What the rally explains

The new conclusion says the stock went up “because the market rallied”. With the printed inputs, the model assigns BAC a 1.06843% market contribution against a 0.139% return. It establishes underperformance relative to a fitted exposure. Equation (3.18) also leaves beta error in the remainder. Say that on the betas used, the model credits the market with more than the stock gained. Leave the cause of the move open.

### 6.12 · error · §3.7, line 555 (2.2) - Good alpha and the value of market exposure

“If your alpha is good, market exposure makes the portfolio worse” conflicts with the section cited in the same paragraph. In §9.2.2 (`chapter_limits_wiley.tex`, lines 80–90), take the uncorrelated case with stock-selection Sharpe 1.5 and market Sharpe 0.5. At fixed total volatility, allocating 10% of variance to the market gives $1.5\sqrt{0.9}+0.5\sqrt{0.1}\simeq1.581$, above 1.5.

Say that stronger stock selection reduces the optimal market share in this example. A mandate can separately call for zero beta.

### 6.13 · gap · §3.8, line 565 (2.19) - Margin on the ETF short

The comparison describes restricted ETF sale proceeds and futures margin. It leaves out the equity the short seller must maintain in the margin account. [Interactive Brokers’ worked example](https://www.interactivebrokers.com/campus/trading-lessons/short-selling-and-margin/) separates the sale proceeds from the additional equity.

Add a clause that the broker also requires margin against the ETF short. Keep the author’s rebate footnote intact.

### 6.14 · gap · §3.9, both versions of episode 5, lines 642–659, 679–696 and 917–921 (2.20) - The quarter is a new modeling assumption

The two tables use the 2019 daily slopes as sensitivities to a **quarterly** market return. A zero opening dollar beta need not cancel the compounded effect of daily moves. Take two days with market returns +5% and −5%, zero cash and zero daily stock-specific returns. A buy-and-hold stock with daily beta $\beta$ returns $-0.05^2\beta^2$. The hedged book makes

$$
-0.05^2[10(1.21)^2+5(0.41)^2-14.15]\ \text{million dollars}
=-\$3{,}328.75
$$

even though opening dollar beta times the period market return is zero. The rest of the quarter can be flat. State that the table models the quarter as a single period, assumes the daily estimates apply at that horizon and holds the two stock-specific forecasts fixed. The \$500K rows then follow.

### 6.15 · error · §3.9, suggested rewrite, line 668 (1.3, 1.14) - The normal model has no finite loss cutoff

“Many times larger than a volatility estimate and a normal model allow” treats a standard deviation as a bound. A normal law assigns positive probability below every finite threshold. Compare frequencies instead. The market had 12 days at least three standard deviations below its mean in 1,259 observations, against $1{,}259\,\Phi(-3)\simeq1.70$ expected under the normal model.

### 6.16 · gap · §§3.12.5 and 3.12.7, lines 896 and 923–927 (2.1, 1.1) - Linking daily excess PnL

“Over several days, add the daily amounts” needs a convention. For one opening dollar held through two days, summing daily excess PnL gives $r_1+(1+f_1+r_1)r_2$, where $f_t$ is the cash return. The exact terminal difference from cash in (3.22) includes another $f_2r_1$. On the 24-day unhedged path, summing daily excess PnL gives −\$10.07278M, while the terminal difference is −\$10.07698M.

Distinguish the arithmetic attribution total in §3.6 from the terminal comparison in §3.12.7. To recover the latter, carry each day’s excess PnL forward at the subsequent cash returns before summing. This is separate from the approved approximation in Table 3.10.

## Build and layout

### 6.17 · error · §3.7, line 555 (2.18) - Missing citation and wrong publisher

`latexmk -pdfxe APC_2nd.tex` completed with exit 0, 356 pages and no compile errors. The new natbib warning names p. 45. Footnote 24 actually prints “2019 SBBI Yearbook (?)” on p. 46. `sbbi2019` is absent from the shared bibliography.

The proposed entry in `changelog.md`, lines 86–92, would credit Wiley. [Duff & Phelps’ 2019 handbook, footnote 12](https://www.kroll.com/-/media/assets/pdfs/publications/valuation/coc/2019-valuation-handbook-us-industry-cost-of-capital.pdf#page=12) dates the change to self-publication to the 2018 edition. Wiley published 2016 and 2017. [The 2019 exhibit](https://icc.illinois.gov/docket/P2020-0308/documents/297597/files/518850.pdf#page=18) supports the rates used in the text.

Have the bibliography owner enter `publisher = {Duff \& Phelps}`, omit the unsupported Hoboken address and confirm the author credit on the title page before adding the key. The [publisher’s cover reproduction](https://vasdc8grscoc.blob.core.windows.net/resources/FAQ-Publications-Final.pdf#page=6) does not establish the formal byline.

### 6.18 · error · §3.3, pp. 25–26 - The Table 3.1 link goes to Koller

The `xdvipdfmx` warnings about starting and ending annotations have a visible consequence. The Koller citation at line 129 breaks after the surname on p. 25. The PDF assigns `cite.koller2015` to the first line of the revised footnote 5 and to “The intervals in Table 3.1” below it. That link targets p. 349. Table 3.1 is on p. 26.

Keep the short Koller citation together across the page break or reflow that paragraph. Recheck the footnote’s table link after rebuilding.

### 6.19 · gap · New footnotes, pp. 38 and 50 - Missing PDF destinations

The new footnote markers 20, 27 and 28 point to `Hfootnote.24`, `Hfootnote.34` and `Hfootnote.35`. All three targets are missing from `pdfinfo -dests APC_2nd.pdf`. Poppler reports failed lookups when extracting the links. This affects 38 footnote links in the tour and occurs elsewhere in the book.

Flag the shared footnote setup for the book owner. Restore matching PDF destinations or disable footnote hyperlinks at book level, then test the new markers. Their printed text is present.

### 6.20 · clarity · §§3.6–3.7, pp. 43–45 (2.3) - Two lines occupy page 43

After the new episode 2, p. 43 contains only the final two lines of §3.6. Figure 3.4 starts p. 44, with a very large gap between the §3.7 heading and its two-line introduction. Episode 3 starts p. 45. Try removing the existing `\filbreak` before Figure 3.4 at line 516. Let the figure follow the paragraph on p. 43 and check the heading with episode 3.

### 6.21 · clarity · §3.9, pp. 51–52 (1.3) - The original ending floats into the alternative

The “suggested rewrite” starts on p. 51. Insight 3.4, the original ending at lines 662–664, prints **after** that start at the top of p. 52. The alternative then supplies its own ending as Insight 3.5 on p. 55. While both versions are under review, flush the original float before the rewrite heading. After the author selects a version, check the 40-page target again. The chapter currently occupies pp. 21–63, followed by a blank verso.

The log reports five underfull vertical boxes in this chapter on pp. 36, 40, 44, 46 and 52. Other build warnings concern Libertine font substitutions, the microtype footnote patch and unicode-math conflicts. Chapter 4 has three unrelated missing citations (`daniel1997`, `rohe2023`, `merton1980`). The BibTeX and MakeIndex logs also flag `sec13f`, `jurczenko2015`, `orwell1946` and competing index formats for “Information Ratio” on p. 147.

VERDICT: fix-first
The alpha instructions, residual risk procedure and market allocation advice can lead readers to incorrect calculations or decisions. The citation and PDF navigation also need repair.
