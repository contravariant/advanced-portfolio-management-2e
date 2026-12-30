# Chapter 10 · mathematical review of `hedging-v1`

I checked both files against the book at `57fb4b4`. **H** denotes `chapter_hedging_wiley.tex` and **L** denotes `chapter_limits_wiley.tex`. Line numbers count LF as in the changelog. Pages are the printed pages of `APC_2nd.pdf`. Dollar amounts in the calculations are in millions unless marked K. I treat the invented inputs as assumptions and check their consequences.

The changes that most directly affect a trade are in 2.6–2.7, 2.14, 2.20 and 2.24–2.33. The restored market variance formula at L89 is correct. The numerical audit and build report follow the findings.

### 2.1 · clarity · §10.1, equation (10.1), p. 244, H25–32 — which PnL and which holdings

Equation (4.2), p. 75, multiplies today's **excess** returns by opening positions. With financing at the cash rate, a nonzero net investment also earns the cash rate times opening NMV in the passage back to gross PnL. Implementation costs are separate. Label the left side “today's excess PnL before costs,” specify beginning-of-day NMVs and loadings, and write $\beta_{1,1}$ for stock 1's loading on factor 1, as in Chapter 4. Then the last line follows by collecting the coefficient of each common return.

### 2.2 · error · Table 10.1, p. 245, H47–63 — the industry exposures cannot be exhaustive

Chapter 4's industry indicators sum to Country for every stock. Multiplying by signed NMVs preserves that identity. Software, Comm. Equip., Electronic HW and Semi HW sum to $131+154+329-33=581$ against Country of $1$. The IPO adds ten to both sides and preserves the discrepancy. Recover the missing $-580$ of net industry exposure and its risk contributions if this is an extract, or correct the source positions and regenerate both examples. If an instrument carries Country outside the stock partition, show its separate exposure. A different constraint on industry **returns** cannot change this identity. A trade in an individual industry also has to respect it.

### 2.3 · error · Table 10.1, p. 245, H58–63 — industry dollar volatility

The standard deviation of the sum cannot exceed the sum of the standard deviations. The four displayed lines give an upper bound of $1.31+1.54+3.25+3.36=9.46$, so `392` cannot be their dollar volatility in millions. Semi HW implies annual volatility $3.36/33=10.18\%$, versus about 1% for the other three. That difference calls for a source check but does not identify the bad cell. Verify the original units and decimal points and recompute the block from the covariance matrix. Neither 3.92 nor 0.33 follows from the page.

### 2.4 · error · Table 10.1 and §10.1, pp. 245–246, H41–76 — the variance shares use inconsistent totals

The two main groups are idiosyncratic and **factor**. Idiosyncratic plus total gives 185%. Within the 15%, the first block including Country sums to 7.30 and industry to 7.70, against 7.6 and 7.4. The proposed equal split of covariance cannot explain this. Each line then gets its covariance with the entire factor PnL, so adding the lines in a group gives exactly the group's contribution, including its share of cross-covariance.

With exposure $b_i$, factor covariance $\Omega$ and total variance $V$, use $b_i(\Omega b)_i/V$. Equivalently, multiply signed exposure by its marginal factor volatility and by the book's factor volatility, then divide by $V$. The printed marginals give $\sum_i b_i\,\mathrm{MCFR}_i/1000=5.46829$, consistent with 5.5. Normalizing those products to the displayed 15% gives 7.298 and 7.702. Use one convention throughout and recalculate after fixing 2.2–2.3. Drop the claim of insensitivity to covariance allocation. Two equal and opposite bets on identical returns have positive stand-alone variances and zero joint variance.

### 2.5 · gap · Tables 10.1–10.2, pp. 245–247, H35–107 — missing inputs for the risk report

The six displayed names give gross 315.1, net 17.9 and Momentum $-21.443$. The ellipsis allows other holdings, so these subtotals do not establish a scale error. There is no complete book, as-of date, loading matrix, factor covariance or vector of specific risks from which to reproduce the individual exposures, volatilities and stock marginals. Daily factor returns alone cannot supply these. Provide the underlying snapshot and attribution rule, or specify a consistent illustrative report and identify its given inputs. For a stock, its marginal is the sum of its loadings times the corresponding factor marginals.

### 2.6 · error · §10.1 and the IPO example, pp. 246–247 and 270, H78–82, L268–277 — signed changes and finite trades

Stand-alone dollar volatility is **absolute** exposure times return volatility. Keep the sign for PnL and covariance terms. Define MCFR in K of annual factor volatility per **positive** million of exposure or stock NMV. Covering Momentum moves $-320$ to $-310$. The linear change is $+10(-5.76)=-57.6$ K. With all other exposures fixed, the finite change from the printed inputs is about $-57.0$ K.

For current factor volatility $S$, marginal change $m$ in millions and stand-alone factor volatility $q$ of the trade, the new volatility is $\sqrt{S^2+2Sm+q^2}$. The IPO's four products give $m=-0.007$ exactly at printed precision. The **variance** change is $-0.077+q^2$. Above $q=0.2775$ the sign reverses. For illustration, $q=0.30$ would increase risk by 1.18 K. Call both dollar changes first-order estimates, replace “exact for small changes,” and reprice the combined exposures before claiming a decrease. The IPO covariance inputs are missing.

### 2.7 · error · Table 10.2 and Procedure 10.1, pp. 247–248, H84–117 — the five trades enlarge the short

To move Momentum toward zero from $-320$, trade NMV times loading must be **positive**. To reduce factor volatility locally, trade NMV times stock MCFR must be **negative**. For one million per printed action, in table order, Momentum changes by $-0.32,-1,-0.50,-0.25,0,-0.52$. All five active trades improve the second test and fail the first. **Buying NVDA** adds 1.20 of Momentum and reduces factor volatility by 0.12 K to first order. It is the one displayed name with a direction meeting both tests. Show that purchase subject to conviction and limits. Mark the other five as trade-offs or hold them. Simply reversing the five raises factor risk.

### 2.8 · gap · §10.1.1, p. 249, H124–125 — persistence, rotation dates and PM profitability

A long and a short with identical current style loadings can earn a positive spread. Positive stock selection alone implies no particular move in beta or Volatility. Even a rapid reversal need not enter the 12–1 signal immediately, since §5.5.1 skips the latest 20 sessions. State the condition that the long and short sides develop different relative characteristics. The factor series supports a Momentum fall of 14.22% in the first half of 2009, versus a gain of 5.19% in 2008 Q4. The §10.6 exposures give $-8.77$ and $+4.54$ of factor PnL respectively. Neither measures actual PM profits. Identify the books and dates behind that observation or qualify it as experience.

August 8–11, 2007 contains three sessions and Momentum totals $-1.33\%$. Table 10.6 uses August 6–9, four sessions and $-2.51\%$. December 1, 2018 and February 22, 2020 are also Saturdays. Identify calendar ranges as such and use the table's dates if the same replay is intended.

### 2.9 · error · §10.1.1, p. 249, H127 — ESG

“Environment, Governance and Sustainability” omits the social dimension. Expand ESG as “environmental, social and governance.” See the [Investor.gov definition](https://www.investor.gov/introduction-investing/investing-basics/glossary/environmental-social-and-governance-esg-investing).

### 2.10 · error · §10.1.1, pp. 249–251, H129–147 — the proposed constraints reintroduce nonconvexity

The display allows a positive lower bound on factor risk. Even with one exposure, $+1$ and $-1$ meet a unit risk floor and their midpoint fails. A GMV floor with free signs fails the same test. Use the **upper** factor-risk bound of §14.7 and specify each stock's permitted side $s_i$ first. For final NMVs $v_i$ satisfying $s_i v_i\ge0$, the GMV floor is the linear constraint $\sum_i s_i v_i\ge g$. The quadratic trade objective at H147 is squared idiosyncratic tracking-error volatility.

[Pardalos and Vavasis](https://doi.org/10.1007/BF00120662) address an indefinite quadratic objective with linear constraints. The citation needs a connection to the risk-floor problem or a narrower claim. The general difficulty is real. For example, $|v_i|\le1$ and $\sum_i v_i^2\ge n$ force all $n$ entries to be signs. Adding $\sum_i a_i v_i=0$ asks whether the numbers $a_i$ split into two equal sums. The fixed-side formulation avoids this issue.

### 2.11 · error · §10.2.1, Table 10.3 and Figure 10.1, pp. 252–254, L14–52 — what declines

L28 infers zero expected factor PnL from lack of selection skill. A passive market exposure can earn a premium, as §10.2.2 assumes. State the zero-mean assumption explicitly as in §9.6. For uncorrelated PnLs, write $p$ as a fraction. Then $\mathrm{SR}=\mathrm{IR}\sqrt p+\mathrm{SR}_{F}\sqrt{1-p}$, where the second Sharpe is on the signed factor PnL. With that term zero and fixed positive IR, $1-\sqrt p$ is the **shortfall of Sharpe relative to IR**. Change the “IR degradation” heading. IR itself stays fixed.

The five-point rule is local near 100%. From 80% to 75% the relative loss is $1-\sqrt{75/80}=3.18\%$. At a fixed volatility budget expected PnL falls in the same proportion. Lower Sharpe alone does not determine leverage. At a 10% volatility budget and 2% volatility per dollar of gross, leverage stays at five for either Sharpe 1 or 2. Specify the loss constraint of (13.3) if referring to maximum leverage. For a return target (13.2) gives the opposite direction for minimum leverage.

### 2.12 · clarity · §10.2.1 and takeaway 6, pp. 255 and 282, L60–63, L492 — the direction of the limit

“Hard to argue against a $p$ lower than 75%” endorses going lower. The next sentence assumes a value above 75%. The takeaway says both “don't go below 70%” and “almost never below 50%.” No threshold follows from the curve alone. State which is a target, which a review threshold and which, if any, a hard floor. If the aim is at least 75%, the argument is **against going below** it. Align the takeaway with the author's choice.

### 2.13 · gap · §§10.1–10.2 and 10.5–10.6, pp. 244–245, 253–262 and 273–276 — estimates of practice

The supplied data record factor returns. They cannot establish the following frequencies, costs or skill distributions.

- H23, H33, L73–78 and L352 give breadth cutoffs or typical books (50 names, 10–15 factors for 80–150 stocks, 100 for 1,000, monitoring at most ten, easy neutrality above 20, a 1,000-name/1.5 Sharpe threshold and the typicality of the six exposures). These work as examples or judgments.
- L28, L56–58 claim negligible factor skill for most PMs, hedging costs above 5% of PnL, typical model differences of 5–10 points and claims of 5% improvement. Specify the PM sample, incremental cost denominator, common portfolios and dates, or the vendor metric as applicable.
- L112–114, L146–148 and L153–158 mention funds allowing 40%, liquidity measurement windows, nearly half of theses failing, most CPRs at or below one and none above two, and a 1% annual Short Interest forecast. §11.3.1 discusses how to assess sizing. It supplies no such CPR distribution. Date the forecast and identify the proxy, or label the 1% annual and 1% weekly moves as a stress illustration.
- L310, L313, L332–333 assert how common ownership limits are, hours per week, daily frequency, tool requirements and cost savings exceeding the extra capital cost. A larger feasible set can lower the optimized trading cost. That does not measure the net saving after funding and borrow.

Give a source or a defined calculation for each claim retained as empirical. Otherwise identify experience, assumptions and recommended limits separately.

### 2.14 · error · §10.2.2, pp. 256–257, L80–106 — one variance share and two different GMV ratios

**Keep L89.** With uncorrelated sleeves and unconstrained scaling, §14.3.1 allocates dollar volatility in proportion to Sharpe. Let $S_p,S_m$ be core and market Sharpes, $\sigma_p,\sigma_m$ the volatilities per dollar of gross, and $g_p,g_m$ the two gross amounts. Then

$$
\frac{\text{market variance}}{\text{total variance}}=\frac{S_m^2}{S_p^2+S_m^2},\qquad
r=\frac{g_m}{g_p}=\frac{\sigma_p}{\sigma_m}\frac{S_m}{S_p},\qquad
\frac{g_m}{g_p+g_m}=\frac{r}{1+r}.
$$

The first GMV display agrees. The second inverts the Sharpe ratio and keeps the total denominator, giving 60%. With the printed inputs $r=1/15$ and the share of total is $1/16=6.25\%$. Correct both parts of the second display, change the undefined subscript $w$ to “port,” and specify that gross amounts add before netting overlapping positions. Treat “nearly uncorrelated” as the zero-correlation approximation.

### 2.15 · gap · §10.2.2, pp. 256–258, L73–80 and L105–109 — what justifies neutrality

For uncorrelated equal-volatility residuals and signed weights $w_i$ normalized to unit gross, portfolio volatility is $\sigma_{\rm stock}\sqrt{\sum_i w_i^2}$. The $1/\sqrt n$ expression additionally needs equal absolute sizes. Those assumptions give 0.632% for 1,000 names and about 1.04% market GMV at core Sharpe 2. Equal volatilities alone allow a concentrated book.

For positive market Sharpe the frictionless optimum remains positive at every finite core Sharpe. Give the cutoff as a practical tolerance or mandate. Define neutrality by market beta, since zero net dollars can still leave beta. Equal and opposite dollar betas in two sleeves cancel. Requiring neutrality in each is a separate policy choice.

### 2.16 · error · §10.2.3, pp. 258–261, L112–114 and L148 — diversification and sizing units

Independence alone makes variances add. Two independent unit-risk bets of unchanged size have risk $\sqrt2$. To obtain the stated reduction hold gross fixed and split it across comparable risks. Sign prediction alone does not equalize expected payoff or risk. State comparable accuracy, payoffs, uncorrelated returns and equal volatility before recommending equal dollars. A fixed dollar cap and a fixed dollar-volatility cap coincide only for equal volatilities. At 60% versus 30%, the second cap permits half the dollars, exactly as §10.4 uses. Identify that as the risk-based alternative of §7.3.

In the liquidity calculation use ADTV throughout (`ADTC` is undefined). Two days of volume is $20/10$. Fifty sessions assumes constant volume and participation **at** 4% every session. At that volume, a maximum participation of 4% gives a minimum time of 50 sessions.

### 2.17 · error · §10.2.3, pp. 259–260, L114–126 — the denominator of the conviction ratio

An ex-ante Sharpe requires expected PnL in the numerator. L114 substitutes one realized outcome. Define $\alpha_h$ as the expected average side-adjusted idiosyncratic return of the selected five, with a short contributing minus its stock's idiosyncratic return. Define $\alpha_\ell$ as the same expectation over **all 100**, including the five. For equal absolute positions and uncorrelated common-volatility residuals, dollar volatility is $\mathrm{GMV}\,\sigma/\sqrt n$ and Sharpe is $\sqrt n\,\alpha/\sigma$. The break-even multiple of the positive all-name average is $\sqrt{100/5}=4.472$.

If “low conviction” means only the other 95, their average $a$ gives the full book $(5\alpha_h+95a)/100$. Then the comparison requires $\alpha_h>(1+\sqrt{20})a$, or 5.472 times $a$ for positive $a$. Pick the all-name definition for the printed arithmetic and use realized samples to estimate the expectations.

### 2.18 · error · §10.2.3 and Table 10.4, p. 260, L123–146 — break-even versus a feasible limit

The generalization leaves an open parenthesis and changes “universe” to “portfolio.” Let $N$ be coverage, $c$ a fraction of GMV and $n$ the number actually held. The cap implies $n\ge\lceil1/c\rceil$. Comparing equal-size books at the continuous approximation $n=1/c$ gives $\alpha_h>\alpha_\ell\sqrt{Nc}$ and $c_{\rm break}=\mathrm{CPR}^2/N$. A 4.5% cap needs at least 23 names. The comparison is conditional on the selected set's alpha and does not optimize arbitrary unequal weights.

For CPR below one the formula is infeasible as a fully invested cap. At 0.8 and $N=100$ all names at the cap reach only 64% of GMV. Say the comparison then provides no case for concentration. At $N=20$, a 50% share of GMV requires CPR $\sqrt{10}=3.16$, beyond the text's own ceiling of two. With CPR two the corresponding limits are 20%, 4% and 2% for 20, 100 and 200 names. Use GMV consistently. A fraction of investor capital also requires leverage.

### 2.19 · clarity · §10.2.4, p. 261, L152 — 65 free choices

Each independent equality removes one degree of freedom. Fifteen such constraints on 80 unconstrained positions leave 65 free dimensions. All 80 positions can still be held. Replace “a portfolio of 65 assets” with “65 degrees of freedom if the 15 constraints are independent, before other restrictions.” Dependent constraints such as Country plus all industries illustrate why rank matters.

### 2.20 · error · §10.2.4, p. 262, L153–158 — the sign of a loss and the side of the bet

A positive loss tolerance divided by $-5\%$ produces a negative upper bound. Even if the loss is a signed return, that downward stress protects only a long. Let $\ell>0$ be the tolerated loss as a fraction of GMV, $-d$ a down shock and $+u$ an up shock with $d,u>0$. Requiring PnL of at least $-\ell\,\mathrm{GMV}$ in each gives

$$
-\ell/u\ \le\ b/\mathrm{GMV}\ \le\ \ell/d.
$$

For example, a 1% budget against a 5% fall and 10% rise gives $[-10\%,+20\%]$. Check run-ups for shorts as Table 10.7 does. A bound on total factor risk need not force each exposure low when correlated exposures offset one another.

### 2.21 · error · §10.3 and §10.6.1, pp. 263 and 275, L163–170 and L341 — what the model misses

An unlisted risk need not go wholly into idiosyncratic returns. Write a theme return as the part predicted by the model factors plus a remainder. An index hedge can offset the first part. If the theme exactly follows the index, there is no remainder. Restrict “a factor basket is of no help” to the component orthogonal to the available factor returns, as in §9.5. Use that remainder for the regressions and scenario shocks. A characteristic can define a separate custom factor only if it adds variation beyond the existing loadings (§14.5).

### 2.22 · gap · §10.3.2, pp. 264–265, L180–203 — when 85% becomes 73%

The arithmetic checks. The first unsupported step is that the model **already counted** exactly the six stand-alone theme variances. Assume its specific variances are the correct marginal variances over the same horizon, the common residual theme is orthogonal to the factors, and the remaining stock shocks are uncorrelated with it and one another. For signed theme exposures $x_i$, replace $\sigma_T^2\sum_i x_i^2$ inside the 169 by $\sigma_T^2(\sum_i x_i)^2$. This replaces 18.0245 by 25.6198. Under those assumptions 72.99% is genuinely stock-specific. Without them 73% is an illustrative estimate.

The $1/n$ result holds for equal, same-signed exposures. Concentration alone does not give a small correction. Two opposite exposures cancel the common risk entirely while the model counts both squares. Limit the generalization accordingly. The loss of 2.109 on a 5% move is the theme contribution, conditional on the other lines.

### 2.23 · gap · Insight 10.2 and Procedure 10.2, pp. 265–268, L208–215 and L228–246 — specify the trade being regressed

Completing the square leaves $\sigma_g^2(x-\rho\sigma_P/\sigma_g)^2+(1-\rho^2)\sigma_P^2$. This proves the bound for **one fixed linear position** in the specified instrument, with signed dollars sold and nonzero volatility. If $P$ is just the theme PnL, the percentage removed is relative to that component. For total variance use total PnL. The regression of dollar PnL on return gives dollars. The regression of theme **return** on instrument return gives the dimensionless beta to multiply by exposure.

Use the instrument **after** its offsetting trades. For example, if the basket earns $T+F$ for independent unit-variance theme and factor returns, the slope of $T$ on the basket is $1/2$. With $F$ offset the slope is one. Estimating on the raw instrument and then neutralizing it changes the hedge. Specify the net package, including any residual risk and overlap, or fit the instruments together.

### 2.24 · error · §10.3.3, pp. 265–266, L217 — overlapping stocks do not imply a full minimum-variance hedge

Equation (14.48), p. 350, uses the inverse residual-covariance construction on independent factor columns and a slack hedge budget. It needs the covariance between the core's residual PnL and the hedge's residual PnL. The same universe alone does not give that identity. With two unit loadings, factor variance one and independent specific variances 1 and 9, hold stock one and sell an equal-weight basket. The best amount is $(1+1/2)/(1+10/4)=3/7$, although the full exposure is one.

I also used Chapter 4's own ten-stock portfolio. For the three ordinary least-squares portfolios of episode 5, minimizing total variance gives signed sales $(9.910,-23.721,86.839)$ versus the exposures $(10,-25,87.5)$. With inverse specific-variance weights the full offset is optimal. State those conditions and use (14.47) otherwise. The printed 0.33 for Value is correct for an isolated exposure hedged by one unit-loading instrument with unrelated noise. ETFs and bank baskets require an actual covariance check. More names help when they spread the weights and the residuals diversify.

### 2.25 · error · §10.3.3, p. 266, L219 — trading in order can reopen a hedge

A long-only 30 basket in one country does add 30 to Country. But a later trade can undo an earlier hedge. Start with exposures $(1,0)$ and instruments loading $(1,0.5)$ and $(0.5,1)$. Sell one of the first, then buy half of the second. This leaves $(0.25,0)$. Selling $4/3$ and buying $2/3$ jointly clears both. Restrict a single pass to cases where subsequent trades leave previously hedged exposures unchanged. Otherwise solve jointly even for two instruments and check the final exposures and risk. Exact neutralization and minimum total variance can differ as in 2.24.

### 2.26 · gap · §10.3.4 and Procedure 10.2, pp. 266–268, L224 and L244 — the standard error uses residual volatility

Section 3.12 uses the regression residual standard deviation divided by the square root of the sum of squared deviations of the regressor. With stable independent errors of common variance this is approximately the **post-theme** residual volatility divided by theme volatility and $\sqrt n$. The stock's original idiosyncratic return is the dependent variable. Its entire volatility includes the very theme being fitted.

For holdings $a_i$ and slope errors $e_i$, the portfolio error is $\sum_i a_i e_i$. The sum of squares in step 3 assumes uncorrelated errors, an assumption the procedure drops. Include it there. With common estimation dates a simple alternative is to regress the residual PnL of today's fixed holdings on the theme and use that slope's standard error. This retains the cross-stock terms.

### 2.27 · gap · §10.3.4, pp. 264–268, L201, L224 and L237 — the two risk scales

If all six standard errors of 0.15 come from the preceding 400-day, 12% example, the implied annual residual volatility is $0.15(0.12)\sqrt{400}=36\%$ for each name. The six alone then have residual dollar volatility $0.36\sqrt{26{,}527.23}=58.63$, already above 13 for the entire book. With 151 of residual variance available after removing the theme, the exposure standard error under the same assumptions is at most $\sqrt{151}/(0.12\sqrt{400})=5.12$, versus 24.43. The same rule would then buy at least 41.56 of a unit-beta basket.

The 36% calculation can stand as a separate stock illustration. To keep the 28 purchase, explicitly make 0.15 a separate uncertainty assumption, for example a stress on beta stability, independent of the 400-day calculation. Alternatively use mutually consistent residual volatilities and sample length and recompute the trade.

### 2.28 · error · Equation (10.2), Insight 10.3 and Procedure 10.2, pp. 267–268, L224–246 — use the magnitude of the statistic

The definition gives $t=\hat b/s=-42.18/24.4308=-1.727$. It is “below one,” so the literal procedure prescribes **no hedge** on its own example. Keep the sign on the exposure and use zero for $|\hat b|\le s$, otherwise $1-s^2/\hat b^2$. This handles a zero estimate without division and gives a full hedge for an exact nonzero exposure. Equivalently, when $s>0$ use the cutoff $|t|\le1$. Label the printed 1.73 as $|t|$. With a unit-beta net basket the signed purchase is $-0.66452(-42.18)=+28.03$, leaving $-14.15$.

### 2.29 · error · Insight 10.3, p. 267, L228–234 — the optimum and the estimated rule

Write $\hat b=b+e$ with mean-zero error of variance $s^2$ independent of the future centered theme return. For **fixed** $y$, the exposure left is $(1-y)b-ye$. Its expected square is $(1-y)^2b^2+y^2s^2$, minimized at $y^\star=b^2/(b^2+s^2)$. Unbiasedness is needed for $E[\hat b^2]=b^2+s^2$. Mere zero correlation with the return does not factor the squared terms. The “half” result at $|b|=s$ is correct for the fixed fraction.

Replacing $b^2$ by $\hat b^2-s^2$ makes $y$ depend on the error observed in that sample. Call the truncated result a **plug-in rule**, use $\hat y$ for it and reserve the star for the fixed optimum. For example, let $b=0$, $s=1$ and errors be $-2,0,+2$ with probabilities $1/8,3/4,1/8$. The rule trades a fraction 0.75 on the two tails, leaving expected squared exposure 0.5625 versus zero without trading. For a noisy instrument with return $g$, let $T$ denote the theme return. If the estimation error is independent of both future returns, the optimal fixed multiplier on $\hat b$ is $y^\star\operatorname{cov}(T,g)/\operatorname{var}(g)$ for the isolated theme. A total-book hedge must also count any covariance of $g$ with the remaining PnL.

### 2.30 · error · Procedure 10.2, p. 268, L242–246 — recalculate after stock trades

Step 5 trades the stocks and then uses quantities calculated before those trades. Halving both the ADBE long and the INTC short changes exposure to $-19.47$, standard error to 17.17 and $|t|$ to 1.134 under the stipulated errors. The purchase becomes **4.33**. Using the old 28.03 would turn the net exposure positive. Repeat steps 3–4 after each set of stock changes, apply the cutoff to the remaining exposure and check the book after the basket and its factor offsets.

### 2.31 · gap · §§10.4–10.4.1, pp. 269–270 and 272, L251–261 and L294 — which inputs exist on listing day

An issuer can have operating history but no listed return history. Country and industry may be known and a prospectus can supply some accounting inputs. Growth in Chapter 5 uses five years of data and analyst forecasts. Valuation needs a price, and a standardized loading needs the reference cross-section. Neither the complete history nor those forecasts follow from listing. Separate observed inputs from peer imputations and state which price is used. Treat zero Momentum and the highest peer volatility as provisional choices. A year describes Chapter 5's medium-term signal (250 days excluding the latest 20), whereas short-term momentum uses the last month. Use each model's history requirement.

### 2.32 · gap · §10.4.2, p. 271, L283–289 — the peer prior and the regression

For a fixed peer basket with weights $a_i$ summing to one, the identity is $\sum_i a_i\beta_i=\operatorname{cov}(r_{\rm basket},r_{\rm basket})/\operatorname{var}(r_{\rm basket})=1$. An ordinary mean works for equal weights. Two independent equal-variance peers weighted 75/25 have betas 1.2 and 0.4, with simple mean 0.8. The new stock is outside the identity. State the weights and use one as a prior judgment about a comparable issuer.

If the true IPO beta has mean one and variance $\tau^2$ about that guess and an unbiased regression has independent error variance $s^2$, the mean squared error of the blend is $(1-w)^2\tau^2+w^2s^2$. Thus $w=\tau^2/(\tau^2+s^2)$. Using peer dispersion to estimate $\tau$ is an assumption. The 60% **peer-regression residual** is a separate input from the 60% **multifactor specific risk** on day one. For example, at fitted beta 1.6 and basket volatility 25%, a 60% residual implies about 72.1% total stock volatility for those regression moments. Specify that the day-60 inputs are a new illustration, the beta is stable over the estimation period and NMV remains 10. The hedge amounts are targets for the basket position.

### 2.33 · error · Procedure 10.3, pp. 270–272, L280 and L299–301 — the cap and the two hedges

Multiplying the ordinary limit by $30/60$ gives a **maximum**. Use the smallest of the desired holding, actual allocation and applicable risk, liquidity and event-loss limits. Compare the IPO at its cap with a typical stock **at its own cap**.

Step 4 offsets the factor changes and then shorts peers. With matching loadings the IPO adds $(10,8,10,10)$ in table order and the first 10 of peer shorts removes exactly that vector. Also offsetting the original vector leaves $(-10,-8,-10,-10)$ relative to the old book. Compute the peer trade first or solve jointly, then hedge only remaining unwanted exposures. Recalculate risk including the peers' own residuals. At day 60 adjust an unchanged 10 short by another 3.75 to reach 13.75. A one-basket hedge removes the fitted projection and can leave other common risks.

### 2.34 · clarity · §§10.4–10.4.3, pp. 269–272, L253, L280 and L292–294 — scope of the IPO evidence

[Field and Hanka](https://pages.stern.nyu.edu/~eofek/PhD/papers/FH_The_JF.pdf) report 1,948 US lockups in 1988–1997, typically 180 days, a 40% increase in average volume and a three-day abnormal return of $-1.5\%$. Attribute the averages to that sample. A trading restriction on insiders does not determine the number of shares that trade. Check the actual agreement for the date and affected holders. [Rock](https://www.sciencedirect.com/science/article/pii/0304405X86900541) models adverse selection in allocations to uninformed investors. Frame full allocation as a possible stress, without promising a particular fill.

The 3 loss exceeds 3.5 daily specific volatilities of the **pre-IPO** book ($3\sqrt{252}/13=3.66$). Relative to the expanded book before peer hedging it is $3\sqrt{252}/\sqrt{205}=3.33$. Keep the original comparison explicitly tied to Table 10.1.

### 2.35 · error · §10.5 and takeaway 7, pp. 273–274 and 282, L313–316 and L496 — “perfect” hedges

A separately booked overlay can preserve the PM's instructions but change actual holdings. Section 14.8's two-stock example turns $(1,0)$ into $(1/2,-1/2)$ and still has variance $1/2$. Its constraint can also prevent full factor cancellation. Distinguish unchanged core instructions from combined positions. Describe automated hedging as seeking exposures within specified limits subject to cost, size and feasibility, and check residual risk. If unchanged net holdings in core names are required, exclude trades in those names explicitly.

### 2.36 · error · §§10.6–10.6.3, pp. 275–281, L336, L352, L403–406 and L430–458 — what a replay measures

A scenario need not assign probabilities or use a forecast covariance. “Takes none” contradicts the use of model exposures, historical factor returns and optional correlations. With exposures fixed at $b$, cumulative factor PnL is $b^\top\sum_t f_t$. This explains the sums in Tables 10.5–10.7 and is different from compounding a market investment. Label the losses, “lowest total PnL,” and “book's worst” as the **fixed-exposure factor contribution**. Stock-specific PnL, changing positions and costs can change even the sign of the total.

For any window the sum of the individual minima is at most that window's sum. Thus 8.42 is an upper bound on loss for these factor exposures and sampled windows only. The five **end dates** fall in three years, with one window starting in 1999. A scenario loss cap on a positive budget $D$ is $b^\top f\ge-D$ with signed scenario returns $f$.

### 2.37 · clarity · §§10.6.2–10.6.3, pp. 276–280, L374, L403, L420 and L450 — comparable correlations

The 2016 raw daily correlation of Market Sensitivity and Medium-Term Momentum is $-0.4834$. Table 5.1, p. 111, divides each return by its preceding 63-day volatility. Its full-sample figure is $+0.0219$. Compare like with like, either 2016 raw $-0.4834$ versus long-run raw $-0.0835$, or scaled $-0.4270$ versus $+0.0219$. The sign and size of the 2016 contrast survive. Keep the shared cause a hypothesis as in Insight 10.4. Simultaneous losses in 2009 establish co-movement but cannot identify “the same reason.”

### 2.38 · error · §10.6.3, p. 280, L448 — twenty-day volatility and the worst loss

The daily sample standard deviation is 0.191442. Multiplication by $\sqrt{20}$ gives 0.85615 **assuming zero serial covariance**. The first daily autocorrelation is 0.1178. The variance of a 20-day sum contains the additional terms $2\sum_{k=1}^{19}(20-k)\gamma_k$, where $\gamma_k$ is the covariance at lag $k$. The sample standard deviation of the very same 5,680 overlapping twenty-day PnLs in the search is **1.12572**. The 5.53248 loss is **4.91 times** that volatility. The result survives dropping overlap. Across the 20 possible starting offsets, nonoverlapping windows give standard deviations from 1.077 to 1.217. Use about 1.13 and 4.9, or explicitly label 0.86 and 6.46 as square-root-of-time benchmarks. These are loss magnitudes divided by a volatility, without centering.

### 2.39 · error · §10.6.3 and Procedure 10.5, pp. 280–281, L452 and L460–461 — count each shock once

The vendor may omit the IPO, but §10.4 has already added its exposures manually. If Country rises 10%, other factors are flat and the 10 IPO falls 30% **in total**, the factor line already contains $+1$. Adding the stock's full $-3$ gives $-2$ for the position. Instead add the residual return $-30\%-10\%=-40\%$, giving $+1-4=-3$. Equivalently remove the name from all modeled lines and apply its full return once. Use residual theme returns and subtract any theme component too if the stock participates.

State which book is being stressed. A 15% theme rally costs 6.327 on the original exposure and about 2.12 after the illustrated purchase, assuming the net basket tracks the theme. Include the peer short and factor offsets if the scenario is post-hedge.

## Numerical audit

I ran [the read-only Python check](t02-critic-math-codex-check.py) with `--quality`, using the tagged tables and figure, the 23 yearly files in `../../factordata/` and the local AXUS4-SH archives for the stock checks. The tests use signed positions, percent returns divided by 100, inclusive dates and constant exposures. Table PnLs multiply **displayed** returns. Small differences from full-precision sums are rounding.

**Reproduced to the chapter's precision**

- Tables 10.1–10.2, p. 245 and p. 247. From the two given component volatilities, total volatility is 14.116 and the shares are 84.82% and 15.18%. The script checks each line against the marginals and prints the implied volatilities. The square-root divisors are 3.464, 7.211 and 15.875 under time scaling. Half of 3.11 is 1.555. The six stock sums and all trade signs are in 2.5–2.7.
- Example 10.1 and Table 10.3, pp. 252–253. The variance cap is 20 in squared millions and the volatility cap is 4.472. The five shortfalls are 2.53%, 5.13%, 7.80%, 10.56%, 13.40%. I recovered the axes from the ticks in `figures/sharpedecay.pdf`. All 1,000 vertices of Figure 10.1, p. 254, agree with $100(1-\sqrt p)$ to within 0.008 PDF point. The guides are at 75% and 13.397%.
- Market variance shares at core Sharpes 1.5, 2 and 3 are 10%, 5.882% and 2.703%. The GMV shares from the first formula are 6.25% and 1.043%. Table 10.4's nine continuous break-even percentages by row are $(2,4.5,8)$, $(1,2.25,4)$, $(0.667,1.5,2.667)$. The 2.2 display is consistent with ties-to-even rounding. See 2.16–2.20 for liquidity, concentration and exposure limits.
- Example 10.2, p. 264. The products are $(-24.66,-3.96,9.55,-8.35,6.00,-20.76)$, sum $-42.18$, annual theme volatility 5.0616. The individual volatilities are 2.9592, 0.4752, 1.1460, 1.0020, 0.7200 and 2.4912. The rounded squares in the footnote sum to 18.033. Using full precision gives variances $(30.25,25.6198,150.9755)$, total 206.8453, volatility 14.3821 and shares $(14.624,12.386,72.990)\%$. The printed 25.60 comes from squaring 5.06. Eleven of the 14 displayed factor lines have shares below 1%.
- Insights 10.2–10.3, pp. 266–268. Correlations 0.9 and 0.5 remove 81% and 25% of variance, or 56.41% and 13.40% of volatility. The first leaves 43.59%. Chapter 4's Value noise is 0.570925% daily and the isolated hedge fraction is 0.32925. Squared NMVs sum to 26,527.23, root 162.8718. The assumed slope error gives 24.4308. Magnitudes 4 and 2 give 93.75% and 75%. See 2.26–2.30 for the statistical qualifications and actual trade.
- Example 10.3 and §10.4.2, pp. 270–271. The four exposures go from $(1,-124,-56,131)$ to $(11,-116,-46,141)$. The linear changes in K are $(-3.7,-17.6,-10.3,24.6)$. The new stock contributes 6 of specific volatility. With unrelated specific returns the variance becomes 205, volatility 14.318 and IPO share 17.56%. The limit scales by 0.5. The regression standard error is $2.4/\sqrt n$. Since $(2.4/0.4)^2=36$, $w=n/(n+36)$ gives 0.500, 0.625 and 0.8741 at 36, 60 and 250 sessions. The blended beta is 1.375. Shrinking this estimate toward one and the theme estimate toward zero are compatible under the different stated beliefs.
- Table 10.5, pp. 276–277. I get 16 sessions, Country +10.311% summed, Market Sensitivity $-4.258\%$ in 2015 and the reported correlation in 2016. On December 31, 2015 the estimation universe has 3,177 names. The equal-weight top and bottom Momentum deciles of 317 each give Market Sensitivity $-0.82878$ for one dollar per leg. CHK and SDRL were in the bottom decile. Their closes rose from 1.78 and 1.63 on February 11 to 5.23 and 6.06 on March 7. Chapter 5 uses the individual lows, giving +229% and +272%. As a check on Insight 10.4, at the 26 quarter ends from 2014 Q1 through 2020 Q2 plus August 25, 2020, the high-minus-low Profitability decile had lower Market Sensitivity on 24 of 27 dates and lower Volatility on 27 of 27. These are descriptive checks on that sample.

| Fixed-exposure replay | Sessions | Sum of printed lines | From unrounded daily inputs |
|---|---:|---:|---:|
| Table 10.5, Feb 12–Mar 7, 2016 | 16 | −2.990 | −2.98945 |
| Table 10.6, Sep 2–Nov 20, 2008 | 58 | +9.280 | +9.27928 |
| Table 10.6, Mar 10–May 8, 2009 | 43 | −10.905 | −10.90757 |
| Table 10.6, Aug 6–9, 2007 | 4 | −1.700 | −1.69955 |
| Table 10.7, separate worst windows | 20 per factor | −8.422 | −8.41990 |
| Table 10.7, Mar 9–Apr 3, 2009 | 20 | −5.533 | −5.53248 |

The script verifies every return, exposure, line PnL and total in Tables 10.5–10.7. Of 5,699 sessions from January 2, 1998 through August 25, 2020, there are 5,680 twenty-session windows. The five adverse extremes in table order are +13.31% (May 3, 2001), +8.59% (June 15, 2020), −7.69% (April 14, 2000), −2.17% (January 25, 2000) and +5.32% (January 29, 2001). None is attained in the joint worst window. The rebound's six-line loss is 2.28 times its 4.776 Momentum loss. Scaling by $6/11.94=0.50251$ gives $-5.480$ versus $-2.4$ on Momentum alone. The handoff's five-session alternative also checks, June 2–8, 2020, $-3.772$.

**Failed as stated.** The industry identity and volatility, attribution subtotals, joint trade test, second GMV formula, unrestricted cap interpretation, signed hedge cutoff and empirical twenty-day volatility fail for the reasons above. The 28 purchase reproduces only with the magnitude cutoff and the assumed uncertainty. The IPO's $-7$ K and the twenty-day 0.86 reproduce as approximations with the qualifications in 2.6 and 2.38.

**Source checks and limits.** The inputs missing for Tables 10.1–10.2 and the PM and vendor claims are in 2.5 and 2.13. The theme betas, theme volatility, error inputs, IPO peer estimates, allocation and hypothetical shocks are stipulated. I tested their arithmetic. The six factor series cannot estimate them. No transaction histories establish actual hedge costs, price impact or PM outcomes. I verified the published IPO figures against the paper, without replicating its microdata.

[Wiley confirms the DOI for Ederington](https://onlinelibrary.wiley.com/doi/abs/10.1111/j.1540-6261.1979.tb02077.x) as `10.1111/j.1540-6261.1979.tb02077.x`. The minimum-variance result is derived independently in 2.23. The brief's [*Elements of Quantitative Investing*, §12.3](https://www.wiley.com/en-us/the-elements-of-quantitative-investing-p-9781394265466), local `ch_hedging.tex` lines 125–171, gives the adverse hedge experience and the truncated rule. Its intermediate quadratic uses $-y b^2$ where the change in squared true exposure is $(-2y+y^2)b^2$. Use the chapter's fixed-fraction expansion with 2.29's qualifications. The same source tree's `ch_statsmodels.tex` around line 783 supports imputing new-stock loadings from characteristics.

## Build

**Errors.** `latexmk -pdfxe APC_2nd.tex` from the root returned 0 and reported the targets up to date. I checked `APC_2nd.log` and the rendered text. The PDF has 415 pages. Chapter 10 spans printed pp. 243–282, 40 pages. No compile errors.

**Warnings in the unit.** Four undefined citation occurrences for three keys, `ederington1979` on p. 265, `field2001` on pp. 269 and 271, and `rock1986` on p. 270. All three entries are in the changelog and absent from the shared bibliography. There were no unresolved internal references or overfull boxes in the unit. L has four underfull vertical boxes on pp. 262, 268, 269 and 270, and three underfull horizontal boxes, two on p. 274 and one on p. 282. H has none.

**Other warnings.** Undefined `tab:stress_scenarios` on p. 63 outside this unit, seven overfull and 54 additional underfull boxes elsewhere, `unicode-math` and `mathtools` command warnings, and an upright substitution for the unavailable Lucida Sans Typewriter italic.

VERDICT: fix-first
The trade directions, hedge cutoffs and overlap rules can put on the wrong positions. The historical tables reproduce, but the risk decomposition, market allocation and twenty-day volatility need correction before the examples can guide a live decision.
