# A Tour of Risk and Performance · mathematical review of v0

Line numbers refer to `chapter_tour_wiley_edited.tex` at `riskperformancetour-v0` (chapter 3, printed pp. 21–45). The strongest reason to revise is the last row of Table 3.10. The reported returns and losses do not reconcile under the cash convention in Insight 3.1, and the text treats a holding-period loss as a drawdown.

## Findings

### 1.1 · error · §3.9 lines 529–551, Table 3.10 - compounding excess returns

Of the four calculations below, only multiplying one plus each day's **excess** return reproduces all five published multi-day figures together. That first step conflicts with lines 215–217. Let $f_t$ be the cash return, $r_{i,t}$ the excess return of asset $i$ and $h_{i,0}$ the signed opening dollars. The ideal market has $r_{M,t}=m_t$ by line 356. With distributions reinvested, the excess gain per opening dollar and portfolio excess PnL are

$$
g_i=\prod_t(1+f_t+r_{i,t})-\prod_t(1+f_t),\qquad
P^{\rm ex}=\sum_i h_{i,0}g_i .
$$

Even over two days $\prod(1+r_{i,t})-1$ omits $f_1r_{i,2}+f_2r_{i,1}$. The terminal comparison accrues cash on earlier gains. Equivalently, start at $P^{\rm ex}_0=0$ and use $P^{\rm ex}_t=(1+f_t)P^{\rm ex}_{t-1}+\sum_i h_{i,t-1}r_{i,t}$ with holdings drifting at total returns. Simply adding line 379's daily dollar attributions omits the accrual. The 24 returns dated February 19 through March 23 begin at the **February 18 close**. Cash earned 0.112247% over those intervals.

| Calculation | Market | BAC | KO | Unhedged (USD millions) | Hedged (USD millions) |
|---|---:|---:|---:|---:|---:|
| Daily excess returns compounded | −35.4894% | −46.9499% | −36.4447% | −10.06617 | −1.49547 |
| Daily excess dollars added per opening dollar | −35.5125% | −46.9790% | −36.4727% | −10.07278 | −1.49652 |
| Total returns before financing | −35.4153% | −46.8879% | −36.3721% | −10.04892 | −1.49613 |
| Total returns and cash compounded separately | −35.5275% | −47.0001% | −36.4843% | −10.07698 | −1.49708 |

The daily attribution sum also rounds to the printed two dollar losses, but its stock figures round to −47.0% and −36.5%. I recommend the last row for **buy-and-hold PnL in excess of cash**. Keep the stated 24 returns, specify the opening close, and use **−35.53%, −47.00%, −36.48%** in market/BAC/KO order so the displayed inputs recover **−\$10.08M and −\$1.50M**. Update the text and row together. The excess loss of 40.31% of \$25M and the 85.14% reduction still support the two approximate percentages. Starting at the February 19 close would give 23 returns and losses of \$10.19M and \$1.53M.

### 1.2 · error · §3.9 lines 529, 543, 550–551 - terminal loss and drawdown use different starting marks

On the corrected cumulative excess PnL path, the hedged book reached **+\$0.17985M on February 21** and ended at −\$1.49708M on March 23. Its maximum peak-to-trough loss was **\$1.67693M**. The unhedged book peaked at +\$0.21180M on February 20 and fell **\$10.28878M**. Even the product of daily excess growth factors gives a hedged drawdown of \$1.67531M. Call \$1.50M the loss over the window. Reserve “drawdown” for the decline from a running high, as in Chapter 12.

Each March row starts at the table holdings. On the buy-and-hold path, signed opening positions times the March 9 and March 16 excess returns give −\$388,860 and +\$21,846 for the hedged book. Including cash accrual on prior excess gains, its cumulative excess PnL changes by −\$388,935 and +\$21,794. Label the single days as separate replays. The \$630K is the one-day loss on the original positions.

### 1.3 · gap · §3.9 lines 529–542, 552 - a market move alone does not determine total PnL

The identity on p. 35 also requires stock-specific PnL. The first two rows follow if the shock lasts one day, the betas are imposed, and **both stock-specific returns, including alpha, are set to zero**. Then $-0.10(24.15,0)=(-2.415,0)$ and $-0.10(27.50,3.35)=(-2.750,-0.335)$ in millions. Setting only the surprises to zero would retain \$4,802 or −\$13,651 of daily alpha using the respective rounded annual estimates divided by 252. State the zero stock-specific scenario and describe the zero as the result under those assumptions.

### 1.4 · gap · §3.9 lines 551–556 - what the KO replay can establish

The 0.41 slope maps a **daily** factor return to a daily contribution. It supplies neither a 24-day forecast by itself nor a causal decomposition. Holding this beta fixed, setting stock-specific returns to zero and compounding daily with cash gives −15.79% for KO versus the observed −36.48%. The slope fitted inside the window was 0.685, distinct from 0.778 over all of 2020. [KO's quarterly release](https://investors.coca-colacompany.com/news-events/press-releases/detail/987/coca-cola-reports-first-quarter-2020-results-provides-update-on-business-environment-amid-coronavirus-pandemic) documents lower away-from-home demand. It does not identify how much of the share-price change lockdowns caused.

Describe that channel as a possible explanation. Compare like horizons if retaining the forecast comparison. A replay measures a loss under the assumed trading and financing rules. To assess survival one also needs the available capital, liquidity, margin and loss limits of §3.5.1. Limit the claim to measuring the loss.

### 1.5 · error · §3.8 lines 520–523 and §3.9 line 529 - full-year betas available only in hindsight

The 1.36 and 0.78 use 253 observations ending December 31, 2020. They could not have been known “when 2020 arrived” or during March. At unchanged Table 3.9 holdings the **retrospective** calculation $10(1.36)+5(0.78)-14.15=3.35$ million is correct. Introduce these as full-year estimates imposed after the fact. Retain the lagged convention of §3.6 for claims about what a manager knew in real time.

### 1.6 · gap · §§3.5.2, 3.8 lines 308, 520, 523 - stability and crisis speed

OLS orthogonality holds in the estimation sample. At a stale slope $b$, the next sample has $\operatorname{Cov}(m,r-bm)=(\widehat\beta_{\rm new}-b)\operatorname{Var}(m)$. With prior-year slopes, BAC and KO correlations with the market after stripping out $bm$ were −0.623 and +0.392 in 2018, +0.159 and +0.518 in 2020. The largest annual slope changes in absolute value were BAC's 0.768 in 2018 and KO's 0.374 in 2017. Annual fits cannot rank the speed of changes within crises. Chapter 5's example of compression in the cross-sectional spread of betas answers a different question.

Keep the assumption explicit. Say that old estimates **can** leave substantial market exposure, including during crises. The calm-market reliability and “fastest” claims need a defined regime comparison if retained.

### 1.7 · error · §3.8 lines 491 and 523 - gross and margin depend on existing positions

The example's \$25M to \$29.15M follows from $15+|{-14.15}|=29.15$ in millions. For a trade in an existing instrument the change in gross is $|h_H+\Delta h_H|-|h_H|$. With the same stocks and an initial \$20M market short, buying \$5.85M restores neutrality and **reduces** GMV by \$5.85M. Margin depends on the contract and offsets. [Cboe's portfolio-margin description](https://www.cboe.com/us/options/portfolio_margining_rules) explicitly allows offsets.

Keep the example's gross change. Change the general claim to “can raise or lower gross” and make incremental margin conditional on the actual margin rules. A futures notional measures underlying exposure. It differs from the market value of a cash security.

### 1.8 · clarity · §3.8 lines 491–493 - country exposure and the hedge instrument

The \$0.85M net and the stocks' value-weighted beta $14.15/15=0.9433$ are correct. To identify that net with the exposure to Country, the calculation in Chapter 4 requires a unit Country loading for **each** instrument. Section 3.5.2 assigns the hedge a time-series beta of one. This alone does not specify a multifactor loading. State the single-country, unit-loading assumption. Here beta neutrality need not imply dollar neutrality. The two can coincide, as in line 419. The \$0.85M is exposure. Its variance contribution also depends on the covariance matrix.

### 1.9 · error · §§3.7–3.8 lines 485, 493, 510–518 - beta cancellation and replication

For $\beta_H\ne0$, $\Delta h_H=-B/\beta_H$ cancels the fitted loading. Writing $r_H=\alpha_H+\beta_Hm+\epsilon_H$ shows the trade also contributes $\Delta h_H(\alpha_H+\epsilon_H)$. A different index alone does not imply nonzero basis volatility after scaling. For example $r_H=2m$ has a different return and zero residual. Conversely, an ETF or future tracking the S&P 500 need not replicate the AXUS4-SH intercept. Say that these instruments can hedge estimated exposure and may leave basis risk. Keep the zero-residual claim confined to the idealized instrument.

### 1.10 · clarity · §3.8 line 493 - short-sale carry

“Rebate less a borrow rate” can deduct the fee twice. Under [this broker's convention](https://www.interactivebrokers.co.uk/en/pricing/short-sale-cost.php) the rebate is already net of the borrow fee and can be negative. Describe the economics as interest credited on collateral or proceeds less the applicable fee, or use the quoted net rebate once. Neither item is included in the before-fee pair-trade example.

### 1.11 · error · §3.7 lines 475–483 - variance share does not allocate profits

The 72.8% is $B^2\sigma_m^2/\operatorname{Var}(P^{\rm ex})$. It does not determine the sign or share of cumulative profits. The market's expected contribution is $B\,\mathbb E[m]$, which can be zero at that same variance share. Line 567 supplies a counterexample on a hypothetical flat day. Say the market dominates **modeled variance**. For a benchmark other than the ideal market, compare the portfolio beta with that benchmark's beta. The benchmark beta equals one here by construction.

### 1.12 · error · §3.5.2 lines 387–390 and line 577 - projection absorbs part of an omitted driver

If a stock has an omitted exposure $c$ to a return $z$, its contribution to the intercept regression's residual is

$$
c\left(z-\mathbb E[z]-
\frac{\operatorname{Cov}(z,m)}{\operatorname{Var}(m)}(m-\mathbb E[m])\right).
$$

For $z=m$ this is zero. Only the part left after projection can enter the residual. Say that common exposures **can** remain and that the model by itself leaves dependence across stocks unspecified. Zero covariance with the market is a different restriction.

### 1.13 · error · §3.5.2 lines 387–390 - same industry does not establish a strong correlation

The BAC–JPM example holds up. The claim that industry peers “will almost always have strongly positive residual correlation” fails in the same data. I fitted each stock's daily excess returns to a constant and the AXUS4-SH Market Intercept, separately by calendar year. I used US common stocks in the estimation universe at both endpoints of the year, with the same industry at both endpoints and complete daily returns. Each unordered pair in the same industry counts once per year. The last three columns refer to residual correlations.

| Year | Days | Stocks | Positive beta | Beta above 2 | Industry pairs | Below 0.20 | Median | BAC/JPM |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2016 | 252 | 2,647 | 2,637 | 217 | 96,731 | 56.2% | 0.176 | 0.765 |
| 2017 | 251 | 2,645 | 2,621 | 302 | 100,800 | 59.7% | 0.156 | 0.847 |
| 2018 | 251 | 2,607 | 2,596 | 13 | 105,389 | 61.9% | 0.150 | 0.845 |
| 2019 | 252 | 2,642 | 2,628 | 92 | 110,325 | 64.9% | 0.138 | 0.728 |
| 2020 | 253 | 2,583 | 2,576 | 32 | 108,823 | 48.8% | 0.207 | 0.862 |

The fraction with nonpositive residual correlation ranged from 7.6% to 9.9%. In 2019, 64.9% fell below 0.20. Across **all** stock pairs, the annual mean correlation fell from a range of 0.127–0.392 before the market fit to 0.030–0.081 after it. These samples support the co-movement example at line 18 and line 62 about **estimated** betas. The estimates are descriptive, subject to endpoint selection and sampling noise.

Even two unit exposures to the same industry innovation $u$ give correlation $\operatorname{Var}(u)/(\operatorname{Var}(u)+v)$, which can be arbitrarily close to zero, if each company also has a shock of variance $v$ and all three shocks are mutually independent. Retain the warning about positive covariance for two longs. Make it conditional on shared shocks being large relative to company-specific variation. For two positions the omitted cross term is $2h_i h_j\operatorname{Cov}(\epsilon_i,\epsilon_j)$, so its sign matters.

### 1.14 · error · §§3.5.1 and 3.9 lines 208, 210, 259, 527, 556 - volatility, units and horizon

Line 208 calls volatility variance. Line 210 and the numerical examples use the **standard deviation**. At 1% daily volatility, variance is 0.0001 in squared decimal-return units. The pooled estimate includes crash days. Ordinary losses can also threaten survival. For example, twelve consecutive losses of one daily model SD at a fixed exposure cost \$2.7504M in total (\$229,200 each), more than the March 9 replay on the unhedged book. Restrict the scale claim to a fixed horizon, a specified common standardized law and a shortfall measured from the mean. Marginal daily volatility does not determine the path to a loss limit.

### 1.15 · error · Insight 3.1 lines 235–259 - the table gives an exceedance threshold

Under each continuous law the probability at the exact displayed cutoff is zero. For a continuous, strictly increasing standardized CDF $F$, the unrounded multiplier $k_p=-F^{-1}(p)$ satisfies $\Pr(\mu-R>\sigma k_p)=p$. For a loss from zero, the threshold is $\sigma k_p-\mu$ (§14.1.6). Change “Loss occurring with probability $p$” to “Shortfall below the mean exceeded with probability $p$.” All 16 rounded entries are correct.

### 1.16 · clarity · Insight 3.1 lines 220–225 - normalization in the cited test

[Plerou et al., equations (10)–(11) and Figure 7](https://arxiv.org/pdf/cond-mat/9907161#page=4) pool observations **within each size bin** for the daily comparison. The chapter first standardizes each stock by its own moments. Specify the bin mean and bin standard deviation for the empirical result. Keep the common shape across individual securities as an assumption.

### 1.17 · gap · Insight 3.1 and §§3.6, 3.9 lines 213–231, 424–440, 541–542 - precision needed for the examples

The daily file supplies the missing precision in these examples.

- Three standard deviations below the mean gives a loss of $3\sigma-\mu$. For BAC the displayed inputs give $3(2.20)-0.07=6.53$%, versus 6.51713% before rounding. KO's moments are absent. Give the mean and standard deviation in percentage points as (0.073, 2.197) and (0.035, 1.258). These recover 6.52% and 3.74%.
- On January 2 the printed stock returns give −\$20,300 and, after subtracting the market contribution, about −\$6,953. Use **−0.7595% for KO and +1.2688% for BAC**. With the printed −\$1.72M and 0.776%, these give −\$20,283, −\$13,347 market and −\$6,936 stock-specific.
- For the two-year calculation the rounded prior-year slopes yield −\$82.9K market and +\$87.2K specific. Table 3.8 correctly uses full precision. Identify the daily input file and that convention for the table as well as the single day. The file `output/BAC_KO_AXUS4_daily_returns.csv` also underlies the full-precision covariance check at line 387.
- On March 16 the rounded inputs give a hedged loss of \$101,250. Dividing by \$119,400 gives 0.848, which rounds to 0.8. The full data give 0.863, displayed correctly as 0.9. Show market, BAC and KO returns of (−8.12%, −14.71%, −6.16%) and (−12.50%, −15.40%, −6.63%) on March 9 and 16 respectively. Two decimals reproduce both dollar rows and all four multiples.

### 1.18 · clarity · §3.6 lines 424–445 - what the \$87.4K measures

With an opening estimate $b$, $r-bm=\alpha+\epsilon+(\beta-b)m$. The prior-year convention is implementable, but its remainder can contain beta error as well as industry effects. The same \$4,320.89 total splits into −\$83,096.62 and +\$87,417.51 at lagged slopes, versus −\$170,836.76 and +\$175,157.64 at same-year fitted slopes. The latter is a hindsight diagnostic only. Retain the lagged calculation and describe \$87,400 as PnL left after **that estimated** market contribution, subject to beta error.

### 1.19 · clarity · §3.5.2 lines 374–378, p. 35 - one identity has two equation numbers

The displayed (3.2) ends after $B_{t-1}m_t$. The necessary stock-specific addend gets its own (3.3). Chapter 4 line 175 cites `eq:simpleperformanceattribution`, which resolves to (3.2) alone. Keep the label and give the entire equality a single number, for example with `aligned` inside `equation`.

### 1.20 · clarity · §3.3 lines 86–88 - what the confidence intervals establish

The usual $t_{249}$ intervals reproduce. The classical argument for exact 95% coverage assumes independent normal errors of equal variance conditional on the market series. Population orthogonality alone does not give it. With heteroskedasticity-consistent HC3 standard errors and the same multiplier, KO's slope interval is [0.324, 0.588] versus [0.361, 0.550]. The qualitative comparisons at line 86 survive. Describe these as model-based intervals and the annual variation as variation in **estimates**. Comparing interval widths for an annual percentage and a dimensionless slope cannot establish relative precision. A supported comparison is that nine of ten conventional beta intervals exclude zero and none of the alpha intervals do.

### 1.21 · clarity · §3.4 lines 150, 189–193 - the industry betas use return innovations

The cited industry betas use a different return convention from Figure 3.1. [Campbell and Mei, equations (4)–(6) and Table 1](https://people.stern.nyu.edu/jmei/where.pdf#page=10) use innovations in **excess log returns**, including for the market. Their discount-rate term combines real-rate and expected excess-return news. Identify those innovations at line 150 and use the same return convention on both sides of line 191. The covariance split there follows by linearity.

### 1.22 · clarity · §3.4 line 182 - debt risk and the probability of default

The two-claim beta identity is valid. The final comparison needs a condition. In the [working version of Merton, equations (32)–(35)](https://citeseerx.ist.psu.edu/document?doi=6e58d9ead2f4db1e180d00cede61a582ea742c46&repid=rep1&type=pdf#page=12) the return sensitivity of debt to the business rises with the ratio of discounted face value to firm value at fixed volatility and maturity. A lower physical expected growth rate alone can raise default probability without changing the pricing sensitivity. Specify the leverage comparison, holding volatility and maturity fixed.

### 1.23 · gap · §3.3 line 127 - the cross-reference gives a practitioner estimate

Section 11.4 gives an indicative 25–50% for **earnings-related bets**. It supplies no sample, event windows or attribution calculation for all catalysts. Nor does an event force a repricing if the outcome is already in the price. Attribute the assessment to practitioner experience and say earnings events can contribute substantially. Keep the reference scoped to the event-trading discussion.

### 1.24 · error · §3.3 line 130 - access does not imply public information

“The information is public” does not follow from the meeting format. [SEC staff guidance, Regulation FD question 101.03](https://www.sec.gov/rules-regulations/staff-guidance/corporation-finance-interpretations/proxy-disclosure-enhancements-transition-reg-fd) distinguishes existing public facts from incremental, individually immaterial information in private discussion. Limit this example explicitly to drawing inferences from public statements. Do not assert that every management interaction conveys only public information.

### 1.25 · gap · §§3.2–3.3, 3.5.2, 3.7–3.8 lines 77, 90, 130–135, 379, 419, 477–485, 493, 520 - scope of practice claims

The text and brief provide no survey of forecasting skill, enduring comparative advantage, meeting frequency, investor edge on flows, attribution-system prevalence, compensation arrangements or the scale and frequency of daily beta hedging. Line 493's liquidity and balance-sheet comparison also depends on the contract, trade size, date and account. Chapter 11's FAQ explains a trading-PnL convention. `factors201.tex` describes leverage in market-neutral practice and Chapter 13 derives the incentive to lever under its assumptions. These support mechanisms and the author's experience. They do not establish population frequencies or “hundreds of billions” hedged by this rule.

Identify the mandates and practices as examples or personal observations, limit the leverage comparison to otherwise comparable books, and qualify forecasts of persistent edge. Retain the numerical industry-scale claim only with a dated source defining the portfolio universe, gross value and hedge method.

### 1.26 · clarity · Figures 3.1–3.3 and lines 67, 138, 177–181, 374–387, 477–481 - symbols and units

- Figure 3.1 prints $\beta$ and $R^2$ before the latter is explained at line 145. Figure 3.2 uses $r_i,\alpha_i,\beta_i$ before the key at lines 67–73. Identify the slope, sample share of variance explained, stock excess return and intercept at first use. Spell out $R_{i,t}$ as total return and $r_{f,t}$ as cash in the footnote.
- In the leverage display identify $D,E$ as opening market values and $A,D,E$ in subscripts as assets, debt, equity. In Figure 3.3 name $x,y$ as the two uncorrelated returns. The drawing is generic, with no BAC scale implied.
- The scalar $B$ is dollar beta, $\beta_p$ is the portfolio slope on a specified capital base, and the bold matrix `\bB` in Chapter 4 has a different role. Define $\beta_p$ at line 383. For the vector at line 387 use the book's `\bw` and `\COV_\epsilon` or identify $h$ and $\Sigma_\epsilon$ with them. Use the existing `\E`, `\Cov` and `\Var` commands for the same operators. Use signed holdings in attribution and in the covariance calculation. Use $|B|$ for the market volatility component.

## Reproduction record

Run `Rscript --vanilla editorial/riskperformancetour/notes/t01-critic-math-codex-check.R` from the book root. It reads the tagged source, the daily CSV, the vector figure and the estimates CSV. It computes the fits from total returns less cash before comparing them to the stored estimates. The check of Table 3.10 identifies the rule that generated the printed figures and separately computes the correction. The script writes no files.

**Reproduced from the book data and formulas**

- Lines 20–75, 86–119, 138–145. On all 1,259 dates, each stock's excess return equals total return less USD cash. With an intercept, the zero mean of the residual gives $\alpha=\mathbb E[r]-\beta\mathbb E[m]$. Orthogonality $\operatorname{Cov}(m,r-\alpha-\beta m)=0$ gives $\beta=\operatorname{Cov}(r,m)/\operatorname{Var}(m)=\rho\sigma_r/\sigma_m$ for positive standard deviations. Conditional mean zero is correctly identified as stronger. With an intercept, fitted variance divided by stock variance gives $\widehat\rho^2$. The 503-day slopes are 1.133795 and 0.440037, with explained shares 50.8145% and 17.1087%. All 1,006 marker centers and both fitted lines in Figure 3.1 match within the PDF's 0.005-point rounding. Tick and fit labels match. Figure 3.2 specializes (3.1) to the two securities. Taking expectations gives the stated mean. For fixed weights $w_i$ the residual variance is $\sum_i w_i^2\sigma_{\epsilon,i}^2$ under pairwise orthogonality. It shrinks as the largest absolute weight goes to zero at bounded gross and bounded variances. All entries of Tables 3.1–3.2 match, using 251 days and 249 residual degrees of freedom for 2018 and multiplying the intercept and its endpoints by 252. With $S_{mm}=\sum_t(m_t-\bar m)^2$ and $s^2=\sum_t\widehat\epsilon_t^2/(n-2)$ the OLS standard errors are $s\sqrt{1/n+\bar m^2/S_{mm}}$ and $s/\sqrt{S_{mm}}$, respectively for intercept and slope.
- Lines 153–193. Table 3.3 gives $100-70-10=100-40-40=20$ and $0.9(30,60)-(10,40)=(17,14)$, declines of 15% and 30%, and operating leverage 1.5 and 3. From $(D+E)\beta_A=D\beta_D+E\beta_E$, the equity beta is 1.35 versus 1.20. Dividing the two present values gives $(1.05/1.06)^T-1$, or −0.9434% and −9.0434%. Taking covariances of the return-news approximation preserves the minus sign on discount-rate news.
- Lines 210–282. The 1,245 overlapping 15-day BAC excess returns have mean 1.17304% and sample SD 8.02544%, mean/SD about 1/7. The unit-variance cutoffs are $-\Phi^{-1}(p)$, $-\log(2p)/\sqrt2$ and $-t_\nu^{-1}(p)\sqrt{(\nu-2)/\nu}$. Three-SD lower tails are 0.13499% normal and 0.71848% Laplace. All Table 3.4 probabilities and counts match using 252 and 1,260 days. For 1,259 days the Gaussian expectation is 1.6995 with fixed population cutoffs, or 1.6730 using the same sample's mean and SD under independent Gaussian draws. Both round to 1.7. Observed market/BAC/KO counts are 12/9/14, minima −12.5010%/−15.4044%/−9.6745%. The market minimum is 10.128 pooled SDs below its mean.
- Lines 290–419. With holdings fixed and residuals orthogonal to the market, $\operatorname{Var}(P^{\rm ex})=B^2\sigma_m^2+h^\top\Sigma_\epsilon h$. Expanding the quadratic form gives Procedure 3.1, including twice each distinct pair's signed covariance. Figure 3.3's outer-square edges $(3.12,-6.60)$ and $(6.60,3.12)$ are perpendicular. The area is $9.7344+43.56=53.2944$. Tables 3.5–3.6 match sample SDs of fitted residuals (divisor $n-1$, versus $n-2$ for the OLS error variance in Table 3.1). BAC alone gives \$98.01K and \$108K, total \$145.84K. The portfolio gives \$195.615K and \$119.436K, total \$229.195K. With the full 2019 covariance, specific SD is \$111.168K. Total SD of \$224.844K matches the empirical PnL SD. Residual correlations are −0.177360 and +0.222521. For $N$ equal positions, summing $N$ equal residual variances gives $1\text{M}/\sqrt N$ in daily dollars and share $1/(N+1)$, reproducing Table 3.7. The 50/50 long–short example has zero beta and \$100K specific SD.
- Lines 374–381, 422–469. Multiplication of (3.1) by signed opening dollars and summation give both terms on p. 35. Equal-dollar longs and shorts cancel cash each day. The 2018 market, specific and total PnLs are \$73,770.48, \$135,007.79 and \$208,778.27. For 2019 they are −\$156,867.10, −\$47,590.28 and −\$204,457.38. All nine Table 3.8 cells match. Figure 3.4 is a cycle with no numerical data.
- Lines 473–523, 567. The two market shares are 72.844% and 75.555% with complements 27.156% and 24.445%. Subtracting $m$ changes the loading to $0.966-1$. The daily market tracking component is 0.02754%. Annualizing by $\sqrt{252}$ under the stated assumptions gives \$1.89599M or 7.58396% specific risk and 7.59655% total tracking error. Table 3.9's −\$24.15M **trade** produces a −\$14.15M **holding** with zero fitted beta. Flat and +1% factors produce \$0 and +\$241.5K.
- Lines 529–552. Single-day losses in millions are (2.590573, 0.630452) and (3.122018, 0.103036). The multiples 11.3/5.3 and 13.6/0.9 match the stated model SDs. Both hypothetical rows match given item 1.3. **Could not reproduce under Insight 3.1's convention** the 24-day BAC and KO declines, unhedged PnL or claimed drawdown. Items 1.1–1.2 give the reconciliation.

**Independent source checks and limits**

The [optional source check](t01-axioma.py) matched all six return columns on **all 1,259 dates** to the licensed AXUS4-SH annual files. All 7,554 comparisons passed at an absolute tolerance of $10^{-10}$ percentage points. I matched ticker identifiers in `.idm`, read `1-Day Return` in `.att` and `Market Intercept` in `.ret`, and derived USD cash from consecutive `Cumulative RFR` levels in `Currencies.*.att` starting December 31, 2015. The annual market files in `../../factordata` also agree on all 1,170 overlapping dates through August 25, 2020.

Run `python3 -B editorial/riskperformancetour/notes/t01-axioma.py` from the root with NumPy and the author's 2015–2020 zip archives. It reads them in memory, checks the chapter series and prints the aggregates for item 1.13. Only the R check is needed to reproduce the book's examples.

These links document verification of claims already in the chapter. I compared the published statistics with their tables. I could not re-estimate the cited studies from the original observations.

- Lines 15, 20, 473. [Dow history](https://mises.org/mises-daily/primer-stock-market-averages-and-indices) and [S&P DJI's account](https://www.spglobal.com/spdji/en/documents/education/spdji-where-it-all-began.pdf?force_download=true#page=1) support July 3, 1884, the newsletter and the early price average. The [AXUS4 factsheet](https://cdn2.hubspot.net/hubfs/2174119/Return%20Downloads/Factsheet-AXUS4-1.pdf#page=2) describes regression on local excess returns. [Exhibit 6.9](https://icc.illinois.gov/docket/P2020-0308/documents/297597/files/518850.pdf#page=18) and the [linked SBBI summary, PDF p. 8](https://fa.wellsfargoadvisors.com/accura-wa/mediahandler/media/311872/risk_and_volatility.pdf#page=8) give compound rates of 10.0% and 2.9% over 1926–2018. Their real equivalent is 6.89990%. The [index chronology](https://www.spglobal.com/spdji/en/documents/additional-material/milestones-timeline.pdf) confirms the 90-stock series in 1926 and the 500 in 1957.
- Lines 126–135. The subjects match [Koller et al., chapters 9–11](https://www.wiley.com/en-us/valuation-measuring-and-managing-the-value-of-companies-6th-edition-p-9781118874134), [Denev and Amin](https://www.wiley.com/en-us/the-book-of-alternative-data-a-guide-for-investors-traders-and-risk-managers-p-9781119601807), the [2017 source catalog](https://cpb-us-e2.wpmucdn.com/faculty.sites.uci.edu/dist/2/51/files/2018/05/JPM-2017-MachineLearningInvestments.pdf#page=28) and [Loughran and McDonald's survey](https://onlinelibrary.wiley.com/doi/abs/10.1111/1475-679x.12123). The [Conference Board](https://www.conference-board.org/pdf_free/economics/bci/BCI-Handbook.pdf?mod=article_inline#page=118) and [Michigan](https://data.sca.isr.umich.edu/fetchdoc.php?docid=24770#page=1) surveys cover both current conditions and expectations. [S&P Global](https://www.spglobal.com/market-intelligence/en/solutions/products/resources/pmi-faq) separates its forward-looking question from measures of business conditions. The word “proxies” matters here. Section 5.2 discusses crowding measures. These references support the examples of inputs and methods. They do not measure a persistent trading edge.
- Lines 147–150. [Mandelker and Rhee, Table 2](https://ripuc.ri.gov/sites/g/files/xkgbur841/files/eventsactions/docket/4929-NGrid-DR-DIV1-%28Part-2-of-2%29.pdf#page=162) gives 0.43, 0.38, 0.48 for the joint regressions in panels I–III. [Mensah, Table 4](https://ripuc.ri.gov/sites/g/files/xkgbur841/files/eventsactions/docket/4929-NGrid-DR-DIV1-%28Part-2-of-2%29.pdf#page=177) gives 0.769 and 0.610 for the three composite scores. [Gomes, Kogan and Yogo, Table 2A](https://web.mit.edu/lkogan2/www/Papers/GKY_2009.pdf#page=10) gives 0.72 and −0.05 for log growth in real sales against real durable expenditure growth, 1951–2007. [Campbell and Mei](https://people.stern.nyu.edu/jmei/where.pdf#page=10) give 1.122 and 0.853 for 1952–1987.
- Lines 174–193. [Gu et al., Table 13B](https://people.bu.edu/dhackbar/RFS-2018.pdf#page=35) confirms the 0.22 and −0.01 high-minus-low spreads. [Hamada, Table I](https://documents.dps.ny.gov/public/Common/ViewDoc.aspx?DocRefId=%7B01BF6C08-79BD-45B9-BDF2-2C414FB82BC9%7D#page=9) confirms 304 firms and mean betas 0.919 and 0.703. [Baker et al.](https://www.hbs.edu/ris/Publication%2520Files/Leverage%2520and%2520the%2520Beta%2520Anomaly_375b0691-6579-47d3-8184-01147bc726ce.pdf#page=1) report a negative association between leverage and asset beta. [Dechow et al., Table 5B, model 1](https://deepblue.lib.umich.edu/bitstream/handle/2027.42/47748/11142_2004_Article_5272372.pdf?sequence=1#page=20) gives adjusted $R^2=0.02$ for subsequent two-year beta. [Campbell, Polk and Vuolteenaho](https://dash.harvard.edu/entities/publication/73120378-a870-6bd4-e053-0100007fdf3b) support the growth-stock cash-flow news claim.
- Lines 206–228, 282, 354, 485–493, 569. [Bernstein](https://www.everand.com/book/106539228/Against-the-Gods-The-Remarkable-Story-of-Risk) gives the quoted Italian derivation. [Cont](https://www.finance.martinsewell.com/stylized-facts/dependence/Cont2001.pdf#page=1) and [Gabaix §6.1.1](https://pages.stern.nyu.edu/~xgabaix/papers/pl-ar.pdf#page=1) support the tail and higher-moment cautions. Finite variance is assumed. The [Bloomberg function](https://guides.lib.byu.edu/bloomberg/Beta), [Yahoo trailing beta](https://finance.yahoo.com/quote/BAC/), [SPY benchmark](https://www.ssga.com/us/en/individual/etfs/state-street-spdr-sp-500-etf-trust-spy?tab=overview) and [E-mini contract](https://www.cmegroup.com/trading/equity-index/report-the-big-picture-for-the-active-individual-trader.html) are identifiable. [Loan recalls](https://www.interactivebrokers.com/support/faq/content/overview-short-stock-buy-ins-1169378013) are possible. Exact hedge costs and margin require the actual contract terms. [Dijkstra](https://www.cs.utexas.edu/~EWD/transcriptions/EWD04xx/EWD447.html) supports the principle in the [1982 collection](https://link.springer.com/book/10.1007/978-1-4612-5695-3). The source checks also cover the [Pinto incident](https://law.justia.com/cases/california/court-of-appeal/3d/119/757.html), the [1997 announcement](https://www.wired.com/2011/05/duke-nukem-forever-finished/) and [2011 release](https://ir.take2games.com/node/15281/pdf#page=1), [Archilochus fragment 201 in West](https://www.cs.uky.edu/~raphael/sol/sol-entries/pi/1931), [Berlin's 1953 publication](https://isaiah-berlin.wolfson.ox.ac.uk/node/4460) and the [1973 Heinlein attribution](https://microseeds.com/dave/lazarus.html).

**Could not check directly.** The daily data cannot identify a population beta exactly, future alpha, investor compensation, the counterfactual return without lockdowns or a portfolio's capacity to survive a loss. No supporting manager-level records or hedge agreements accompany the brief. I did not reconstruct Axioma's internal factor-estimation process.

## Build errors and warnings

**Errors.** None. `latexmk -pdfxe APC_2nd.tex` returned 0 at the repository root. Latexmk reran BibTeX and reported the XDV and PDF current, with no new XeLaTeX pass required. The dependency records match the root, chapter, figure and shared files. The PDF has 338 pages. Chapter 3 is on pp. 21–45. Its 28 distinct reference targets and 19 distinct citation keys resolve.

**Chapter warnings.** One underfull vertical box, badness 1147, on p. 29. No overfull boxes, missing glyphs, undefined citations or unresolved references in the tour.

**Other build diagnostics.** The full log has 17 underfull horizontal and 23 underfull vertical boxes, including the tour's one. The log reports the microtype footnote patch, two unicode-math/mathtools command conflicts and Libertine Press Math bold and Mono italic font substitutions. Natbib reports three undefined Chapter 4 citations. BibTeX's six warnings cover those missing entries (`daniel1997`, `rohe2023`, `merton1980`), the unsupported entry type for `sec13f`, missing chapter/pages for `jurczenko2015` and simultaneous volume/number for `orwell1946`. MakeIndex reports conflicting encapsulations of “Information Ratio” on p. 129.

VERDICT: fix-first
Correct the cash treatment and the drawdown in the stress replay. Distinguish retrospective betas from information available at the time, and narrow the claims about realized PnL, residual covariance and hedging to what the calculations support.
