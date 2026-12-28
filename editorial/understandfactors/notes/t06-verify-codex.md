# Understand Factors — verification of the turn 5 revision

Locations refer to the printed pages of `APC_2nd.pdf` and lines of `chapter_factoradvanced_wiley.tex` at `understandfactors-v2`. The accompanying `t06-verify-codex-check.py` reproduces the data checks. SH and MH denote the short- and medium-horizon versions of AXUS4.

### 6.1 · error · §5.1 and §5.2.2, pp. 109 and 115 — Country and industry exposures (1.8, 2.11)

Line 71 gives a portfolio a dollar of Country exposure “and none to the others.” Line 188 still says that the industry portfolio eliminates exposure to “all factors that are not the industry itself.” Taken literally in the displayed country and industry columns, both contradict the partition. Every dollar belongs to one industry, so its Country exposure equals the sum of its industry exposures. Chapter 4's Banks spread has **minus half a dollar of Staples**, as the new example correctly shows.

On p. 109 say that a dollar of Country exposure contributed 7.6 cents a year on average **on that attribution line**. On p. 115 keep the short industry basket, using the same weights as in the zero-average rule. Say the extra holdings neutralize Country and the included styles. The industry offsets remain.

### 6.2 · gap · §5.2.2, p. 115 — how many stocks the industry basket holds (1.8)

The new count is for styles. The 29 December 2017 AXUS4-SH `.fmp` has no industry column. Of its 14 published style columns, 13 have 3,142 nonzero weights and Liquidity has 3,141 at file precision. The file cannot establish “usually ranging in the thousands” for industries. Say that the hedge can extend well beyond the industry. If keeping the comparison, give the number of rows in the published style file or say “about 3,140.” Leave the typical industry count open pending industry weights.

### 6.3 · clarity · Figure 5.1, pp. 107–108 — which pairs enter the averages (1.3, 2.10)

Group 4 names three industries on each side. Their nine scaled AXUS4-MH correlations average 0.16237. The printed 0.15 is the mean of the 24 cells in the rectangle (0.15188). The rectangle also includes Building Products, Leisure Products, “Hotels, Restaurants & Leisure” and Specialty Retail. Introduce the names as examples from each side of the rectangle. Likewise, Group 2 uses Construction & Engineering through Machinery, only five of Group 1's seven industries on that axis. Say “five of these industries” for the 0.18.

### 6.4 · error · §5.2.1, p. 113 — a third sell-off in the extended window (1.4, 1.7)

Line 122 counts two bear markets through August 2020. From the close on 19 February 2020 to the close on 23 March the Country running sum fell another 41.01 percentage points. Mention the two prolonged bear markets and the sharp sell-off of 2020. Keep the 2007–09 comparison.

### 6.5 · clarity · Table 5.3, p. 114 — issuer codes and Toronto tickers (1.6, 2.2, 3.2)

The caption dates the sector grouping to 2019 and specifies Toronto, but the heading “Ticker” mixes an explicit share class (BBD.B) with issuer codes such as ATD and RCI that leave the class open. The source comment at line 152 leaves the intended identities of MGI, L and BBD unconfirmed. Call the first column illustrative company codes or give a common listing date and the actual share-class tickers. Confirm the three issuer choices with the author.

### 6.6 · error · §5.2.3, p. 117 — what zero means on a risk report (1.14, 2.20)

Line 204 turns a **benchmark loading** into a rule for every portfolio. Undoing the centering gives raw dollar beta equal to the center times net market value plus the scale times dollar Market Sensitivity. At zero Market Sensitivity a dollar-neutral book has zero raw dollar beta under this transformation. A fully invested dollar has the center. Neither fixes the model's predicted beta. State the two cases in place of the repeated z-score lesson.

The normal percentiles also require centering and scaling the same population whose ranks are quoted. The capitalization-weighted average need not be the average stock. On 29 December 2017 the simple mean of the 3,142 standardized Market Sensitivity loadings was +0.255. Refer back to Chapter 4's equal-weight illustration for the percentiles.

### 6.7 · gap · Example 5.1, p. 118 — which positions the January 2 numbers describe (2.11)

The printed values match the **closing** 2 January 2018 SH files, created on 3 January. Chapter 3's −\$1.72M is an opening exposure. The 29 December files available before the trade give KO and BAC Market Sensitivity loadings of −1.2254 and +1.0279, predicted betas of 0.1940 and 1.6401, and pair exposures of **−\$2.25M and −\$1.45M**. Subtracting fitted factors and the reported specific return from each stock's 2 January total return leaves the same 0.00668% cash return only with those opening loadings. Use those numbers throughout the box, or explicitly label the current numbers as a closing snapshot for the following day.

### 6.8 · error · §5.2.3 and Example 5.2, pp. 119–120 — equal dollars still earn alpha (1.11, 2.5)

“You do not capture that alpha” contradicts the example. The equal-dollar spread earns −4% in expectation, with beta −1 and a 6% expected market premium. Its CAPM alpha is −4% − (−1 × 6%) = **+2%**. [Frazzini and Pedersen, Appendix B, Table B9](https://people.stern.nyu.edu/lpederse/papers/BettingAgainstBeta.pdf#page=74) likewise report a positive monthly CAPM alpha of 0.51% for equal dollars alongside a mean excess return of 0.03%. Say that the spread has positive alpha but retains a short market position that can more than offset it.

### 6.9 · error · §5.2.3, pp. 122–123 — which hedges acquire positive beta (2.12, 3.6)

Compression can raise a book's beta without making it positive. With equal dollars long beta 0.5 and short beta 1.5, moving both halfway to one changes net beta from −1 to −0.5. Use the initially beta-neutral trade in Example 5.2. With two dollars long and two thirds of a dollar short, its new dollar beta is 2 × 0.75 − (2/3) × 1.25 = +0.67 dollars, rounded. If the short is the market itself, its underlying beta stays at one. Chapter 3's BAC beta rose from 1.21 to 1.36, away from one, so describe the \$3.35M there as hedge drift with compression on the KO leg only.

### 6.10 · gap · §§5.2.4, 5.3.4 and 5.5.1, pp. 124, 134–135 and 148 — raw descriptors and published loadings (1.15, 2.14, 2.16)

The AXUS4 Style Factor Handbook draft (§§1.3–1.4, 1.6, 1.8) uses a square root of a tapered 60-day average for SH Volatility, then removes Market Sensitivity under the model's convention. Ordinary correlation of the published loadings across the 3,142 stocks above was −0.071, so “uncorrelated across stocks” is too exact. SH Liquidity takes the log of 21-day average dollar volume over 20-day average capitalization. Size takes the log of average issuer capitalization over 20 days. The 250/20 momentum formula is a shorthand, with tapering also specified in the handbook. Label these as approximate raw inputs, mention the taper and the volatility transformation, and distinguish them from the standardized loadings.

### 6.11 · gap · §§5.2.3–5.2.4 and 5.3, pp. 120, 127 and 135 — a factor mean and a manager's PnL (1.11, 1.43, 3.7)

Lines 245 and 282 infer that a manager with positive exposure incurred a loss from the historical average. Consider the two Volatility moves in Table 5.7, −12.54% and +12.34%. At a constant \$1M exposure the two contributions add to −\$2,000. With \$1M in the first episode and \$2M in the second they add to **+\$121,400**, although both exposures are positive. This is an illustration of the arithmetic using the two shocks as separate periods. Qualify the historical loss as applying to a **constant** positive exposure. For any actual book add daily contributions as in Chapter 4.

Line 373 describes the valuation moves as slow. Example 5.4 shows Profitability losing 1.59 points in four days against annual volatility of 2.18%. Keep the long swings and acknowledge the short ones.

### 6.12 · gap · §5.3.1, p. 129 — the provider claim survives without its name (1.37)

Line 308 records that a specific use of Sales-to-Price and Cash-Flow-to-Price could not be verified. Line 309 still asserts “The first two are used in some commercial models.” The nearby Lakonishok, Shleifer and Vishny study uses a different cash-flow definition, and Chapter 4 gives a possible loading. Neither identifies a commercial implementation. Introduce these as alternative ratios or give a verified model and vintage.

### 6.13 · error · §5.3.1 and Insight 5.3, pp. 132–133 and 135 — the omitted payout assumption (1.41–1.42, 2.16)

The explanation for a low cash-flow multiple assumes the **same payout ratio** across companies. A constant payout for each company need not be the same across them. At a 6.6% required return and 4.6% growth, the multiple of next year's cash flow is 25 at 50% payout and 12.5 at 25% payout. Start the insight with “For the same payout ratio, a low multiple of next year's cash flow …” Book-to-price alone does not identify either input. At line 341, higher forecast growth lowers the cash-flow yield under the stated assumptions. It need not make the stock a glamour stock. Raising the second company’s growth from 3.6% to 4.1% would still leave its yield at 5%, above the first company’s 4%.

### 6.14 · gap · §§5.3.2–5.3.3, pp. 133–134 — what Profitability and Growth explain (2.16, 2.18)

The Gordon comparison holds price fixed and varies cash flow. It does not show why stocks with high profits **per dollar of assets** earn more. Doubling firm size doubles cash flow at unchanged profitability. The promised comparison with rallies in volatile stocks is missing. In the two rebound windows on p. 124, SH Profitability actually gained 1.24 and 0.86 points while Volatility gained 12.34 and 10.13. Give these as counterexamples to treating a profitable company and a short Volatility position as interchangeable. Separate the historical premium from hypotheses about its cause.

Line 358 calls measured Growth “the other variable in Gordon's formula.” The model blends standardized earnings and sales trends. Gordon requires future sustainable growth in distributions. Explain that a high historical score need not imply distant cash flows. If it does signal higher future growth, at fixed payout the same increase in required return has a larger proportional price effect when the gap between return and growth is smaller.

### 6.15 · error · §5.4, p. 136 — signed overlap (2.13)

Bruno, Chincarini and Ohara's measure is the average signed similarity of pairs of portfolios. Opposite portfolios score −1. Zero can result from positive and negative pairs canceling. With the regular covariance estimates, Table 3, scenario 2, gives 0.91–0.92 for fully invested long-only portfolios and approximately zero **on average** for the dollar-neutral portfolios. Give the signed range for a pair and identify the experiment. Zero does not rule out shared positions.

### 6.16 · error · Table 5.2 and Figure 5.11, pp. 110, 112, 139, 144 and 146 — three calendars (1.4, 1.18, 2.3, 2.10, 2.13)

The proxy rows use 3,395 observations in `figures/CIG_revised.csv`. Only 3,276 match SH trading dates. The counts 19/33 for Short Interest and 21/15 for holdings use 63 **file observations**, including holidays. Restrict the window to trading sessions, as for the correlations on p. 144, and the counts are 16/31 and 17/14. The plots have another problem. I reproduced all 2,547 Q–Q ordinates in each panel using 4, 5 and 8 January 2007 twice, including a return going backward from January 8 to January 4.

Describe Table 5.2's proxy calculation as 63 observations and 252 observations per annualized year if retaining its numbers. Limit Figure 5.2’s “other time series” convention to the SH plots. Both proxy charts subtract drift and span 2007–2020. Short Interest uses percent and holdings use decimals. Keep the common-trading-day description for the correlations. For the plots, deduplicate **levels** before calculating changes. Using the supplied weekdays through 2016 then gives 2,544 points starting 3 April 2007. Call −6.4 the minimum for holdings. If the graphics cannot be regenerated, replace the content of Figure 5.11 with the comparison in 6.32 and retain its label.

### 6.17 · gap · §§5.4.1–5.4.3, pp. 138–145 — what the proxies identify (1.21, 1.23, 1.24, 2.13)

The source comments say the sign of `sint` is inferred and the fund screen, benchmark and controls of `hfnd` are unknown. The text still presents the long-short orientation and the screen as established. Line 455 calls short interest the positions of informed investors, although line 440 includes hedgers and market makers. Neither the aggregate nor the correlations of +0.18 and −0.22 with momentum identify managers' holdings. Even with the assumed signs, the +3.30% and −0.85% in Example 5.4 are relative moves. Both baskets could have risen.

State the assumed directions and illustrative fund selection in the footnote requested in 1.23. Describe the proxies as outperforming or underperforming their comparison baskets under those assumptions. The joint moves are consistent with an unwind. They cannot establish absolute returns, overlap of owners or forced trades. Similarly, Table 5.4’s returns row should say it sees residual co-movement. Common trading is one possible cause.

### 6.18 · clarity · §5.4.1, p. 140 — the benchmark behind “outperformed” (1.20)

Boehmer et al.'s 1.4% and 0.5% a month are **four-factor alphas** on the least-shorted portfolios. For example, their equal-weight raw return was 2.1%. The most-shorted portfolios' corresponding alphas were −1.2% and −0.9%. Identify the adjustment and weights. Otherwise the reader can take these for returns comparable to the plotted proxy.

### 6.19 · error · §5.4.2 and Table 5.4, pp. 140–144 — filing threshold, dates and options (1.22, 2.13)

The corrected footnote says “at least” while the sentence it qualifies still excludes a manager with exactly \$100M. June 30 to November 14 is 137 days, but that is the example for a manager who **waits until the deadline**. Earlier filings become available earlier. The new table lists all derivatives as invisible even though [Form 13F, General Instruction 1 and Special Instruction 10](https://www.sec.gov/files/form13f.pdf) includes reportable purchased puts and calls.

Keep the technical test in the footnote as ruled. Use “managers meeting the \$100M reporting threshold” in the text, condition the example on filing at the deadline, and limit the table's blind spot to unreported derivatives and short positions.

### 6.20 · error · §5.4.2, pp. 142–143 — ten years after 2009 (1.18, 2.13)

The uncentered holdings returns sum to **4.99966 points** in 2010–2019. The quoted 4.9 comes from 4.93123 through 13 January 2020. Use 5.0 points for the ten calendar years or specify the longer window. A falling centered line identifies below-average performance. The uncentered series actually lost 1.38 points in 2018. Say “need not mean a loss” and attribute the gain for the whole decade to the uncentered series.

### 6.21 · error · Example 5.4 and Figure 5.15, pp. 145 and 161 — the August unwind (2.9, 2.13, 2.23)

The displayed \$1.26M + \$0.48M adds to \$1.74M. Keep the intermediate losses at \$1.255M and \$0.477M, giving \$1.732M, about \$1.73M. The diagram calls the market flat while Table 5.7 immediately below reports Country +1.43%. Use “Country rose 1.4%” in the diagram.

### 6.22 · clarity · §5.1, Example 5.5 and §5.6, pp. 109, 150 and 160 — two correlation conventions (2.10, 2.14)

Table 5.1 divides by prior volatility. The annual correlations use raw daily returns. For 2009 the difference is −0.17 scaled versus −0.32 raw, and for 2003 even the sign changes (+0.02 versus −0.03). Over the same 5,636 dates the correlations are +0.02 scaled and −0.08 raw. Label the annual figures as unscaled at first use and in the box. The 0.46 across “22 years” uses only 164 sessions of 2020 through 25 August. Say so for both the beta and Value comparisons, or use complete years and recalculate both. For beta, 1999–2019 gives 0.57.

### 6.23 · error · Examples 5.5–5.6, Insights 5.5 and 5.7 and §5.6, pp. 150–163 — a sort, a factor portfolio and a correlation (1.31, 2.9, 2.14)

Lines 586, 604, 619, 639, 696 and 772 move between three different claims. A simple winners-minus-losers portfolio can be short high-beta stocks. The model estimates Momentum **controlling for** Market Sensitivity. The returns of the two factors can move together even when the portfolio replicating one has zero loading on the other. A correlation of −0.48 over 2016 cannot identify positions at the start of 2016.

Here is a direct comparison. Rank the 3,142 stocks in the AXUS4-SH estimation universe on 29 December 2017 by Medium-Term Momentum. Average Market Sensitivity is +0.347 for the 314 highest scores and +0.760 for the 314 lowest. A dollar long the first group and short a dollar of the second, equally weighted, gives **−0.413**. On the same date, multiplying published momentum weights by published loadings gives **−0.0018** in Market Sensitivity and **+0.998** in Momentum. Among the longs are 529 stocks with negative momentum scores, including Chevron (score −0.381, weight +0.001103).

Keep the rotating exposures for the simple sort. Describe the model evidence as changing **return correlations**. For an opening observation in the 2016 example, the same sort on 31 December 2015 gives −0.829 (317 stocks on each side). Drop “therefore held short” and attribute the observed 2009 leg returns specifically to Daniel and Moskowitz's portfolios.

### 6.24 · gap · §5.5.1, p. 149 — which horizon is strongest (1.28, 2.8, 3.10)

Line 585 turns a finding about first-order **autocorrelation** into a ranking of strategy returns. Wiest's review also reports mean monthly returns of 0.62% for the one-month industry sort and 0.80% for a twelve-month sort skipping the most recent month. The claim that skipping a month removes the effect needs the particular test.

Say that one-month industry returns can persist while individual stocks reverse within industries. Limit the skip result to the six-month formation and six-month holding test reviewed by Jegadeesh and Titman. Line 583 also misses the Value connection requested in 2.8. At unchanged positive book equity, a lower price raises book-to-price, so some long-term losers also become Value stocks.

### 6.25 · error · §5.5.1, p. 154 — conditional market betas (2.14)

The paper's prose gives the quoted −1.8. Its regression coefficients do not add to it. In [Daniel and Moskowitz, Tables 3 and 4A](https://spinup-000d1a-wp-offload-media.s3.amazonaws.com/faculty/wp-content/uploads/sites/3/2019/09/Mom_crashes_JFE_final.pdf#page=9), Table 3 column 3 gives −0.032 − 0.661 = **−0.693** after a bear market in a down month. In an up month add −0.815 to get **−1.508**. Column 4 gives −0.742 and −1.469. Use about −0.7 and −1.5, naming the column. Table 2 shows a negative preceding two-year market return in **14 of 15** cases and a contemporaneous rise in **all 15**. Separate those counts.

### 6.26 · error · §5.5.1, p. 155 — a one-percent rise in asset value (1.33)

At the footnote's zero rate, one year, strike 100 and volatility 30%, repricing the call as assets rise from 80 to 80.8 takes equity from 3.534390 to 3.759919. The gain is **6.381%**, which rounds to **6.4%**. The local elasticity of 6.254 gives 6.3% as a first-order approximation. Use 6.4% for the stated finite move, consistent with the 3.7% at 120.

### 6.27 · error · §5.5.2, Example 5.8 and Insight 5.6, pp. 156 and 159 — the sign of short-term momentum (2.15)

Lines 643, 665 and 669 equate a positive **portfolio exposure** with owning stocks that went up. The score is relative to the model universe. On 23 March 2020 Microsoft had lost **20.43%** over the last 20 sessions yet its published AXUS4-SH Short-Term Momentum loading was **+0.488**. A short position in a relative loser can also contribute positive exposure.

Describe a tilt toward recent relative winners or losers, accounting for both sides. In “Two dips” assume that the model gives both names the same negative score. A flat industry alone does not supply that assumption. Describe the academic reversal trade as taking the opposite direction. Its weights and controls can differ.

### 6.28 · error · §5.5.2, p. 158 — what the news adjustment adds (2.15)

Line 659 credits the comparison of 1.57% with 0.67% to removing earnings news. Da, Liu and Schaumburg, Table 2, panels A–C, give three monthly spreads. The raw sort earned 0.67%. Comparing stocks within industries raised it to 1.20%. Within industries, subtracting estimated expected return and forecast-based cash-flow news raised it to 1.57%. The steps add **0.53** and **0.37** percentage points. Present them in that order. The residual can contain things other than selling pressure.

### 6.29 · gap · §5.6, Tables 5.6–5.7 and Insight 5.7, pp. 159–163 — attribution over several days (2.9)

Table 5.6 gets −\$2.99M by multiplying one vector of exposures by sums of 16 daily returns. An attribution uses each day's opening exposures. Holding those exposures constant makes the calculation valid, but that assumption first appears in the later discussion of replays. If the book lost its Momentum exposure after day one, only day one's Momentum return would count. Unlisted exposures and the individual stocks are unspecified.

State before Table 5.6 that the six dollar exposures are held fixed each day and the others are assumed zero, or label the total as the contribution from these six lines. On p. 162 limit the sign and size to that contribution. With the stock holdings unspecified one cannot say the specific PnL was large. On pp. 109 and 163 present “one bet” as a hypothesis to investigate. Even Country, Market Sensitivity and Volatility had mixed signs on 1,668 of 5,636 days.

### 6.30 · error · §5.1 and Figures 5.11 and 5.13, pp. 111, 146 and 151–152 — tail counts and the reference distribution (2.10, 1.29)

Positive excess kurtosis alone cannot establish more days beyond three standard deviations. For example, put 80% of the probability at zero and 10% each at plus and minus the square root of five. The variance is one, excess kurtosis is two and there are no such days. Use the actual tail counts for the frequency claim.

The seven or eight days per side in 5,636 observations come from using a **standard normal reference for the scaled observations**. Even for independent, identically distributed zero-mean normal returns, dividing by the preceding 63 days' sample standard deviation gives a Student t distribution with 62 degrees of freedom. That gives about 11 per side, and about five for the 2,706 observations in Figure 5.13. Keep the simple normal yardstick, label it explicitly, and say that scaled observations following that reference would lie *near* the line. The 21 observed losses beyond that threshold still stand out.

### 6.31 · gap · Chapter length and repeated explanations, pp. 105–163 (brief, 2.18, 2.20–2.21)

The chapter takes 59 printed pages against the requested 30–40. The z-score display is gone, but line 204 still spends most of a page reteaching the calculation, including three normal percentiles. Item 2.20 asked for a one- or two-sentence reminder. Lines 254, 451 and 455 combine several mechanisms or types of evidence in single paragraphs of over 400 source words apiece including footnotes.

Refer back to Chapter 4 and give the two exposure cases in 6.6. Separate the explanations of beta and short interest by mechanism, using the three explanations introduced on p. 106. For Size and Liquidity, say where the evidence supports only an association. Consolidate repeated figure explanations and use the space on chart pages before cutting material. The author needs to decide how much of the expansion to retain if that still exceeds 40 pages.

### 6.32 · gap · Figures 5.6 and 5.11, pp. 128 and 146 — the requested comparison (2.3, 2.23)

The four 65 mm valuation plots still have tiny tick labels and different vertical scales. The new proxy plots use different vertical scales and appear 36 pages after Table 5.2. They omit the requested comparison with Momentum and Volatility. Enlarge or relabel the valuation panels and flag the different scales in the caption.

One compact replacement for the flawed plots in 6.16 uses the existing data on the same **3,213 trading days**, 11 April 2007 to 13 January 2020. Put paired bars beside Table 5.2 for days below −3 and above +3 times prior 63-session volatility. The counts are **24/7** for SH Medium-Term Momentum, **16/31** for Short Interest and **30/11** for SH Volatility. State the common window so the counts can be reconciled to the longer samples.

## Build and references

### 6.33 · gap · Chapter 5 citations, pp. 120–158 — 14 unresolved keys (1.17, 1.44 and new citations)

`latexmk -pdfxe APC_2nd.tex` exited 0 with the targets already up to date. The existing log contains **18 undefined citation warnings** for this chapter. They survive in the PDF, for example “? look inside the reversal” on p. 158. The unresolved keys are `ang2006a`, `bali2008`, `bali2015`, `baltas2019`, `blitz2014a`, `cohen2007`, `da2014a`, `ehsani2017`, `engelberg2018a`, `goyal2015`, `khandani2007`, `novymarx2015`, `paleologo2025` and `zhang2005a`.

The shared bibliography's owner needs to review and add the fourteen records supplied in the changelog, then rebuild and check the rendered citations. The source comment above line 376 still lacks the section of *The Elements of Quantitative Investing* supporting the one- or two-day claim. Add the pinpoint there. For the owner’s question about `novymarx2015`, [NBER Working Paper 20984](https://www.nber.org/papers/w20984) gives 2015.

### 6.34 · error · Source identifications, pp. 126, 129–130, 136 and 140–141 (1.44, 2.13)

Page 129 calls the study a 1992 paper but prints 1993b. Chen and Zhang print as 1988 and Beveratos et al. as 2014. Have the owner correct the years in `fama1993`, `chen1988` and `beveratos2014` to 1992, 1998 and 2017 respectively. The changelog’s corrections to `petkova2006`, `asness2013`, `cowles1937` and `ruenzi2018` are also still pending. Remove `sec13f` from that list. Its live record already uses a supported type and dates the cited form to 2023.

Page 136 also credits “S. Bruno and Ohara”. The comma in `chincarini2018a` makes BibTeX read the first two authors as one. Give the owner the author field `Salvatore Bruno and Ludwig B. Chincarini and Frank Ohara`, as on the paper's title page.

### 6.35 · clarity · Table 5.4 and box placement, pp. 105–158 — build warnings

The Chapter 5 portion of `APC_2nd.log` contains 12 underfull horizontal boxes at lines 500, 502 and 504, in addition to the 11 underfull vertical boxes listed in the changelog. Page 144 shows stretched spacing in the narrow columns, particularly “Stock lending”. Use ragged-right paragraph cells or shorter labels. Recheck page breaks around the example boxes after tightening and after the citations resolve.

VERDICT: fix-first
The exposure interpretations, proxy calendars and attribution assumptions can change how a reader diagnoses a loss. The shared references also need attention before the chapter is ready.
