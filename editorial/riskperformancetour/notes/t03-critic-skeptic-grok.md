# Critic-skeptic — risk and performance tour — turn 3

Recomputations are in `t03-checks.py`, run on `output/BAC_KO_AXUS4_daily_returns.csv`. The regression tables, the January 2, 2018 print, the dollar-volatility arithmetic, the loss-quantile multipliers, and the stress-table dollars match the file at the printed precision. March 16's hedged loss is −$0.103M, which is −0.86 of the $119.4K volatility and prints as −$0.10M (−0.9σ). The items below are the sentences those numbers do not support.

### 3.1 · error · First Steps in Risk Decomposition — 73% of variance is not 73% of PnL

**Finding.** "Carrying 73% market variance means the market—not stock selection—will dominate their PnL" does not follow from the variance split.

**Evidence.** With the rounded inputs, market variance is $(195.6/229.2)^2 = 72.8\%$ of total variance. Excess PnL is opening dollar beta times the market return, plus the stock-specific piece. Dollar beta is $24.15M. On a day the market factor is flat, the market piece is zero dollars and the whole PnL is stock-specific. The separation-of-concerns section says that in those words. The same chapter's pair trade, a different book, already shows the two pieces of PnL need not even have the same sign: over 2018–2019 the market column is −$83.1K and the stock-specific column is +$87.4K. The 6.9% real total return is explicitly not a forecast of the market's excess return over cash, so the chapter has not supplied a mean that would make the market term dominate expected PnL either. Section `ssc:marketrisklimit` treats that choice as a Sharpe-ratio problem and works an example in which the variance allocated to the market is 10%.

**Change.** Say that the market accounts for about 73% of the variance of this book's PnL, and so for most of its volatility. Whether it dominates the PnL depends on the market excess return that is realized.

### 3.2 · error · Insight `ins:volatilityscale` — "volatility is (almost) all you need to manage risk"

**Finding.** The loss quantile is proportional to volatility only after the distribution is chosen. The sentence says that choice is a proportionality constant, and that the constant plus the volatility is almost all risk management requires.

**Evidence.** The appendix identity $\ell_p = \sigma k_p - \mu$ is right: given the mother distribution, the shortfall from the mean scales with $\sigma$. The table in the same insight shows that the constant is the decision. At a 0.1% tail the multiplier is $3.1\sigma$ under the normal and $5.1\sigma$ under a $t$ with 4 degrees of freedom (the unit-variance figures are 3.090 and 5.072). Two pages earlier the chapter defines path risk and gap risk as faces of risk that a scale factor does not determine. The next paragraph then counts, in this sample, 12, 9 and 14 three-standard-deviation days for the market, BAC and KO against 1.7 under the normal model, and says two portfolios with the same mean and volatility can have very different probabilities of a severe loss. The worst market day, −12.50%, is −10.1 sample standard deviations below the sample mean.

**Change.** Replace the sentence with the claim the rest of the section actually uses: once a distribution is chosen, volatility sets the scale of ordinary losses; choosing the distribution, and dealing with path risk and gap risk, is the rest.

### 3.3 · error · Lessons under Table `tab:stress_scenarios` — March 9 is not the Coca-Cola story

**Finding.** One explanation is asked to cover two different losses. The March 9 hedged loss is mostly Bank of America. The 24-day loss is mostly Coca-Cola. "Hedging works—dramatically" promotes one buy-and-hold path to a general result.

**Evidence.** Holdings are the hedged book, $10M BAC, $5M KO, −$14.15M market, and residuals use the 2019 betas 1.21 and 0.41. On March 9 the excess returns are market −8.12%, BAC −14.71%, KO −6.16%. BAC's residual is −4.89 percentage points, −$489K. KO's is −2.83 percentage points, −$142K. Of the −$631K hedged loss, $489K is BAC. Evaluated at the full-year 2020 betas instead, KO's March 9 residual is about +$9K: KO did not fall by more than a beta of 0.78 predicted. Over February 19–March 23 the compounded excess returns are market −35.49%, BAC −46.95%, KO −36.45%, and the hedged loss is −$1.496M. At the 2019 betas, KO's residual is −$1.095M and BAC's is −$401K, so the month does fit a Coca-Cola residual. Of the 21.9 percentage points by which KO exceeded the beta-0.41 prediction, moving the beta from 0.41 to the full-year 2020 estimate 0.78 accounts for 13.1 points. That 0.78 is estimated from 2020 including this crash; it is not a second fact sitting beside the crash. The 85% figure is the share of this path's loss that was the market factor: $1.496/10.066 = 14.9\%$ was left. The same table's March 9 row is a 5.3-sigma loss after the hedge.

**Change.** Split the two dates. Say March 9's hedged loss was BAC's residual. Say the month's was mostly KO's residual against the beta you would have used going in, and keep the 85% as a fact about this path rather than a lesson that hedging works dramatically.

### 3.4 · error · Simple Hedging — "$3.35M when 2020 arrived"

**Finding.** "When 2020 arrived and Table `tab:BACestimates2`'s betas shifted to 1.36 for BAC and 0.78 for KO, the zero-beta portfolio quietly acquired +$3.35M of net long dollar beta" describes full-year estimates as if they were known at the start of the year.

**Evidence.** The arithmetic $10\times 1.36 + 5\times 0.78 - 14.15 = 3.35$ matches the rounded full-year 2020 slopes (unrounded, $3.36M). A trailing year of daily regressions ending January 2, 2020 gives betas 1.211 and 0.408 and a dollar beta of about zero against the hedge sized on the 2019 table. Ending February 18, the day before the drawdown in the stress table, the same trailing year gives BAC 1.303 (interval 1.15 to 1.46) and KO 0.411 (interval 0.27 to 0.55). Dollar beta is +$0.94M. That KO interval excludes 0.78. The move from a defensive KO beta to 0.78 happens inside the sample that contains the crash.

**Change.** Call the $3.35M what it is: the gap between the hedge and the full-year 2020 fit, computed after the year is over. Give the beta in hand before the drawdown if the paragraph wants a drift that had already occurred.

### 3.5 · error · Simple Hedging — "almost doubled the stock-only GMV of $15M"

**Finding.** The stock positions do not change. Their gross market value is not doubled.

**Evidence.** BAC and KO stay at $10M and $5M, so stock gross market value stays $15M. The market holding goes from +$10M to −$14.15M. Total gross market value goes from $25M to $29.15M. That is a 17% increase in the book's gross market value, and it is 1.94 times the unchanged stock gross market value. The sentence says hedging did both: raised total gross market value from $25M to $29.15M, and almost doubled the stock-only gross market value.

**Change.** Say the stock gross market value stayed $15M and the hedge raised the book's gross market value from $25M to $29.15M.

### 3.6 · gap · Cash-flow duration — the cited fit explains almost none of beta

**Finding.** The price example is a discount-rate calculation. The evidence cited for its effect on beta is an adjusted $R^2$ of 0.02, and the prose does not say the effect is small.

**Evidence.** $100[(1.05/1.06)-1] = -0.943\%$ and $100[(1.05/1.06)^{10}-1] = -9.043\%$, which print as 0.94% and 9.04%. The footnote reports that longer implied equity duration predicts higher market beta with an adjusted $R^2$ of 0.02. In the same section the operating-leverage citations are asked to explain 38–48% and 61–77% of the variation in log portfolio betas. "The distinction matters for beta" sits between those and a fit of 0.02 with no remark on the difference. A mechanism can still move a single stock; the cross-section cited here does not show that duration is a reason BAC's beta differs from KO's.

**Change.** Keep the two present-value losses. Say in the prose that the cited cross-sectional fit is an adjusted $R^2$ of 0.02, so the example is a mechanism, not evidence that duration accounts for differences in beta of the size in the tables.

### 3.7 · gap · Table `tab:BACestimates` — "95%" after the chapter rejects the errors those intervals assume

**Finding.** The intervals match ordinary OLS. Calling them 95% coverage intervals does not, once the same chapter has shown that the residuals are not iid Gaussian.

**Evidence.** The 2018 intervals recompute from the daily file with the usual OLS standard errors and Student-$t$ critical values, as the footnote says. BAC's annualized alpha is −10.87 with interval [−43.3, 21.5]; KO's beta is 0.456 with interval [0.36, 0.55]. The asymmetry of the printed KO interval is rounding. Later in the chapter the 2016–2020 sample has several times as many three-standard-deviation days as the normal model, and market volatility itself runs from 0.45% a day in 2017 to 2.22% in 2020. Coverage of 95% is a statement about iid Gaussian errors. The qualitative conclusion is unaffected: the alpha intervals are tens of percent wide, and one year does not pin alpha down.

**Change.** Call them conventional OLS intervals. One clause is enough to say they are not 95% coverage statements under the distribution this chapter documents. Leave the conclusion about alpha and beta as it stands.

### 3.8 · gap · Where Does Alpha Come From? — "as we will see" in Section `sec:trading`

**Finding.** "Event-driven moves account for a substantial share of fundamental PnL" is presented as a result the performance chapter will show. That section states an unsourced range.

**Evidence.** Section `sec:trading` says the share of PnL around earnings varies by sector and by year, and that "indicatively" a manager can receive 25% to 50% of PnL from earnings-related bets. There is no table, no sample, and no source. The execution chapter's section on trading around events is empty. Earnings are also a narrower set than the event-driven moves named in the tour.

**Change.** Drop "as we will see," or attribute the range to later experience and limit it to earnings. Do not write it as a result the book establishes.

VERDICT: fix-first
The worked examples recompute from the daily return file; the damage is in the sentences that interpret them. A reader who keeps three lines — that 73% market variance means the market dominates PnL, that volatility is almost all you need to manage risk, and that the hedged book's March 9 loss was Coca-Cola — keeps three claims the chapter's own numbers contradict. The $3.35 million of dollar beta "acquired when 2020 arrived" is the full-year 2020 regression, not a beta in hand on January 2 or on the eve of the drawdown.
