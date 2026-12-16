---
title: "Diversification: what it buys, what it costs, and when sizing earns its keep"
subtitle: "Research analysis for Advanced Portfolio Management, second edition"
date: "4 September 2026"
lang: en-US
fontsize: 11pt
geometry: margin=1in
mainfont: texgyrepagella-regular.otf
mainfontoptions:
  - BoldFont=texgyrepagella-bold.otf
  - ItalicFont=texgyrepagella-italic.otf
  - BoldItalicFont=texgyrepagella-bolditalic.otf
colorlinks: true
linkcolor: blue
urlcolor: blue
toc-title: Contents
toc-depth: 1
header-includes:
  - '\usepackage{microtype}'
  - '\setlength{\emergencystretch}{3em}'
  - '\let\originaltableofcontents\tableofcontents\renewcommand{\tableofcontents}{\originaltableofcontents\clearpage}'
---

# Main conclusions

Diversification is not a substitute for investment skill. It changes how efficiently skill, uncertainty, and mistakes are translated into a portfolio. Its most dependable benefit is to reduce dependence on a small number of outcomes. Its most important limitation is that a hundred holdings can still depend on one economic story.

The book's central message survives scrutiny: **diversification multiplies an edge, provided that acquiring breadth does not destroy the edge.** But three qualifications should sit next to that sentence, not in the small print. Count independent economic exposures rather than tickers; evaluate concentration at comparable risk as well as comparable capital; and distinguish good stock selection from good sizing.

The principal conclusions are:

1. **Ordinary risk:** spreading exposure reduces diversifiable variance, with diminishing benefits and a floor set by common risks. Equal dollars do not imply equal risk. Nor does a high percentage of model-defined idiosyncratic risk imply a well-diversified portfolio.
2. **Extreme risk:** smaller exposures to individual failures generally help, but low ordinary correlation is insufficient evidence about joint crashes. Shared financing, crowded positions, valuation assumptions, and forced liquidation can dominate a large portfolio. Releveraging a diversified portfolio can give back its protection.
3. **Performance:** at unchanged expected returns, lower variance can improve Sharpe ratios and compound growth without increasing arithmetic expected returns. Adding weak ideas, expensive trades, or research obligations can instead reduce net performance. There is no universally optimal number of stocks.
4. **Sizing:** unequal weights earn their keep when they reliably favor better *risk-adjusted prospective payoffs*. A correctly ordered list is not sufficient: the gap between first and second matters. Overstating that gap can waste skill even if every ranking is correct.
5. **The rankings paper:** its strongest contribution here is a disciplined bridge from ordinal information to portfolio weights. Its simulations do not establish a universal empirical diversification law, and its normal-rank approximation needs further validation before being used to justify aggressive tail weights.

Put playfully: diversify the things you do not know; earn the right to concentrate in the things you think you do. The word *earn* is doing quite a lot of work.

## Scope and status

This note follows a front-to-back reading of the active LaTeX source tree rooted at `APC_2nd.tex`, including the valuation and thematic-factor appendices, and a complete reading of “Portfolios From Rankings” (`portfolios_sorts.tex` in `portfolio_Sorts`). It also uses the local hitting-and-sizing manuscript (`hittingsizing.tex` in `JPM_hitting_sizing_paleologo`) and the diversification-measures note (`main.tex` in `diversification_measures`) where they clarify sizing and breadth.

The academic search covers portfolio theory, estimation error, concentration and information acquisition, tail dependence, funding risk, and ranking-based construction. Sources are original papers, author-hosted manuscripts, and publisher or institutional records. Accessible text and relevant arguments were inspected; some studies were available only through their abstracts and indexed excerpts. This is a critical research synthesis, not a systematic meta-analysis or a replication of the published empirical results. The numerical examples below are analytical illustrations, not backtests. The local rankings manuscript remains preliminary and private.

This is a separate analysis. It does not modify the book or either research paper.

# First decide what is being diversified

An investor building long-term wealth and a market-neutral manager manufacturing alpha face different problems. The first may deliberately retain equity-market exposure because it is expected to be rewarded. The second may regard the same exposure as a distraction from a stock-selection mandate. Diversification does not make an exposure undesirable merely because it is systematic; hedging can remove an expected premium as well as risk.

There are also several distinct units of diversification:

| Unit | What spreading it may accomplish | What the count can conceal |
|:--|:--|:--|
| Securities | Reduce damage from one issuer or event | Several issuers share one customer, theme, or funding shock |
| Economic risks | Reduce dependence on a business or macro scenario | Exposures change, especially under stress |
| Forecasts and research processes | Reduce dependence on one model or source of information | Different analysts use the same data and assumptions |
| Managers and strategies | Combine distinct sources of skill | Look-through positions, leverage, and exits overlap |
| Countries and asset classes | Broaden opportunity and shock exposure | Currency, inflation, or discount-rate risk cuts across labels |
| Time | Spread entry dates and some timing errors | More observations are not more independent discoveries |

The investor's outside wealth matters too. A concentrated technology portfolio is a different proposition for a retiree with diverse income than for an employee whose salary and stock compensation depend on the same industry. A portfolio can be diversified in isolation and concentrated in the owner's economic life.

The book's factor and idiosyncratic-return chapters fit together particularly well here. A collection of firms can have different sector labels yet depend on the same low required return, persistent growth, or refinancing conditions. Gordon-model inputs provide a useful stress vocabulary: which holdings all suffer if growth disappoints, required returns rise, or cash available to shareholders contracts? Statistical residuals do not certify independent business outcomes.

# What diversification does to ordinary risk

## The exact covariance result, and the famous square root

For weights $w$ measured relative to the same capital base, return covariance matrix $\Sigma$, and finite second moments,

$$
\operatorname{Var}(R_p)=w^{\mathsf T}\Sigma w.
$$

This is the central relationship in Markowitz's framework: an asset's portfolio risk depends on its covariances, not just its standalone volatility. Expanding the opportunity set cannot worsen the theoretical optimum if old allocations remain feasible, because a newly available asset can receive zero weight. That is not a theorem requiring an investor to buy everything. [Markowitz (1952)](https://doi.org/10.1111/j.1540-6261.1952.tb01525.x)

For $n$ equally weighted assets with common volatility $\sigma$ and common pairwise correlation $\rho$,

$$
\sigma_p=\sigma\sqrt{\rho+\frac{1-\rho}{n}}.
$$

These assumptions are restrictive, but the intuition is useful. Independent fluctuations average away; the common component does not. The familiar $1/\sqrt n$ rule is the special case $\rho=0$.

For hypothetical stocks with 30% annual volatility:

| Number of stocks | Correlation 0 | Correlation 0.10 | Correlation 0.60 |
|--:|--:|--:|--:|
| 5 | 13.42% | 15.87% | 24.74% |
| 20 | 6.71% | 11.42% | 23.62% |
| 100 | 3.00% | 9.90% | 23.32% |

At correlation 0.10 the limiting volatility is 9.49%; at 0.60 it is 23.24%. Buying another eighty names is not an effective treatment for the second portfolio's main disease. A stress scenario may also raise individual volatilities; the last column changes only correlation and is not a complete crisis model.

With $r=\mu+Bf+\varepsilon$, uncorrelated factor and residual shocks, factor covariance $F$, and residual covariance $D$,

$$
\Sigma=BFB^{\mathsf T}+D,
\qquad
\sigma_p^2=(B^{\mathsf T}w)^{\mathsf T}F(B^{\mathsf T}w)+w^{\mathsf T}Dw.
$$

Residual diversification reduces the second term only to the extent that its exposures actually spread. Hedging addresses the first. Assuming $D$ diagonal is a modeling choice, not an observation that the economy has issued a certificate of independence.

## Effective holdings are more informative than head count

For mutually uncorrelated residual returns, define each position's absolute dollar-volatility exposure, expressed relative to capital, as
$$
q_i=|w_i|\sigma_i,
\qquad
N_{\mathrm{eff}}=\frac{(\sum_i q_i)^2}{\sum_i q_i^2}.
$$

Then $\sqrt{N_{\mathrm{eff}}}$ measures the diversification benefit relative to the sum of standalone risk exposures. With equal residual volatilities, this becomes inverse concentration of absolute notional weights, as in the book. With unequal volatilities, using dollars alone can be seriously misleading.

For example, put 40% of capital in one stock and spread 60% equally across ninety-nine others. With equal volatilities and zero correlations, the portfolio has 100 names but $N_{\mathrm{eff}}=6.11$. The largest holding contributes 97.78% of its residual variance. Ninety-nine side dishes do not make the main course disappear.

Do not confuse this measure with the effective count based on *variance shares*. Under the same diagonal-covariance assumptions, that second measure is

$$
N_{\mathrm{var}}=\frac{(\sum_i q_i^2)^2}{\sum_i q_i^4}.
$$

The first measures aggregation of exposures; the second measures concentration of variance contributions. Neither measures tail independence, and neither should be relabeled the number of independent research insights.

The literature offers no timeless magic number. Statman's historical analysis challenged the idea that roughly ten stocks exhausted useful diversification; Campbell and coauthors showed that changes in idiosyncratic volatility changed how many stocks were needed for a given risk reduction. Both support measuring the portfolio's actual problem rather than memorizing a ticker target. [Statman (1987)](https://doi.org/10.2307/2330969); [Campbell et al. (2001)](https://doi.org/10.1111/0022-1082.00318)

# Does diversification protect against extreme losses?

## It helps with isolated disasters, not every disaster

A 50% overnight loss in a 2% long position costs 1% of portfolio capital before secondary effects. The same loss in a 20% position costs 10%. This elementary arithmetic is a substantial argument for concentration limits. It does not require normally distributed returns, accurate alpha estimates, or confidence in the PM's narrative.

The qualification is *isolated*. Twenty positions vulnerable to one regulatory decision are not twenty separate protections against that decision. The same applies to shared suppliers, refinancing dates, valuation duration, short squeezes, and crowded ownership. The book's discussion of residual themes and crowding is therefore not peripheral to diversification; it is part of the definition.

Ordinary correlation is an incomplete description of dependence. Portfolios can have similar covariances and different probabilities of joint extreme losses. International-equity evidence in Longin and Solnik also cautions against treating dependence in falling and rising markets as symmetric. The defensible conclusion is not that all correlations become one in every crisis. It is that a calm-period covariance matrix does not settle a crash question. [Embrechts, McNeil, and Straumann (2002)](https://people.math.ethz.ch/~embrecht/ftp/pitfalls.pdf); [Longin and Solnik (2001)](https://solnik.people.ust.hk/Articles/A6-JoFLongin.pdf)

Recent evidence is directly relevant: Bagnara and Vaucher study active diversification and extreme active risk in U.S. equity funds, including a 476-fund sample over 2019--2023 and constructed portfolios with comparable risk. They report benefits from risk-based and sector diversification, with diminishing marginal benefits and no substantial performance sacrifice in their analysis. This supports examining diversification *at similar volatility*, not just declaring the lower-volatility portfolio safer. It does not establish a causal, regime-invariant law or guarantee that any diversification constraint preserves alpha. This summary relies on the publisher's accessible abstract and indexed sections, not an independent replication. [Bagnara and Vaucher (2025)](https://doi.org/10.1016/j.jempfin.2025.101649)

## Be precise about the tail-risk measure

Value at Risk (VaR) is a loss quantile; it does not describe how bad losses are beyond that quantile. Expected Shortfall (ES) averages the worst specified fraction of outcomes, including the appropriate fraction of any probability mass at the boundary.

Consider two independent hypothetical loss exposures. Each loses 100 with probability 4% and zero otherwise. Each has 95% VaR equal to zero. An equally weighted portfolio loses at least 50 with probability 7.84%, so its 95% VaR is 50: the reported VaR has increased despite diversification. Its 95% ES, however, falls from 80 for either standalone exposure to 51.6 for the average. The two risk measures answer different questions.

For integrable losses on a fixed probability model and nonnegative weights summing to one, ES obeys

$$
\operatorname{ES}_{\gamma}\!\left(\sum_i w_iL_i\right)
\leq \sum_i w_i\operatorname{ES}_{\gamma}(L_i).
$$

This is a comparison with the weighted standalone risks, not a promise that adding a riskier asset improves an existing portfolio. It also does not cover an increase in leverage or an endogenous change in the loss distribution. The distinction follows the coherent-risk framework of Artzner and coauthors. [Artzner et al. (1999)](https://doi.org/10.1111/1467-9965.00068)

Heavy tails require a separate warning. The square-root law assumes finite variance. For independent identically distributed Cauchy risks, the equally weighted average has the same Cauchy distribution: even ordinary averaging provides no distributional improvement. This mathematical counterexample is not a literal model of an unlevered stock's one-period percentage loss, which is bounded by 100%. It is a warning against applying finite-moment arguments outside their assumptions, especially to leveraged, short, or nonlinear exposures.

## Leverage can spend the protection

Suppose spreading residual exposures reduces predicted volatility from 4% to 2%. Doubling the second portfolio restores 4% predicted volatility. If an omitted common shock would cost either unlevered portfolio 8%, it now costs the second 16%. The comparison is deliberately between a calm-period residual model and a stress omitted from that model: diversification worked on one risk, while leverage enlarged another.

Funding constraints make this more than a statistical issue. Margin increases and deteriorating liquidity can reinforce forced sales; diversified securities financed by the same fragile balance sheet share an exit risk. Brunnermeier and Pedersen model this interaction. Ibragimov, Jaffee, and Walden show a different, systemic issue: individually sensible risk-sharing can make intermediaries vulnerable together. Neither paper says that holding more ordinary stocks inherently increases a household's risk. [Brunnermeier and Pedersen (2009)](https://doi.org/10.1093/rfs/hhn098); [Ibragimov, Jaffee, and Walden (2011)](https://doi.org/10.1016/j.jfineco.2010.08.015)

Finally, a one-year loss quantile is not a maximum-drawdown bound. Drawdown depends on the path, leverage adjustments, funding, and the ability to continue holding. An investment can recover by year-end after bankrupting its owner in June. Stop-loss policies are not insurance against gaps or unavailable liquidity. These distinctions connect diversification to the book's loss-management and leverage chapters.

# Performance: higher returns, higher Sharpe, or better survival?

## Spreading equal opportunities does not manufacture arithmetic return

If all assets have the same expected return $\mu$ and fully invested weights sum to one, every allocation has expected return $\mu$. Diversification changes dispersion, not this mean. With a positive expected excess return and reduced volatility, the Sharpe ratio rises.

Compounding asks another question. For continuously compounded wealth generated by a diffusion with arithmetic return rate $\mu_p$ and volatility $\sigma_p$, expected log-growth is $\mu_p-\sigma_p^2/2$. Related small-return approximations give the same volatility-drag intuition. Lower variance at the same mean can therefore improve compound growth. This is not a universal rebalancing bonus: jumps, financing, turnover, taxes, and changing expected returns matter, and no such calculation guarantees a realized gain.

Diversification also reduces the risk of missing exceptional winners. Bessembinder documents the strong positive skew of individual stocks' lifetime returns and the concentration of aggregate wealth creation in a small fraction of stocks. Broad ownership is valuable when those winners cannot be identified reliably beforehand. It also reduces the chance of owning a spectacularly successful concentrated portfolio. The relevant distinction is an attractive ex-ante decision versus an attractive winner selected with hindsight. [Bessembinder (2018)](https://www.sciencedirect.com/science/article/abs/pii/S0304405X18301521)

## Breadth multiplies skill only if skill survives the expansion

For $n$ equally sized, equally volatile, uncorrelated active bets with the same expected risk-adjusted payoff $s$ over a common horizon,

$$
\operatorname{IR}=s\sqrt n.
$$

Here IR means expected active return divided by active-return volatility; it is not necessarily the Sharpe ratio of the investor's total wealth. The broader fundamental-law literature connects forecast quality, independent opportunities, and implementation efficiency. Constraints can prevent a manager from translating forecasts into the ideal portfolio, which motivates a transfer coefficient. These are conditional relationships, not assurances that multiplying securities or daily observations multiplies usable information. [Grinold (1989)](https://doi.org/10.3905/jpm.1989.409211); [Clarke, de Silva, and Thorley (2002)](https://doi.org/10.2469/faj.v58.n5.246)

If average per-bet skill instead depends on breadth, write $s(n)$. Under the simple assumptions above,

$$
\frac{d\log\operatorname{IR}}{d\log n}
=\frac{d\log s(n)}{d\log n}+\frac12,
\qquad s(n)>0.
$$

Expansion helps locally only if average skill falls less rapidly than $n^{-1/2}$. This is a useful way to express the book's warning about research capacity. Hiring an analyst may help, but it is not automatically costless: coordination, shared research errors, compensation, and weaker opportunities all enter the decision. With correlated bets the benefit is smaller still.

Breadth magnifies a negative edge as well. One hundred systematically bad forecasts are not rescued by their abundance. Conversely, a zero-alpha security may still be useful as a hedge, liquidity reserve, or inexpensive source of desired market exposure. Its value must be evaluated as part of the portfolio, not solely by standalone alpha.

Nor is a year of daily marks on the same thesis 252 independent demonstrations of forecasting skill. Under uncorrelated stationary return increments, annualizing a daily IR by $\sqrt{252}$ can be appropriate. That does not validate treating every asset-day as independent evidence for estimating the PM's skill. Similarly, under independent additive increments, cumulative variance grows with the horizon even though the variance of the average increment falls. A long horizon is not itself a guarantee of smaller dollar losses.

## The strongest case against indiscriminate diversification

Suppose information is scarce and valuable. Concentrating research can improve decisions in a limited domain; spreading attention too widely can lower their quality. Van Nieuwerburgh and Veldkamp formally model joint research and portfolio choice, producing an economic rationale for a diversified component plus a concentrated informed component under their assumptions. This is an argument for specialization, not evidence that every specialist is skilled. [Van Nieuwerburgh and Veldkamp (2010)](https://doi.org/10.1111/j.1467-937X.2009.00583.x)

Empirical work provides reasons to take that possibility seriously. Kacperczyk, Sialm, and Zheng find an association between industry concentration and stronger performance in their mutual-fund sample. Cohen, Polk, and Silli's working paper finds that positions identified ex ante as managers' best ideas outperform their other holdings. These studies challenge the claim that greater concentration must always be irrational. They do not prove that forcing an arbitrary manager to concentrate causes better returns, or that a best-ideas basket is equivalent to one investor bearing a single manager's concentrated risk. [Kacperczyk, Sialm, and Zheng (2005)](https://www.nber.org/papers/w10770); [Cohen, Polk, and Silli (2010)](https://www.lse.ac.uk/Events/Events-Assets/PDF/2017/2017-LT01/20110224-Christopher-Polk-Best-Ideas.pdf)

The owner of a portfolio of managers can sometimes diversify around each manager's specialization. That still requires look-through analysis: six specialists with the same preferred stocks are not six independent sources of alpha.

Other costs have no universal sign. More small positions may dilute market impact, but add monitoring, turnover, and operational complexity. Selling a concentrated holding to diversify may realize taxes. Tight diversification rules can suppress authentic forecasts, or encourage cosmetic positions that improve a reported metric without meaningfully changing losses. The relevant objective is performance after these costs and subject to survival, not maximum diversification as an isolated score.

# Sizing skill: when should the best idea be bigger?

## Selection, breadth, and sizing in one identity

The book's performance chapter and the local manuscript underlying Paleologo (2023) suggest a useful separation. For a single common forecast horizon, assume fixed positions and mutually uncorrelated residual returns with expected values $\mu_i$ and volatilities $\sigma_i>0$. Define

$$
q_i=|w_i|\sigma_i,
\qquad
s_i=\frac{\operatorname{sign}(w_i)\mu_i}{\sigma_i}.
$$

Thus $q_i$ is the risk exposure allocated to an idea; $s_i$ is its true expected payoff per unit of standalone residual risk in the chosen direction. Use cross-sectional means $\bar q$, $\bar s$, and population covariance $\operatorname{Cov}_{\mathrm{cs}}(q,s)=n^{-1}\sum_i(q_i-\bar q)(s_i-\bar s)$. Directly expanding the numerator gives

$$
\begin{aligned}
\operatorname{IR}
&=\frac{\sum_iq_is_i}{\sqrt{\sum_iq_i^2}}\\
&=\bar s\underbrace{\frac{\sum_iq_i}{\sqrt{\sum_iq_i^2}}}_{\sqrt{N_{\mathrm{eff}}}}
+\underbrace{\frac{n\operatorname{Cov}_{\mathrm{cs}}(q,s)}{\sqrt{\sum_iq_i^2}}}_{\text{sizing contribution}}.
\end{aligned}
$$

The first term is average selection quality times breadth. The second rewards giving more risk to genuinely better opportunities. Increasing unequal weights usually reduces breadth; it succeeds only if the improvement in allocation compensates for that loss and any extra costs or tail risk. This identity develops the selection--breadth--sizing distinction using an explicit normalization. [Paleologo (2023)](https://doi.org/10.3905/jpm.2023.1.517)

Equal risk exposure makes the sizing covariance zero. It is optimal in this simplified setting if all $s_i$ are the same positive number. If the positive $s_i$ are known and different, the optimal exposures satisfy $q_i\propto s_i$, not equal dollars. In the unrestricted covariance-aware problem the direction is $w\propto\Sigma^{-1}\mu$. The hard part is not writing that expression. It is knowing enough about $\mu$ and $\Sigma$ to deserve using it aggressively.

Realized attribution replaces $s_i$ by the subsequently observed signed, standardized return. A positive realized sizing term is evidence of a favorable outcome, not by itself evidence of repeatable sizing skill. Moreover, averaging daily PnL divided by daily predicted volatility is not generally the same statistic as the realized time-series IR of an unevenly risked portfolio.

## A numerical example: right rankings, wrong sizes

Assume 100 independent residual-return opportunities, each with annual volatility 20%. Twenty have expected annual alpha 6%; eighty have expected alpha 2%. There are no costs, factor exposures, leverage constraints, or estimation errors. Long weights sum to one. These are hypothetical alpha opportunities, not a realistic promise of these risk-adjusted returns.

| Allocation | Expected alpha | Volatility | IR | Effective holdings |
|:-------------------|-------:|-------:|---:|---------:|
| Equal weight in all 100 | 2.80% | 2.00% | 1.40 | 100.00 |
| Equal weight in the best 20 only | 6.00% | 4.47% | 1.34 | 20.00 |
| Best ideas receive 3 times each other weight | 3.71% | 2.30% | 1.61 | 75.38 |
| Best ideas receive 50 times each other weight | 5.70% | 4.14% | 1.38 | 23.29 |
| Weaker ideas receive 3 times each best-idea weight | 2.31% | 2.09% | 1.10 | 91.35 |

The concentrated manager really does own the best stocks and earns the highest expected return per dollar. Yet the equal-weight portfolio has a slightly higher IR. Calibrated sizing improves on both because the true alpha ratio is three, not fifty. The fifty-to-one portfolio has correct rankings but exaggerated conviction. The last row demonstrates that a large effective count does not rescue harmful sizing.

Comparisons at equal volatility tell a different capital-allocation story. Scaling the first three portfolios to 4% volatility produces expected alphas of 5.60%, 5.37%, and 6.45%, respectively, before financing and implementation costs. The concentrated portfolio no longer has the highest expected return at the common risk target. Such scaling is illustrative, not a recommendation to lever to a target regardless of stress losses.

The book's five-versus-one-hundred example is another special case. With equal weights, equal volatilities, and zero correlations, the five-stock portfolio needs average expected alpha more than $\sqrt{100/5}=4.47$ times the hundred-stock portfolio's average to have a higher IR. This is not a universal maximum-position rule. Unequal risks, hedges, costs, and optimized weights change the comparison, and the alpha ratio must be prospective rather than reconstructed from winners.

## Why humble sizing can beat elegant optimization

Estimated inputs are not known inputs. DeMiguel, Garlappi, and Uppal compare fourteen allocation methods across seven datasets and find that none consistently dominates equal weighting on their out-of-sample criteria. The result is a warning about estimation error, not a theorem that equal weights dominate every usable forecast. Jagannathan and Ma explain how constraints can regularize estimated portfolios; Ledoit and Wolf provide a covariance-shrinkage approach. These findings favor robust estimation and disciplined limits, not abandoning covariance altogether. [DeMiguel, Garlappi, and Uppal (2009)](https://doi.org/10.1093/rfs/hhm075); [Jagannathan and Ma (2003)](https://doi.org/10.1111/1540-6261.00580); [Ledoit and Wolf (2004)](https://doi.org/10.1016/S0047-259X(03)00096-4)

The book's synthetic-alpha comparisons of proportional, risk-adjusted, and mean-variance sizing should be read in the same spirit. Their ranking depends on how the scores were generated and calibrated. A raw conviction score is not automatically a conditional expected return; dividing the wrong input by variance twice as confidently does not make it the right input.

Forecast uncertainty also matters. If $r=\mu+\varepsilon$ and the conditional residual has zero mean given the uncertain $\mu$ and information $\mathcal I$, then

$$
\operatorname{Cov}(r\mid\mathcal I)
=\mathbb E[\operatorname{Cov}(r\mid\mu,\mathcal I)\mid\mathcal I]
+\operatorname{Cov}(\mu\mid\mathcal I).
$$

The second term describes uncertainty about expected returns. It can contain common research errors that additional tickers do not diversify. Do not simply add it to a historical covariance that already includes the same variation: the conditioning must match. Estimation discipline is a form of diversification against overconfidence, not a license to count uncertainty twice.

# What “Portfolios From Rankings” adds

## A useful bridge between conviction and calibration

The private paper starts from noisy ordering information and uses a Mallows model to infer a distribution over true rankings. Under its exchangeable prior and a specified distribution of latent values, the expected value for an asset is a weighted average of expected order statistics:

$$
\widehat\mu_i=\sum_{k=1}^{N}W_{ik}m_k,
$$

where $W_{ik}$ is the posterior probability of true rank $k$, and $m_k$ is the prior expected value at that rank. The prior supplies the cardinal scale that ranks alone cannot provide. “First” says which runner is ahead, not whether the gap is a millimeter or a mile.

This is relevant to diversification because a manager may be better at ordering opportunities than at assigning precise target returns. A ranking-based transformation can suppress exaggerated magnitude differences and thereby reduce damaging concentration. Almgren and Chriss provide a direct earlier connection between ordering information, covariance, and portfolio construction. [Almgren and Chriss (2006)](https://www.risk.net/journal-risk/2161042/optimal-portfolios-ordering-information)

That protection has a price: rankings discard genuine information about payoff gaps. A robust rank transformation should compete against calibrated magnitude forecasts, shrunk forecasts, equal-risk weights, and simple rank weights. It should not be declared superior merely because an exaggerated alternative performs poorly.

## What its simulations establish, and what they do not

The simulation uses

$$
r_t=\kappa\alpha+\sigma\varepsilon_t,
\qquad \|\alpha\|=1,
\qquad \operatorname{Cov}(\varepsilon_t)=I.
$$

For a fixed forecast and weights proportional to $\widehat\alpha$, its conditional Sharpe ratio is
$$
\operatorname{SR}=\frac{\kappa}{\sigma}
\frac{\widehat\alpha^{\mathsf T}\alpha}{\|\widehat\alpha\|}
=\frac{\kappa}{\sigma}\cos\theta.
$$

Thus the simulation measures how much of an oracle's opportunity the forecast captures. Since $\|\alpha\|=1$, the oracle Sharpe ratio is $\kappa/\sigma$, independent of the number of assets. The experiment does **not** hold per-stock alpha constant while adding independent bets; total squared alpha is fixed.

A second issue is information scaling. Holding the Mallows parameter fixed while increasing the number of assets changes the information conveyed by the ranking. In the reported miscalibration table, $(N,\beta)=(100,0.05),(500,0.01),(2500,0.002)$ have the same $N\beta$ and similar reported rank-transform cosine similarities, approximately 0.63. This pattern is not a universal invariance theorem, but it demonstrates why the apparent breadth effect needs to be separated from the changing informativeness of the ranking experiment.

The clean conclusion is that rank-based calibration can preserve useful direction while suppressing distorted sizes. It is not that increasing holdings automatically produces the reported performance gains. Nor is the average of conditional cosine-based Sharpe ratios automatically the realized Sharpe ratio of a strategy whose signals and exposures change over time.

## Qualifications before using the results in the book

Four points deserve explicit treatment:

1. **Define the object being ranked.** The introduction discusses realized returns while later material uses expected returns. Ranking latent alpha and ranking future noisy returns are different observation models. Specify $r=\alpha+\varepsilon$ and which object the analyst can rank.
2. **Do not identify different meanings of skill.** The paper's adjacent-comparison probability underlying $\beta$ is not the book's realized return-sign hit rate. Multiple analysts provide independent evidence only to the extent that their errors are conditionally independent.
3. **Use a valid posterior transform.** Exact posterior rank probabilities form a doubly stochastic matrix: rows and columns sum to one. The proposed row-normalized geometric approximation does not generally preserve the column sums. Its further normal-order-statistic approximation can explode near the boundaries and, at fixed finite $N$, in the weak-information limit. Exact posterior means must instead return to the common prior mean as $\beta\to0$.
4. **Validate the portfolio, not only the rank transform.** The manuscript itself reports enormous edge values for the approximation. Its favorable simulation comparisons need a reproducible link to the estimator actually used, boundary treatment, and normalization. Sizing also needs cross-asset covariance, costs, and uncertainty in calibration. Marginal posterior variances alone do not provide the full covariance matrix.

These are limitations of the current derivation and evidence, not a rejection of ranking-based construction. Before making performance claims, compare exact small-$N$ results and posterior Monte Carlo with the approximation across weak, moderate, and strong signals; then test net portfolio outcomes on genuinely held-out data. The current paper is a promising methodological input, not yet empirical proof that its sizing rule is superior for fundamental investors.

# How to tell whether a manager has earned concentration

The book already contains the right diagnostic instinct: compare actual holdings with a counterfactual that preserves selection while changing sizing. A defensible implementation needs more than an attractive cumulative-PnL chart.

1. **Freeze the question and benchmark beforehand.** Preserve the eligible universe, directions, dates, and information available at the decision. Compare actual weights with equal-dollar and equal-residual-risk allocations, calibrated rank weights, and appropriately shrunk forecasts. Handle economically negligible positions by a rule chosen before seeing outcomes.
2. **Show both capital-matched and risk-matched results.** Preserve gross exposure and long/short budgets in one comparison; match predicted active risk in another. Report factor and theme exposures in both. A return advantage caused by taking more risk is not automatically sizing skill.
3. **Make the alternatives executable.** Use realistic build and exit schedules, financing, borrow availability, turnover, and impact. The book correctly warns that an instantaneously equalized event portfolio can be impossible to trade.
4. **Separate ordering, payoff calibration, and risk forecasting.** Assess whether higher scores predict better outcomes, whether estimated payoff gaps are credible, and whether risk estimates are accurate. A high hit rate with rare disastrous losses is not good sizing evidence. Neither is a correct rank with wildly exaggerated tails.
5. **Measure repeatability, not just attribution.** Use held-out periods and uncertainty estimates that account for shared events, overlapping positions, common analysts, and serial dependence. Include failed and closed ideas. Review long and short books separately and account for the number of alternative rules tried. Do not treat every daily position mark as an independent trial.
6. **Retain a survival budget.** Track largest single-name gap loss, combined economic-scenario loss, stress liquidity, financing headroom, and correlated exits. A positive estimated sizing contribution does not overrule these limits.

A useful conclusion can be asymmetric: “The manager selects well, but has not demonstrated a reliable ability to distinguish the magnitude of the opportunities.” In that case, retain the selection process and simplify sizing. There is no need to throw out a good research engine because its accelerator pedal is poorly calibrated.

The opposite result is possible too. If larger positions repeatedly offer better conditional payoffs after risk and costs, mechanically equalizing them destroys information. Diversification is then a constraint to balance, not a score to maximize.

# Implications for the book

The strongest organizing principle is **diversification as risk allocation under limited information**. It joins the book's valuation, factor, construction, performance, and survival chapters without pretending they answer the same question.

A future book treatment could follow five questions:

1. What do I actually own: names, economic exposures, or repeated versions of one forecast?
2. Which risks average away, and which survive the averaging?
3. Does a bigger book improve the opportunity set or dilute the research?
4. What evidence supports making one good idea much bigger than another?
5. Will the resulting portfolio survive the stress that the covariance model omitted?

The detailed treatment would fit naturally alongside the performance chapter's existing diversification discussion, with cross-references to concentration limits, residual themes, and leverage. The rankings material belongs with sizing and forecast calibration, not as an unqualified empirical advertisement for more holdings.

The resulting takeaway should be neither “always diversify more” nor “concentration is for people who know what they are doing.” It is: **hold as much independent, implementable edge as the research process can support; allocate more risk only where the evidence justifies it; and never confuse ordinary risk efficiency with protection against ruin.**

# Technical notes for the next revision

These are relevant consistency checks, not edits made to the book or the private papers.

## The hit-rate-to-IR coefficient

The performance chapter displays $(2p-1)\sqrt{252N_{\mathrm{eff}}}$, while the thematic-factor appendix includes the normal absolute-return coefficient $\sqrt{2/\pi}$. The chapter's numerical examples therefore do not match that appendix model.

For a precise reference model, let a unit-period signed payoff be $X=C\sigma|Z|$, where $Z\sim N(0,1)$, $C\in\{-1,1\}$ is independent of $|Z|$, and $\Pr(C=1)=p$. Then

$$
\mathbb E[X]=(2p-1)\sigma\sqrt{2/\pi},
\qquad
\operatorname{Var}(X)=\sigma^2\left[1-\frac{2}{\pi}(2p-1)^2\right].
$$

With identical $p$, fixed positions, independent bets and days, and $N_{\mathrm{eff}}$ computed using the raw magnitude scales $|w_i|\sigma_i$, the exact annualized ratio in this model is

$$
\operatorname{IR}_{\mathrm{ann}}
=\frac{(2p-1)\sqrt{2/\pi}}{\sqrt{1-(2/\pi)(2p-1)^2}}
\sqrt{252N_{\mathrm{eff}}}.
$$

For a small edge, the denominator is close to one, yielding the appendix's leading approximation. At $p=0.51$ and $N_{\mathrm{eff}}=70$, this gives approximately 2.12, versus 2.66 from the chapter's displayed expression. In this reference model $\sigma$ is the raw magnitude scale, not the conditional standard deviation after the informative sign is applied.

Neither expression is distribution-free. If correctness depends on payoff magnitude, or winning and losing trades have different payoff distributions, hit rate alone cannot determine IR. The broader selection-and-sizing identity in this note does not require replacing expected payoffs with hit rates.

## Normalize the sizing covariance explicitly

For $z_i$ equal to signed standardized realized returns, expanding the numerator gives
$$
\sum_iq_iz_i=\bar z\sum_iq_i+n\operatorname{Cov}_{\mathrm{cs}}(q,z).
$$

Therefore the coefficient is $n/\sqrt{\sum_iq_i^2}$ when covariance uses the population cross-sectional normalization. The local hitting-and-sizing manuscript contains inconsistent prefactors between presentations; use the expansion above when transferring the result. This audit concerns the supplied local source, not a claim to have checked every typeset version of the published article.

## Keep concentration and drawdown statements within their assumptions

The five-versus-one-hundred concentration comparison is a conditional equal-weight, equal-volatility calculation, not a general derivation of a maximum admissible position. Likewise, the leverage chapter's normal terminal-loss calculation should not be described as a bound on pathwise maximum drawdown. Both results can remain useful after their scope is stated correctly.

## Separate two experiments in the rankings paper

To study diversification itself, vary breadth while specifying what happens to per-idea expected payoff, residual covariance, research resources, and forecast quality. To study ranking efficiency, keep the oracle opportunity fixed and measure how closely inferred weights approach it. The paper's unit-norm alpha simulation is primarily the second experiment. Reporting both would make the economic conclusions much clearer.

# Selected academic references

The references are grouped by the question they answer. Publication years below refer to the journal or book version; linked working papers are identified where relevant.

## Covariance, breadth, and estimation

- Markowitz, H. (1952). “Portfolio Selection.” *Journal of Finance* 7(1), 77--91. [Publisher/DOI](https://doi.org/10.1111/j.1540-6261.1952.tb01525.x). Foundational covariance-based portfolio choice.
- Statman, M. (1987). “How Many Stocks Make a Diversified Portfolio?” *Journal of Financial and Quantitative Analysis* 22(3), 353--363. [Publisher/DOI](https://doi.org/10.2307/2330969). Historical diversification thresholds, not a universal holding count.
- Campbell, J. Y., M. Lettau, B. G. Malkiel, and Y. Xu (2001). “Have Individual Stocks Become More Volatile? An Empirical Exploration of Idiosyncratic Risk.” *Journal of Finance* 56(1), 1--43. [Author-hosted paper](https://scholar.harvard.edu/files/campbell/files/haveindividstocks_jof_2001.pdf). Changing residual risk and diversification needs.
- Grinold, R. C. (1989). “The Fundamental Law of Active Management.” *Journal of Portfolio Management* 15(3), 30--37. [Publisher/DOI](https://doi.org/10.3905/jpm.1989.409211). Skill and breadth under a structured active-management model.
- Clarke, R., H. de Silva, and S. Thorley (2002). “Portfolio Constraints and the Fundamental Law of Active Management.” *Financial Analysts Journal* 58(5), 48--66. [Publisher/DOI](https://doi.org/10.2469/faj.v58.n5.246). Forecast implementation and constraints.
- DeMiguel, V., L. Garlappi, and R. Uppal (2009). “Optimal Versus Naive Diversification: How Inefficient is the 1/N Portfolio Strategy?” *Review of Financial Studies* 22(5), 1915--1953. [Publisher/DOI](https://doi.org/10.1093/rfs/hhm075). Out-of-sample allocation and estimation error.
- Jagannathan, R., and T. Ma (2003). “Risk Reduction in Large Portfolios: Why Imposing the Wrong Constraints Helps.” *Journal of Finance* 58(4), 1651--1683. [Publisher/DOI](https://doi.org/10.1111/1540-6261.00580). Constraints as regularization. A subsequent proof correction by Jagannathan, Ma, and Zhang (2019) is available [here](https://doi.org/10.1111/jofi.12824).
- Ledoit, O., and M. Wolf (2004). “A Well-Conditioned Estimator for Large-Dimensional Covariance Matrices.” *Journal of Multivariate Analysis* 88(2), 365--411. [Author-hosted paper](https://www.ledoit.net/Well-conditioned2004.pdf). Covariance shrinkage.

## Concentration, information, and sizing

- Kacperczyk, M., C. Sialm, and L. Zheng (2005). “On the Industry Concentration of Actively Managed Equity Mutual Funds.” *Journal of Finance* 60(4), 1983--2011. [NBER working-paper record](https://www.nber.org/papers/w10770). Concentration and performance in a historical mutual-fund sample.
- Van Nieuwerburgh, S., and L. Veldkamp (2010). “Information Acquisition and Under-Diversification.” *Review of Economic Studies* 77(2), 779--805. [Publisher/DOI](https://doi.org/10.1111/j.1467-937X.2009.00583.x). Endogenous research and specialization.
- Cohen, R. B., C. Polk, and B. Silli (2010). “Best Ideas.” Working paper, May 1 version. [Author-hosted manuscript](https://www.lse.ac.uk/Events/Events-Assets/PDF/2017/2017-LT01/20110224-Christopher-Polk-Best-Ideas.pdf). Ex-ante conviction and subsequent returns; not cited here as a journal article.
- Bessembinder, H. (2018). “Do Stocks Outperform Treasury Bills?” *Journal of Financial Economics* 129(3), 440--457. [Publisher](https://www.sciencedirect.com/science/article/abs/pii/S0304405X18301521). Lifetime-return skew and the risk of missing rare winners.
- Almgren, R., and N. Chriss (2006). “Optimal Portfolios from Ordering Information.” *Journal of Risk* 9(1), 1--47. [Publisher](https://www.risk.net/journal-risk/2161042/optimal-portfolios-ordering-information). Ordinal information and covariance-aware portfolio construction; an earlier manuscript is dated 2004.
- Paleologo, G. A. (2023). “Information Ratio = Selection × Breadth + Sizing.” *Journal of Portfolio Management* 49(8), 71--82. [Publisher/DOI](https://doi.org/10.3905/jpm.2023.1.517). Direct conceptual link to the book; local manuscript used for the normalization audit.

## Extreme losses and survival

- Longin, F., and B. Solnik (2001). “Extreme Correlation of International Equity Markets.” *Journal of Finance* 56(2), 649--676. [Author-hosted paper](https://solnik.people.ust.hk/Articles/A6-JoFLongin.pdf). Dependence in market extremes.
- Embrechts, P., A. J. McNeil, and D. Straumann (2002). “Correlation and Dependence in Risk Management: Properties and Pitfalls.” In *Risk Management: Value at Risk and Beyond*, 176--223. [Author-hosted 1998 preprint](https://people.math.ethz.ch/~embrecht/ftp/pitfalls.pdf). Why correlation does not identify tail dependence.
- Artzner, P., F. Delbaen, J.-M. Eber, and D. Heath (1999). “Coherent Measures of Risk.” *Mathematical Finance* 9(3), 203--228. [Publisher/DOI](https://doi.org/10.1111/1467-9965.00068). Subadditivity and the limitations of quantile-only measures.
- Brunnermeier, M. K., and L. H. Pedersen (2009). “Market Liquidity and Funding Liquidity.” *Review of Financial Studies* 22(6), 2201--2238. [Publisher/DOI](https://doi.org/10.1093/rfs/hhn098). Feedback between financing and tradability.
- Ibragimov, R., D. Jaffee, and J. Walden (2011). “Diversification Disasters.” *Journal of Financial Economics* 99(2), 333--348. [Author-hosted paper](https://faculty.haas.berkeley.edu/jaffee/Papers/134%20DiversificationDisasterJFEFeb11.pdf). Systemic externalities of risk-sharing.
- Bagnara, M., and B. Vaucher (2025). “Risk Diversification and Extreme Risk Mitigation.” *Journal of Empirical Finance* 83, article 101649. [Publisher/DOI](https://doi.org/10.1016/j.jempfin.2025.101649). Recent evidence on active diversification, extreme risk, and comparable-risk portfolios.
