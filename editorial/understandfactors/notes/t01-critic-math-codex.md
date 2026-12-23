# Understand Factors — mathematical review, turn 1

I checked `chapter_factoradvanced_wiley.tex` at `understandfactors-v0` against the book, the shared bibliography and the factor, momentum and crowding papers in the brief. Page numbers refer to the rebuilt book. Source lines count CR, LF and CRLF as line endings, including the commented table input. The findings below are proposals.

I ran `python3 -B editorial/understandfactors/notes/t01-critic-math-codex-check.py --full-mh` from the book root. The script reads the data in place. It checks the printed tables, compares recomputed coordinates with the vector graphics, and reports the arithmetic, including the counterexamples. The local AXUS4 Style Factor Handbook (`../../../Axioma AXUS4/AxiomaUS4StyleHandbook.pdf`) is a draft. I use it to check this vintage of the model. All 33 keys cited in the chapter exist in the bibliography. I identify the relevant papers by their existing keys or by title in the brief's summaries.

### 1.1 · error · Opening, p. 105 — means, trends and factor risk

The first inference equates a trend with a nonzero expectation and assigns one to every factor. Independent daily returns with a positive mean have no serial predictability around that mean. A zero-mean industry shock can still explain a large share of today's P&L. Chapter 4 separates the two jobs, as does the opening of the summary of `fama1993a`. Say some factors have earned premia. Reserve trend or continuation for dependence on past performance, and distinguish a realized factor return from its expected premium.

### 1.2 · error · Figure 5.1, pp. 105–107 — sample and transformation

I matched all 227,058 observations in `factorreturns.csv` to the 2,769 daily AXUS4-MH (medium-horizon) files. For each factor, divide today's return by its sample standard deviation over the **preceding** 63 sessions, then correlate the resulting series. This leaves 2,706 dates from 4 April 2007 through 29 December 2017. All 82 × 82 cells match the PDF colors to the displayed two decimals. Raw 2008–17 correlations disagree in 5,856 cells. Correct the caption to give the scale, variant and dates. The 82 series are consistent with Chapter 4's range of 50–100 for a single-country model. They differ from the short-horizon panel used for the long time series.

### 1.3 · error · Opening, lines 19–32 and §5.4 — membership versus style

Groups 1–4 contain industries, including banks, autos and chemicals. Chapter 4, §4.2 distinguishes membership indicators from continuous style characteristics. The market intercept is also a membership loading. Call these numbered regions **correlations between groups**, identifying Market Sensitivity and Volatility as the two styles in the market block. Keep Short Interest and AMH identified as additional proxies. Neither occurs in this 82-factor matrix.

The signs check out. Means over rectangles 1–6 are +0.249, +0.181, +0.169, +0.152, −0.216 and −0.340. Within financials, health care and retail/leisure the corresponding off-diagonal means are 0.44, 0.34 and 0.36. The market trio averages 0.79 across its three pairs (0.69, 0.84, 0.84). Specify a cluster average if retaining “highest”. The largest individual pair is Electric Utilities with Multi-Utilities at 0.91. The supply-chain explanation is an interpretation of association.

### 1.4 · error · Figures 5.2, 5.3, 5.5, 5.9 and 5.11 — dates and cumulative units

`figures/factorplots.R` converts percentages to decimals and adds each day's return. With `../../factordata/factor_returns_YYYY.csv` I reproduce all 5,699 points on each of eight curves, **2 January 1998 to 25 August 2020**. The endpoints are 1.7235 for Country, −0.7229 for Beta, −1.3983 for Volatility, 0.6432 for Momentum and, in panel order, 0.4634, 1.1284, 0.1067 and −0.1062 for Figure 5.11. All 82 CSV columns match the AXUS4-SH (short-horizon) files on four cross-check dates. Figures 5.2 and 5.5 say 2007–17. That window gives 0.990 and −0.639.

Correct those two dates, give the window for the quartet and label all these curves as running sums of daily factor returns in decimal units. Figures 5.3 and 5.9 already have the right years. Chapter 4 distinguishes $\sum_t r_t$ from $\prod_t(1+r_t)-1$. The Volatility endpoint below −1 is possible on the additive scale.

### 1.5 · clarity · §5.1.1, p. 108 — dollar neutrality

The display follows from Chapter 4. For $n$ positions with signed net market values $\mathrm{NMV}_i$ and Country loadings of one, dollar exposure is $\sum_i 1\,\mathrm{NMV}_i=\sum_i\mathrm{NMV}_i$. Setting this to zero gives dollar neutrality. Use “unit loading” for a stock and “exposure” for that dollar sum throughout, including §5.1.3. The equivalence needs the single all-ones column. Long two million dollars in one country and short two million in another gives zero net dollars and two nonzero country exposures.

### 1.6 · error · Table 5.1, p. 109 — incompatible memberships

All 108 flags match the commented input by ticker. All 18 country sums equal one. The four sector columns total 21 memberships because ATD, L and WMT each have both Financials and Consumer. This contradicts the stated partition. If those three denote retailers, set Financials to zero for them. Retain exactly one unit sector flag per row under this convention.

The table lacks issuer identifiers, exchanges, a classification date and a mapping to the four broad sectors. For Ford and Walmart, the Canadian flags are wrong. The 27 November 2019 US identifier file also maps MGI to MoneyGram, and BBD and L have plausible meanings on different exchanges. Specify the intended issuer and classification for each, correcting the flags, or identify the data as fictional and use unambiguous fictitious names. The transcription checks. I could not recover the original company mapping.

### 1.7 · error · §5.1.1, p. 109 — a positive daily average

Averaging does not imply positivity. Even the plotted Country series has 2,654 negative days. An intercept equals the equal-weight average in the centered, equal-weight case. Chapter 4's ten-stock example moves from 0.55% to 0.62% with changed regression weights. Here the AXUS4 handbook, p. 1, describes a constrained excess-return regression giving roughly the capitalization-weighted estimation-universe return. Present a positive expected market premium as an assumption or long-run estimate. Drop the inference from that day's average.

### 1.8 · error · §5.1.2 and Insight 5.1, pp. 109–110 — industry portfolio exposures

The first impossible step is unit exposure to one industry combined with zero exposure to every other factor. For a partition the country column is the sum of the industry columns. Those industry targets force a Country exposure of one. In Chapter 4's two-industry example with the zero-sum constraint, Banks earns $(0.70\%-0.40\%)/2=0.15\%$. The replicating spread has industry exposures $+1/2,-1/2$ and zero Country exposure. More generally, under a weighted-zero industry convention subtract the weighted industry basket from the target industry. State the constraint, then describe neutrality to the **included** styles. Positive returns for every ETF constituent need not imply positive relative momentum.

The four GICS levels are correct. Industry detail and breadth depend on the model. The brief's *U.S. Trading Model (USTM)* describes 54 industries and fractional membership in up to five. Limit the partition to this example. The claim that a typical industry portfolio holds thousands of names needs actual nonzero holdings counts. A large estimation universe alone cannot establish that count.

### 1.9 · gap · §5.1.3, p. 111 — which beta is estimated

Change “first chapter” to Chapter 3, which introduces historical market beta. Chapter 4 distinguishes the characteristic, the portfolio's predicted beta and the daily cross-sectional factor return. Figure 5.3 plots the last of these. `roll1977` motivates the proxy issue. It supplies no S&P 500 versus Russell 3000 tolerance test. Treat their similarity as an approximation dependent on stock, window and proxy, or supply the comparison.

Label the exponential illustration separately from the plotted model. The AXUS4 handbook §1.2 specifies daily regressions with an intercept, one year for MH and six months for SH, trapezoidal weights tapering **both** ends over 21 and 10 observations respectively, and a one-period Scholes–Williams adjustment. An exponential mean age of four to twelve months is neither a sample length nor a documented rule for these series.

### 1.10 · error · §5.1.3, footnote on p. 111 — 80 trading days

The first wrong step is treating an unnormalized moment as an average. For a decay $0<w<1$, differentiating the geometric sum gives $\sum_{t\ge1}t w^t=w/(1-w)^2$. At $w=80/81$ that is **6,480**. If yesterday is age one, division by $\sum_{t\ge1}w^t$ gives 81.

Keep $80/81$ by defining $t=0$ for yesterday. Relative weights are $w^t$ and weights summing to one are $(1-w)w^t$. Mean age is $w/(1-w)=80$ sessions, about four trading months. If yesterday is age one, the normalized weights are $(1-w)w^{t-1}$ and 80 requires $79/80$. The opening sequence $1,1/2,1/4$ works as a separate illustration with $w=1/2$.

### 1.11 · error · §5.1.3, pp. 111–113 — dollar-neutral spread and betting against beta

CAPM gives a high-minus-low expected spread of the beta difference times the expected excess market return for equal dollars. The first unsupported reversal is identifying the opposite dollar spread with the positive return in [Frazzini and Pedersen](https://www.aqr.com/insights/research/journal-article/betting-against-beta) (`frazzini2014`). For low and high legs with positive estimated betas, their financed BAB return is $r_L^e/\beta_L-r_H^e/\beta_H$, where $r^e$ is return over cash. Each side has market beta one.

For example, betas 0.5 and 1.5 and expected excess returns 4% and 8% give **−4%** on equal-dollar low minus high and **+2.67%** on BAB. A negative high-beta CAPM alpha can coexist with a positive raw return. Distinguish both spreads from the conditional Market Sensitivity coefficient. In Figure 5.3 its annualized arithmetic mean is −3.20%, with positive sums in 8 of 22 complete calendar years. Report the observed sign and qualify the expected P&L claim. No universal negative premium follows.

### 1.12 · gap · §5.1.3, Figure 5.4 — what compressed

All 752 plot coordinates decode to dates from 9 January 2007 to 31 December 2009. The dashed dates are correct. The interquartile range fell from about 0.694 on 2 September 2008 to 0.545 on 20 October, then recovered to 0.674 on 31 December. Describe the 21% fall **to the trough** and the recovery. Net compression across the interval was about 3%.

I could not independently reproduce the constituent calculation. Using IWV holdings and the AXUS4-MH historical beta field gives 0.630, 0.505 and 0.630 on those dates, with incomplete matches. Those proxy differences are inconclusive about the original Russell sample. Identify the point-in-time membership, index, lookback, weighting, missing-data and smoothing rules. The `frazzini2014` summary, Proposition 4 and Table 10, supports conditional compression under funding stress with other dispersion measures. It does not supply this series.

### 1.13 · error · §§5.1.3–5.1.4 — interpreting a sell-off

The univariate formula is correct for the same observations, weights, intercept and total-return convention with positive volatilities. Divide covariance by market variance to get correlation times the volatility ratio. Equal correlations imply proportionality to total volatility. Even if every correlation is one, stocks returning $r_M$ and $2r_M$ have betas 1 and 2. A narrower spread alone cannot locate the center at one.

Distinguish beta dispersion, changes in correlations and the sign of the style return. In the plotted sample Market Sensitivity rose on 415 down-market days and fell on 647 up-market days. Market direction is only a proxy for sentiment. Make the risk-on/off interpretation conditional. The identity alone cannot determine the sign of the style return.

### 1.14 · error · §5.1.3, pp. 113–114 — benchmark after z-scoring

The display is correct for a nonconstant characteristic. For benchmark weights $a_i$ summing to one, centering at $c$ and dividing by $s>0$ gives benchmark loading $(\sum_i a_i\beta_i-c)/s$. The first invalid step sets it to zero for any benchmark. Betas 0.8 and 1.8 with weights 80% and 20% give raw beta one, a simple mean of 1.3 and a standardized benchmark loading of −0.42 using Chapter 4's sample standard deviation. Use the benchmark's own weighted center to get zero. AXUS4 uses a cap-weighted center and an equal-weight scale. Specify which distribution is standardized. For a standard normal the printed upper tails at 1, 2, 3 check to rounding (15.87%, 2.28%, 0.135%).

### 1.15 · error · §5.1.4, pp. 114–116 — which volatility, which return

The beta identity uses total volatility. Idiosyncratic volatility is a different statistic. The AXUS4 handbook §1.8 describes the square root of an average of absolute returns divided by each day's cross-sectional volatility, over 125 days for MH or 60 for SH, with tapered ends and the loading orthogonalized to Market Sensitivity. This still permits correlated **returns** (0.82 over the SH sample).

“Robust to definitions” goes too far. In the brief's *Idiosyncratic Volatility and the Cross Section of Expected Returns* (Bali and Cakici, opening comparison), changing weights inside the same groups moves high minus low from negative to near zero. For the actual plotted Volatility series, the annualized mean is −6.18% and annualized standard deviation 5.47%. Give the direction, definition and sample. A profitable reverse spread after unspecified controls and costs requires a separate test.

### 1.16 · error · §5.1.4, lines 171–178 — earnings yield and defensive returns

Earnings/price is a valuation ratio. At the same return on equity, a price change moves E/P. [Fama and French](https://academic.oup.com/rfs/article-abstract/29/1/69/1843682) (`fama2016`) use profitability **and investment** beyond the three factors. `novy2016` uses size, profitability and relative valuations. `beveratos2014` stresses dividend yield and valuation overlap. These are different conditional tests. Attribute attenuation of abnormal performance to the particular test and keep the preference and constraint mechanisms in `blitz2014` as hypotheses.

The next inference makes profitability, low beta, low volatility and dividends one bet with known signs. In this sample Profitability's return correlations with Beta and Volatility are only −0.086 and −0.114. These numbers cannot establish a cross-sectional loading relationship either. Separate possible overlap of company characteristics from return correlation and conditional alpha. A realized attribution cost needs the actual lagged exposure times the factor return.

### 1.17 · gap · §5.2, p. 116 — one or two days of dependence

Zero expected return conditional on the past, zero linear autocorrelation and independence are different assumptions. At five sessions the SH market return has sample autocorrelation −0.022, its absolute value +0.353. For medium-term momentum those values are −0.008 and +0.275. Chapter 4's horizon calculation needs uncorrelated increments with stable variances for the simple rule. It establishes no universal two-day cutoff or impossibility of trading the effect. State the approximation being used and leave profitability conditional on horizon, information and costs.

### 1.18 · error · Figures 5.6 and 5.8, pp. 117 and 120 — centering changes the answer

I reproduced both 3,395-point paths from `figures/CIG_revised.csv` and `factorplots.R` lines 15–30. They span **9 January 2007 to 13 January 2020**, including unchanged weekday observations. For each index the code takes simple changes, keeps dates after 8 January and subtracts the full-sample daily mean. It multiplies Short Interest by 100 and leaves 13F in decimals. Both cumulative paths must end at zero. Together with item 1.4 that accounts for all 52,382 time-series points, each within 0.012 PDF point using the axis ticks.

| Input | Sum before centering | Compounded change | 2008 sum, raw | 2008 sum, centered | 2009 to end, raw / centered |
|---|---:|---:|---:|---:|---:|
| Short Interest | −41.65% | −34.35% | −2.36% | +0.86% | −31.89% / +3.42% |
| 13F | +15.18% | +16.27% | +4.11% | +2.94% | +8.71% / −4.16% |

Use uncentered series in common units for performance claims or relabel the existing plots as deviations from full-sample drift with the correct units and dates. The raw additive 13F loss from 17 July 2015 to 8 March 2016 was 2.33 percentage points. The 2008 gain and subsequent weaker pace are supportable. Centering even changes the later sign.

### 1.19 · error · §5.2.1, pp. 117–118 — positions, loans, flow and units

The first error is defining reported short interest as the market value of securities lent. `reed2013`, *Short Selling*, separates outstanding positions, executed sales and lending records. Define reported US short interest as open short **shares** on a settlement date, reported twice monthly. Divide by shares outstanding for the first fraction, tradable float in shares for the second and average daily share volume for days to cover. Equivalently price both numerator and denominator consistently for the first two. Float counts shares available to trade. Call the first measure short interest as a fraction of shares outstanding, since “short ratio” can also denote days to cover.

Use shares on loan divided by lendable shares from the same inventory for utilization. State the annualized fee convention, distinguishing the broker charge from a cash-collateral rebate (`fabozzi2004`). The claim that all variants perform only slightly differently has no common sample, controls or comparison in these plots. Qualify it or provide that test.

### 1.20 · error · §5.2.1, lines 207–209 — what shorting predicts

`diether2002` studies dispersion in analysts' **earnings forecasts**. `diether2009` studies daily short-sale **flow** after, among other variables, prior five-day returns. The latter's summary, lines 35–45 and 74–99, explicitly separates flow from the outstanding position. Replace recommendations with forecasts, and attribute the overreaction evidence to flow. Its effect cannot simply be transferred to a twice-monthly stock of positions.

The brief's *Supply and Demand Shifts in the Shorting Market* shows why loan supply and demand matter separately. Hedging, market making and turnover can all generate short sales. *The good news in short interest* supports a conditional signal. Present informed pessimism, borrowing constraints and the earlier contrarian view (`epstein1995`) as possible explanations. Neither every short seller's sophistication nor the effect of changing ownership shares is established by these data.

### 1.21 · error · §5.2.1, p. 118 — loss bound and skewness

The −100% bound applies to a fully paid long's simple return before subtracting the cash rate. A short's price P&L per initial dollar is its negative, before dividends, fees and financing. The asymmetric bound alone does not determine the third central moment. With equally likely price returns of ±20%, both sides have zero skew. Describe potentially unlimited short losses and conditional squeeze risk. Identify the sign of any plotted factor separately. Being long heavily shorted stocks and actually shorting them reverse the sign of that leg's payoff.

### 1.22 · error · §5.2.2, p. 119 — Form 13F scope and dates

The 1934 Act and 1975 amendment are correctly distinguished in the text. [Form 13F, General Instruction 1](https://www.sec.gov/pdf/form13f.pdf) (`sec13f`) tests the aggregate fair value of **Section 13(f) securities under investment discretion**, at least \$100 million on the last trading day of **any month** of a calendar year. A qualifying manager reports within 45 days of year-end and of the first three quarter-ends of the following year. Covered long holdings are a subset of the book. Shorts and a manager's total AUM or investment style cannot be read off that subset.

The latest public snapshot can be roughly a quarter plus 45 days old immediately before its successor appears. For example, 30 June to 14 November 2019 is 137 days. Keep 135 as an approximation, distinguish filing lag from age at use and use the actual public release date for any historical signal.

### 1.23 · gap · §5.2.2, pp. 119–120 — who and what the series measures

`cohen2010` and `angelini2019` give precedents for benchmark-relative holdings and manager selection. The latter's summary distinguishes reporting managers from funds, uses several conviction measures and lags its portfolio. Neither identifies the construction of `hfnd`. The supplied CIG index histories suffice to reproduce the charts. They cannot verify the claimed fund screen, benchmark subtraction, constituents, rebalance and publication lags, return orientation or controls. The same limitation applies to the precise short characteristic behind `sint`.

Identify the data provider and vintage or label both as supplied proxies. State which side earns a positive return. Qualify the proposed ranking of quantitative, fundamental and activist holdings by persistence and lag. There is no base population or time series here for a rising fraction above the filing threshold, or matched evidence on private feed speed and coverage.

### 1.24 · clarity · Figure 5.7, pp. 119–120 — holdings versus trades

The five nodes and five arrows form a schematic with no numerical series. Common holdings measure potential exposure to a shared unwind. Unchanged portfolios generate no new buying. A binding capital or liquidity constraint can induce sales of longs **and purchases to cover shorts**. Price impact can then hurt other holders of the same positions. Label the supply arrow as the long-side case and condition the loop on common positions, pressure to trade and insufficient offsetting liquidity. A leverage target and a liquidity target are distinct stopping conditions. Neither AMH nor short interest directly measures forced flows. This agrees with Chapter 6 on common owners and the brief's *Crowding and Momentum*, lines 41–42, which measures holdings and flow-adjusted purchases separately.

### 1.25 · error · §5.2.3, p. 122 — evidence and timing of the signal

`cowles1937` concerns persistence in price movements. The cited cross-sectional winner-minus-loser study `jegadeesh1993` appeared in 1993 and `jegadeesh2011` is the review. Correct the 1980s attribution. In `lefevre1923` the fictionalized trader's early venues are bucket shops.

Define the trailing return before ranking it against peers. Explicitly distinguish the toy trailing year including the latest month from the vendor characteristic. The AXUS4 handbook §§1.4–1.5 describes medium-term momentum as roughly the prior year excluding the recent month, with endpoint weighting, and SH short-term momentum as the last 20 sessions. Freeze the loading before the return attributed to it, consistent with Chapter 4.

### 1.26 · gap · Table 5.2, p. 122 — six trailing returns

28 November 2019 was Thanksgiving, with no US equity close. From the 28 November 2018 close through 27 November 2019, compounding daily AXUS4 stock returns gives **47.7, 39.1, 20.9, 14.0, 11.8, 8.4%** in row order. Neither these nor the corresponding price returns reproduce the printed vector.

A close match is 29 November 2018 to 26 November 2019 (249 sessions). Price returns are 43.5, **38.0**, 20.7, **11.2**, 8.2, 7.4%. Total returns are 43.5, **40.0**, 20.7, **16.5**, 8.2, 7.4%. Only a mixture reproduces all six. `figures/FB.csv` independently confirms 43.5% for that window. I could not establish the author's convention. Use one dated series for all names, preferably the first total-return vector with its exact dates, or explicitly make the inputs hypothetical.

### 1.27 · error · Table 5.2 — proportionality and dollar amounts

The TF column totals \$3 million but equal positions for FB and MSFT already violate proportionality. With the printed percentages summing to 131.0, multiply each by \$3 million divided by 131. This yields **0.996, 0.916, 0.474, 0.256, 0.188, 0.169** million dollars. With the first total-return vector in item 1.26, using unrounded returns, the amounts are **1.009, 0.827, 0.442, 0.295, 0.249, 0.177** million. Recalculate when fixing the dates or describe the printed TF sizes as discretionary tiers.

The six MO positions reproduce exactly under both rankings. The proportional TF amounts above are rounded independently. Buying the top two and shorting the bottom two gives \$4 million gross and zero net. Identify TF and MO as signed dollar positions in the two illustrative rules. No subsequent P&L can be computed from the ranking period alone.

### 1.28 · error · §5.2.3, pp. 122–123 — return lags versus holding horizons

The evidence is about **average relative returns**. A negative winner-minus-loser spread allows both groups to earn positive returns. [Novy-Marx](https://www.sciencedirect.com/science/article/abs/pii/S0304405X11001152) (`novymarx2012`, Figure 1 and the summary's single-lag results) finds reversal at lag one month, much stronger continuation at lags 12–7 than 6–2, and a sharp drop in predictive power beyond a year after value controls. The first invalid extrapolation is turning that drop into negative expected returns for an individual winner at lags 12–15 months.

Distinguish the ranking window from the subsequent holding period. *Profitability of Momentum Strategies* (2001), event-time results, finds later reversals over longer holding windows. It does not establish the stated lag rule. *A Closer Look at the Short-Term Return Reversal* supports a conditional short-run spread. Supply a comparable weekly versus monthly test or qualify that ordering. `jegadeesh2011` reports that the strength of industry momentum depends on the gap before holding.

The broad international and asset-class evidence in `asness2013` and the [two-century price study](https://rpc.cfainstitute.org/research/financial-analysts-journal/2016/two-centuries-of-price-return-momentum) (`geczy2016`) support historical breadth. Describe Japan as weak in several samples, consistent with `jegadeesh2011` and *Is Momentum an Echo?* Treat slow information processing (`da2014`) and positive feedback (`delong1990`) as candidate mechanisms.

### 1.29 · error · Figure 5.10, p. 124 — the plotted random variable

The graph uses **daily** AXUS4-MH returns divided by prior 63-session volatility, with no subtraction of a rolling mean. In `figures/factor_return_plot.R` see `plot_hist2`. Using the panel in item 1.2, all 2,706 sample values and their standard-normal ranks match (maximum errors 0.00022 and 0.00007 in axis units). Figure 5.9 uses SH. The two daily series correlate 0.985 over the overlap but are different series.

Change “cumulative” to “daily”, name the variant and say “divided by prior volatility”. The empirical fifth percentile is −1.70 versus −1.64 for a standard normal. The minimum is −8.74 on 8 August 2007, the maximum +4.29. There are 21 observations below −3 and nine above +3. Sample skewness is −0.49 and excess kurtosis 2.79. These support the left-tail observation in this sample. The red diagonal is the **standard** normal reference. Scaling by estimated volatility does not guarantee unit variance (sample SD 1.065). A daily quantile cannot measure a peak-to-trough drawdown because it discards time order.

### 1.30 · error · §5.2.3, pp. 123–125 — tail risk and momentum pricing

The first unsupported inference goes from a marginal tail to a priced joint risk. In `chabiyo2018`, with $Q_i(q)$ and $Q_M(q)$ the stock and market return quantiles, lower-tail dependence is the limit as $q$ falls to zero of $\Pr(r_i\le Q_i(q)\mid r_M\le Q_M(q))$. It is a conditional probability. Beta measures return sensitivity and can lie outside the interval from zero to one. The Q–Q plot contains no paired market observations.

Distinguish the two findings. `chabiyo2018` studies the return spread by crash sensitivity. [Ruenzi and Weigert](https://ideas.repec.org/a/eee/ecolet/v165y2018icp77-81.html) (`ruenzi2018`, Tables 2–3) regress winner-minus-loser returns on factors including that spread. In the US annual three-factor test the momentum intercept falls from 11.9% to 1.8% ($t=0.52$ after adding CRASH). Many international intercepts remain significant. Say the **US conditional intercept** becomes insignificant in that specification. This leaves both the cause of the premium and whether the vendor series is spanned open.

### 1.31 · gap · §5.2.3, Figures 5.9–5.10 — which leg lost money

The arithmetic checks for Figure 5.9. Annualized realized volatility rose from 3.04% in 2007 to 4.99% in 2008. The 2008 sum was +4.71%, with a 6.04 percentage point drawdown inside the year. The 2009 sum was −17.80%. Say “positive for calendar 2008” to distinguish the endpoint from the path.

`daniel2016`, *Momentum Crashes*, documents past losers outpacing winners during the March–May 2009 rebound. Attribute that leg comparison to their strategy and period. The plotted regression coefficient supplies neither leg's return. Even a negative loading alone does not establish an individual stock's short weight after controlling for other characteristics. The assertion that losses always originate on the short side requires the actual signed weights and leg contributions.

### 1.32 · gap · §5.2.3, p. 125 — February–March 2016

The SH momentum sum for these two months was −3.13%. Both stocks had negative prior-day momentum loadings throughout. The cited 200–350% scale is plausible for **selected trough-to-peak rallies**. Closing prices give CHK 1.59 on 12 February to 5.23 on 7 March (+229%) and SDRL 1.63 on 10 February to 6.06 on 7 March (+272%). Compounded daily returns confirm both moves. From 29 January to 31 March the gains were only 21.5% and 59.4%. Even the preceding decline was uneven. CHK rose from 26.62 on 2 January 2014 to 29.24 on 1 July.

Use the dated rallies as illustrations. I could not substantiate 350% from the closes, or concentration of the SH loss in energy without sector-level contributions. Distinguish the two examples from that attribution.

### 1.33 · error · §5.2.3, pp. 125–126 — option value and sensitivity

The first incorrect step equates “the price of the company” with its equity option. In `merton1974` and Chapter 3's simplified debt example, **equity** at debt maturity pays $\max(A_T-D,0)$ for asset value $A_T$ and debt face value $D$. The model does not assume an arbitrary early liquidation right. Negative relative momentum need not mean that a stock fell (Table 5.2), let alone that asset value fell. Time, volatility and the debt structure also affect equity value.

Specify percentage sensitivity. With face 100, one year, zero rates and payouts, and asset volatility 30%, the call at asset values 80 and 120 has dollar deltas 0.276 and 0.776. The corresponding elasticities (delta times assets divided by equity value) are 6.25 and 3.66. A distressed firm's stock can thus move more **in percent** on the same percentage asset shock despite a smaller dollar delta. Debt price is another outcome of this model. Condition the rebound story on a common positive shock and greater leverage among losers.

### 1.34 · error · §5.2.3, p. 126 — successful managers and momentum exposure

The word “unavoidably” fails under Chapter 4's exposure formula. A one-dollar long with score −1 gains 10% while a one-dollar short with score +1 is flat. With the recent month skipped, the scores can remain unchanged. Profit is 10 cents and dollar momentum exposure goes from −2 to −2.10. The manager can also profit from a reversal. Say exposure can rise if retained longs outperform their peers and shorts underperform over the measurement window. The sign depends on the updated loadings and signed positions.

### 1.35 · error · §5.3.1, pp. 126–128 — book-to-price and HML

The B/P definition is correct. The raw ratio sorts firms. The Fama–French return factor HML averages the small- and big-stock high-minus-low book-to-market spreads. Call the three stock factors market excess return, SMB and HML. Cite `fama1993a`, [Common Risk Factors in the Returns on Stocks and Bonds](https://www.sciencedirect.com/science/article/pii/0304405X93900235), already in the bibliography. The current `fama1993` points to the [1992 cross-sectional paper](https://doi.org/10.1111/j.1540-6261.1992.tb04398.x).

That earlier study supports book-to-market's incremental explanatory power among the variables tested. It cannot rank all seven later descriptors. Accumulated retained earnings are one component of book equity. Dividends, issuance, repurchases and write-downs matter. Qualify the stability claim and avoid attributing a universal ranking or a repeated preference to that test.

### 1.36 · error · §5.3.1, lines 315–325 — denominators and evidence

There are seven alternatives. Sales, equity cash flow and earnings can be divided by equity market value. Annual dividends per share go over share price, or aggregate dividends over equity capitalization. EBITDA goes over enterprise value. Gross profit/assets and net income/equity are profitability measures. Only the last two use accounting assets or equity in the denominator. Specify a period for the flows, align aggregate and per-share units, and name cash flow to equity when using an equity price.

The brief's `lakonishok1994` summary, “Signals and sort design”, uses B/P, E/P, cash flow/price and past sales growth. Cash flow there is earnings plus depreciation. The attribution of EBITDA/EV to that paper is wrong. Correct it and distinguish that cash-flow proxy from free cash flow.

### 1.37 · gap · §5.3, pp. 126–128 — provider claims

The claim of six characteristics for **earnings quality** has no identified model here. The six I can verify in AXUS4 §2.5 are for **Profitability** (ROE, ROA, cash flow/assets, cash flow/income, gross margin and sales/assets). ROE is a component there. A standalone ROE factor, Barra's first two descriptors and the typical one- or two-year analyst growth blends need specific models and vintages. Identify them or limit the examples to the verified definitions. AXUS4 §2.4 uses five years of historical earnings and up to one forecast year for the earnings trend.

### 1.38 · error · Figure 5.11, p. 128 — double-counted earnings forecast

The first error is adding a dollar forecast to two yields. AXUS4 §2.2 combines **three parts realized E/P to one part forecast E/P**. The trailing numerator is the sum of the four most recently reported quarterly net incomes. The current and next fiscal-year I/B/E/S forecasts supply the 12-month forward numerator. Each uses the 30-calendar-day average total issuer market cap. Fold the third term into the forecast definition.

The 30-day denominator for book equity, the six Profitability descriptors and trailing year's ordinary dividends excluding specials agree with §§2.1, 2.5 and 2.6. The supplied return files let me verify the plots. They do not provide the point-in-time accounting and forecast inputs needed to rebuild each descriptor from scratch.

### 1.39 · gap · §5.3.1, p. 129 — duration and distress

A low multiple does not identify when cash arrives. Even under Gordon, the same multiple can come from different combinations of growth, discount rate and payout. [Petkova](https://doi.org/10.1111/j.1540-6261.2006.00849.x) (`petkova2006`) documents comovement of **HML** with term-spread innovations. That study measures a return spread. Individual cash-flow durations remain unidentified. Keep the duration interpretation conditional.

`chen1988` examines distress, dividend cuts, leverage and earnings uncertainty. It does not identify prices of separate shock exposures. `griffin2002` supports higher average B/P spreads within the most distressed group, much of it from unusually poor performance of expensive distressed firms. Retain that sort result without treating it as proof of risk compensation.

### 1.40 · error · §5.3.1, p. 129 — cyclical stocks and premia

The first invalid step is “must have a return premium”. For a positive stochastic discount factor $M$ and a stock return over cash $r^e$, the pricing equation $E[Mr^e]=0$ gives $E[r^e]=-\operatorname{Cov}(M,r^e)/E[M]$. A positive premium requires negative covariance with $M$. A positive correlation with industrial output alone does not sign it. State the economic condition in words. Under a risk explanation, losses in states where investors especially value cash can command a premium (`cochrane1999`).

Treat high fixed costs and costly divestment as a possible mechanism, as in the brief’s *The Value Premium* (Zhang). The summary of `black2009`, lines 7 and 157–173, describes a long-run relation between accumulated value performance and macroeconomic levels. It does not estimate greater sensitivity to adverse surprises in each listed variable. Replace that attribution with the tested long-run association.

### 1.41 · clarity · §5.3.1, p. 130 — timing in all three Gordon displays

The missing step comes before the first display. Let $P_t$ be today's ex-dividend price, $d_{t+1}$ the next dividend per share, $g$ constant growth and $m$ the constant required return over the same period. With $m>g>-1$, summing $d_{t+1}(1+g)^{j-1}/(1+m)^j$ over $j\ge1$ gives $P_t=d_{t+1}/(m-g)$. The preceding dividend-yield definition also allows trailing dividends, which would need a factor of $1+g$.

For positive cash flow **to equity** per share $C_{t+1}$ and constant payout fraction $k=d_{t+1}/C_{t+1}>0$, substitution gives $P_t=kC_{t+1}/(m-g)$, hence $C_{t+1}/P_t=(m-g)/k$. For today's $C_t$, the ratio is $(m-g)/[k(1+g)]$. Define the payout base explicitly. The appendix's $\kappa$ is dividends divided by earnings.

The boxed comparison checks with payout and required return fixed. For example, with $m=6.6\%$ and $k=0.5$, forward yields of 4% and 6% imply growth of 4.6% and 3.6%. On the earnings basis, the book's own 4% growth example (`chapter_idioreturns_appendix.tex`, lines 162–166) gives trailing P/E 20 and forward P/E 19.23. Label the dates in all displays and replace the undefined “C/F ratio” with cash-flow yield, CF/P.

### 1.42 · gap · §5.3.1, p. 130 — growth revisions and returns

An upward growth revision lowers the yield **holding discount rate and payout fixed**. If the required return rises equally, the forward yield is unchanged. The subsequent inference also needs prices to have incorporated the larger growth gap and then to adjust. Realized growth convergence alone cannot guarantee portfolio outperformance. `lakonishok1994` ranks historical sales growth and uses valuation multiples as proxies for expectations, without directly observing every investor's forecast. State their relative return result as empirical and extrapolation as an interpretation.

### 1.43 · gap · Figure 5.11 and pp. 130–131 — magnitude of valuation risk

For a common unit of exposure the four curves have smaller annualized daily-return standard deviations than SH Momentum (3.68%). They do not all have small cumulative moves. I used sample SD times $\sqrt{252}$ and measured declines and increases from prior extrema of the plotted sums, in percentage points per unit.

| Panel | Annualized SD | Largest decline | Largest rise |
|---|---:|---:|---:|
| Earnings Yield | 2.34% | −9.66 | 64.7 |
| Profitability | 2.18% | −4.52 | 113.0 |
| Value | 2.33% | −17.01 | 27.5 |
| Dividend Yield | 1.59% | −13.98 | 5.26 |

Replace the unqualified size judgment with a comparison on a stated scale. A manager's P&L contribution and its importance over any horizon require the manager's exposure history. The four return paths alone cannot establish a large long-run P&L share or negligible short-run impact.

### 1.44 · error · Source identifications — incorrect dates and records

The following are corrections for the owner of the shared bibliography. I left it unchanged.

- `fama1993` is the 1992 paper identified in item 1.35. [Chen and Zhang](https://doi.org/10.1086/209755) (`chen1988`) appeared in **1998**. `petkova2006` is by **Ralitsa** Petkova.
- [Deconstructing the Low-Vol Anomaly](https://doi.org/10.3905/jpm.2017.44.1.091) (`beveratos2014`) is a 2017 journal article, volume 44(1), 91–103. `asness2013` is in [volume 68](https://doi.org/10.1111/jofi.12021). The record gives 58.
- [Cowles and Jones](https://doi.org/10.2307/1905515) (`cowles1937`) spans pages 280–294. The record puts 294 in the month field. `ruenzi2018` appeared in *Economics Letters*.
- `sec13f` renders as “SEC, 1934” on p. 119. Use the cited form’s revision date (07-23 on the linked version) and a supported type such as `@misc`. The Act's year cannot date a form for a provision enacted in 1975.

## Build

I ran `latexmk -pdfxe APC_2nd.tex` from the book root. It exited 0 and produced a 376-page PDF. I checked the rendered chapter, including both tables and the labeled graphics.

**Errors.** No compile errors. No unresolved Chapter 5 references or citations.

**Chapter 5 warnings.** Four underfull vertical boxes on pp. 110, 120, 121 and 125, and one underfull horizontal box at lines 180–188. No overfull boxes here. BibTeX warns that the type of `sec13f` is unsupported.

**Other build warnings.** Undefined `tab:stress_scenarios` on p. 61 and missing citations `daniel1997`, `rohe2023` and `merton1980` on pp. 67, 98 and 103. BibTeX also flags `jurczenko2015` and `orwell1946`. The full log contains seven overfull horizontal boxes, 21 underfull horizontal and 34 underfull vertical boxes including those above, a Lucida Sans Typewriter italic substitution and two `unicode-math`/`mathtools` command warnings. MakeIndex accepted all 585 entries without warnings.

VERDICT: fix-first
The weighting calculation, industry exposures and portfolio examples require correction before the reader can reproduce them. Several captions describe different data from the plots, and several conclusions about expected returns go beyond the cited tests.
