# Turn 9 · Understand Factors · Verification of understandfactors-v3

### 9.1 · error · §5.6, pp. 157–158 — the loss on the book (6.29)

Line 691 starts with the six factor lines and ends with “the book still lost money.” The fixed exposures in line 669 determine a factor contribution of −\$2.990M. Chapter 4, equation (4.2), p. 73, also adds idiosyncratic PnL. With +\$3M from stock selection the same exposures give **+\$10,000** in excess PnL, using the printed numbers.

Say that the factors cost the book \$2.99M even as the market rose. Call the three lines the **three largest losses**. Value also lost \$116,000. Drop “They are one event” and keep the later invitation to check the single-bet hypothesis against the holdings.

### 9.2 · error · §5.5.2, p. 155 — a positive exposure today and a historical loss (6.11, 6.27)

The end of line 638 says that if your report shows positive Short-Term Momentum, “on average the factor has worked against you.” The qualification added for Beta and Volatility applies here too. On March 18 and 19, 2020 the factor returned +3.7805% and −7.5276%. A constant +\$1M exposure lost about \$37,500. Positive exposures of +\$3M and +\$1M on those same days gained about \$38,100.

Keep the description of the tilt. Say that a **constant** positive exposure would have cost money on average over the sample. For your own book, add the daily contributions.

### 9.3 · error · §5.5.2, p. 154 — the return and the score (6.27)

Line 638 equates the loading with the stock’s twenty-day return, then gives Microsoft a return of −20.4% and a loading of +0.49 on the same date. The source files give −20.428% and +0.4879. They measure different things.

Open with “The model starts with the stock’s return over the last 20 trading days, the month that Medium-Term Momentum leaves out.” Then explain the sign of the relative score as in §4.2, p. 69. This keeps the simplified description of the model.

### 9.4 · gap · §§5.5.1 and 5.6, pp. 148 and 157 — which stocks go into the tenths (6.23)

Lines 581 and 691 specify equal weights but leave “the stocks” undefined. Section 4.3.3, p. 84, distinguishes the estimation universe from the larger set that receives loadings. Sorting on the same AXUS4-SH Momentum scores gives the following Market Sensitivity exposures for a dollar on each side.

| Date | Stocks in estimation universe | Each side | Exposure | All stocks with scores | Exposure using all |
|---|---:|---:|---:|---:|---:|
| Dec. 31, 2015 | 3,177 | 317 | −\$0.83 | 8,888 | −\$0.26 |
| Dec. 29, 2017 | 3,142 | 314 | −\$0.41 | 8,950 | −\$0.07 |

Specify “the stocks in the model’s estimation universe” at first use and refer to the same sort in §5.6. The counts per side settle the rounding. The two printed exposures can stay.

### 9.5 · clarity · Example 5.5 and Insight 5.5, pp. 149 and 154 — what the sort guarantees (6.23)

“The momentum portfolio of the model has no Market Sensitivity exposure. A simple portfolio of winners and losers does.” The first portfolio targets zero. The AXUS4-SH weights for December 29, 2017 give −0.001755 / 0.997918 ≈ −0.002 per unit, as reported on p. 148. The second portfolio has no such constraint. Equal mean Market Sensitivity in its two tenths would give zero too.

Say that the model targets neutrality and that the simple sort **can** pick up a large exposure, as it did in the examples. Use “built to be neutral” in line 634 as well.

### 9.6 · gap · §5.5.2, p. 156 — what the news comparison establishes (6.28)

Line 655 groups expected return and cash-flow news together and says “The first part tends to continue.” [Da, Liu and Schaumburg, eq. (5) and Table 2](https://academicweb.nd.edu/~zda/Reversal.pdf) subtract both estimates. Panels B and C compare reversal sorts on the return and on the residual within industries. The increase from 1.20% to 1.57% does not test continuation of the sum they removed. The final definition, “what the forecasts do not explain,” leaves the expected return in the remainder.

Say that reversal was stronger after subtracting both the estimated expected return and the news inferred from forecast revisions. Keep the 0.37 percentage point increment and the qualification about selling pressure. Omit the claim about continuation of the combined component.

### 9.7 · error · Figures 5.8 and 5.10, pp. 138 and 142 — the plotted averages (6.16)

The new captions at lines 446 and 487 attribute the trading-day means to the two curves. `figures/factorplots.R`, lines 15–30, differences the levels and subtracts the mean over **3,395 observations**, including 119 nontrading dates. Every vertex of both PDF curves matches this calculation to within 0.011 typographic points. The daily means actually removed were −1.2268 and +0.4471 basis points. Table 5.2 uses **3,276 trading days** and means of −1.2714 and +0.4633 basis points. The effect is small but measurable. On November 23, 2011 the two Short Interest calculations give −12.560 and −12.514 percentage points.

Within the chapter, say that each curve subtracts its own 3,395-observation mean and identify −3.2% and +1.2% as the annualized figures in Table 5.2. If the author expands the file list to include the charts, regenerate `Short Interest_ts.pdf` and `13F_ts.pdf` from the trading-day levels, keeping January 8, 2007 as the base before taking returns. The comparison is reproducible with `t09-verify-codex-check.py`.

### 9.8 · clarity · §5.2.3, pp. 116 and 122 — portfolio beta and the direction of hedge drift (6.6, 6.9)

The betas in Example 5.2 illustrate both points. With equal long investments at 0.5 and 1.5 and a center of one, the portfolio’s raw beta per dollar is one. Neither holding has that beta. For the fully invested case in line 200 say “the portfolio’s raw beta equals the average the model subtracted.”

Line 260 says a book hedged with the market “acquires beta only if the betas of the longs rise.” Hedge \$1 of the 1.5-beta stock with \$1.50 short the market. If its beta falls to 1.25, the book acquires **−\$0.25** of dollar beta. Say that with a fixed index hedge the book acquires **positive** dollar beta if the weighted beta of the longs rises and negative dollar beta if it falls.

### 9.9 · gap · §5.4, p. 135 — how long dependence lasts (6.33)

[Wiley’s contents](https://www.wiley.com/en-us/The%2BElements%2Bof%2BQuantitative%2BInvesting-p-9781394265466) confirm §6.3.4, p. 124. The corresponding section in the April 17, 2025 manuscript, `EQI_wiley.pdf`, pp. 127–128, describes mild short-term autocorrelation and a covariance correction with a variable lag. It supplies neither the one- or two-day cutoff nor a trading result for fundamental investors.

Move the citation in line 375 next to the observation about mild dependence. Drop the cutoff unless the author can supply evidence for it. Phrase the practical conclusion as the author’s advice about relying on it. Narrow the source comment accordingly.

## Build and references

### 9.10 · gap · Chapter 5, pp. 120–156 — 14 unresolved citation keys (6.33)

`latexmk -pdfxe APC_2nd.tex` exited 0 and reported the 408-page output up to date. The chapter’s log contains 18 undefined-citation warnings. Page 156 still prints “? look inside the reversal”. The missing keys are `ang2006a`, `bali2008`, `bali2015`, `baltas2019`, `blitz2014a`, `cohen2007`, `da2014a`, `ehsani2017`, `engelberg2018a`, `goyal2015`, `khandani2007`, `novymarx2015`, `paleologo2025` and `zhang2005a`.

The owner of `../../bibliography.bib` needs to add the records from the changelog, using the Turn 8 entry for [Novy-Marx, Working Paper 20984](https://www.nber.org/papers/w20984). Rebuild and check the rendered author names and page breaks.

### 9.11 · error · Chapter 5, pp. 125, 128–129 and 135 — incorrect bibliographic records (6.34)

The PDF still credits “S. Bruno and Ohara” on p. 135. The comma in `chincarini2018a` combines two authors. Use `Salvatore Bruno and Ludwig B. Chincarini and Frank Ohara` as on the [paper](https://www.sciencedirect.com/science/article/pii/S0927539818300161). Page 128 still describes a 1992 study and cites 1993b in the same sentence.

Have the owner apply the eight corrections listed in Turn 8. The three years are 1992 for [`fama1993`](https://doi.org/10.1111/j.1540-6261.1992.tb04398.x), 1998 for [`chen1988`](https://doi.org/10.1086/209755) and 2017 for [`beveratos2014`](https://doi.org/10.3905/jpm.2017.44.1.091). The remaining fixes are Ralitsa Petkova for `petkova2006`, volume 68 for `asness2013`, pp. 280–294 for `cowles1937` and *Economics Letters* for `ruenzi2018`.

### 9.12 · gap · Removed figures — two labels disappeared (6.16, 6.31)

The rulings delete the figures. The diff also removes `\label{fig:crowding_qq}` and `\label{fig:factorregimes}`. No current book reference uses either, but `AGENTS.md` protects every label. Keep the figures out. Retain the old labels as documented aliases next to `tab:factorstatistics` and `tab:synthesisscenarios` respectively, or have the author explicitly retire the two names.

### 9.13 · clarity · §5.7, pp. 160–161 — heading separated from its box (6.31, 6.35)

Page 160 has Procedure 5.1, the heading “5.7 Takeaway Messages” and nearly half a blank page. The entire box sits on p. 161. After resolving the citations, try `\clearpage` before line 738 to flush the procedure and keep the heading with the box. Check the result before retaining the break.

The log also has 15 underfull vertical boxes on pp. 105, 112, 114, 116, 118, 119, 121, 122, 128, 143, 144, 149, 150, 151 and 153. Recheck the large gaps below the figures on pp. 112 and 122 and between the list items on p. 118 after reflow.

VERDICT: fix-first
The attribution still infers a portfolio loss from the factor lines alone, and the two proxy charts use a different calendar from their captions. The unresolved citations also need the bibliography owner’s attention.
