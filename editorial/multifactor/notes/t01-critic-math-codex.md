# Multifactor · Turn 1 · Mathematical review

I checked `chapter_factorintro_wiley.tex` at `multifactor-v0` against the assigned book and shared definitions. Line numbers refer to that source. Page and equation numbers for this book refer to the build below. EQI refers to `../../EQI Wiley/EQI_wiley.pdf`. A prime denotes transpose. The corrections are proposals. No book source was changed.

## Reproduction record

Run `Rscript --vanilla editorial/multifactor/notes/t01-critic-math-codex-check.R` from the book root. The [base R script](t01-critic-math-codex-check.R) passed, including the optional data checks. Small matrices and distributions used as counterexamples are mathematical test cases.

- **Reproduced.** Both rows of Figure 4.1 expand (4.1) for two factors. The size display is another such specialization. The 12.5 million approximation, leading $50\times$ ratio, 10% of \$1 billion, normal absolute moment, square-root multipliers, fixed-year standard error and 1.96 quantile all check under the assumptions below. I also reproduced every entry in the cited Table 3.7.
- **Reproduced only with extra conventions.** The 50 MB figure needs a storage convention. The 1,640 and 9,800 counts are rounded trading-time equivalents. The \$10 million volatility and 50% forecast ratio are hypothetical inputs. The zero mean and unit dispersion of standardized loadings are construction targets.
- **Could not reproduce as stated.** The displayed interval lacks the claimed 95% coverage, the equal-weight maximum-volatility formula is generally a bound, and the equality in line 200 holds for the raw regression coefficient but can fail for both the appendix estimate and the latent return. The tests below isolate each failure.
- **Could not check as measurements.** Table 4.1 contains nine qualitative ratings and no underlying scores. Neither diagram supplies numerical estimates. The page gives no archival storage record, vendor forecast history, manager census or benchmark constituent panel. The relevant gaps are identified below.

I used `output/BAC_KO_AXUS4_daily_returns.csv` with the excess-return conventions in `figures/BAC_KO_AXUS4_regression.R`. I found no `EQI Wiley/factordata.csv` locally or by exact name in Drive. The sibling `../../factordata/` has 23 annual files, `factor_returns_1998.csv` through `factor_returns_2020.csv`, consistent with `figures/factorplots.R` lines 70–76. They contain 82 complete series on 5,699 dates from 1998-01-02 through 2020-08-25. “Market Intercept” agrees exactly with the book on all 1,170 overlapping dates. I call these **candidate data** below. Their identity with the intended folder remains unconfirmed. The algebra and core checks stand independently.

## Findings

### 1.1 · error · §4.1 lines 12, 48 - the cited tests and the CAPM restriction

Chapter 3 fits an intercept. With excess returns, $E[r_i]=\alpha_i+\beta_i E[m]$ follows from a zero-mean residual. The traditional CAPM adds $\alpha_i=0$ for the true market. A regression estimates a historical intercept, as in Table 3.1. Its reliability as prospective alpha is a separate question.

[Black, Jensen and Scholes, §I and conclusions](https://www.efalken.com/LowVolClassics/blackjensenscholes.pdf) reject strict proportionality to beta. [Fama and MacBeth, pp. 632–633](https://www-2.rotman.utoronto.ca/~kan/3032/pdf/EmpiricalTestsOftheCAPMAndMulti-factorModels/Fama_MacBeth_JPE_1973.pdf#page=27) support the broader two-parameter implications but find against the Sharpe–Lintner restriction in their preferred test. Replace “confirmed” with that distinction. Identify the observed return as a **proxy** for the market, consistent with [Roll (1977)](https://www.anderson.ucla.edu/documents/areas/fac/finance/1977-2.pdf) and §5.1.3.

### 1.2 · error · §4.1 lines 12, 48–50 - what Ross assumed and when

[Ross (1976), pp. 341–343](https://jacobslevycenter.wharton.upenn.edu/wp-content/uploads/2016/10/The-Arbitrage-Theory-of-Capital-Asset-Pricing.pdf) identifies him as a professor at Pennsylvania. He assumes a factor structure and uses an arbitrage argument to restrict expected returns. Adding regressors to (3.1) alone gives no pricing restriction. Identify the theory as APT and use `ross1976`. Date the contributions separately. [Rosenberg and Marathe’s working paper](https://ideas.repec.org/p/ucb/calbrf/44.html) is from 1976. [Banz, p. 3](https://search.dailystocks.com/Banz_sizeeffect_1980.pdf#page=1) reports a Chicago dissertation, Northwestern affiliation, 1979 receipt and 1981 publication. The 1936–1975 dates describe his sample.

### 1.3 · gap · §4.1 lines 12, 48, 50, 57 - historical attributions and citation counts

The [Sharpe article](https://onlinelibrary.wiley.com/doi/full/10.1111/j.1540-6261.1964.tb02865.x) and the two works below support the mid-1960s dating of the CAPM. The supplied sources do not establish who coined the name, all the academic ranks and career dates, or the list of companies personally founded by Rosenberg. In particular, verify the Barclays Global Investors attribution separately. The citation comparison lacks a dated database, a specified set of works and a stadium population. A citation count alone could not identify why another author's count differed.

Keep the verifiable publication facts. Flag the remaining assertions for the author with `%TODO: Check naming and founder credits, appointments, citation date, works counted and stadium comparison source.` Before relying on the shared keys `lintner1965` and `mossin1966`, note that both currently credit Sharpe. The respective authors are [John Lintner](https://doi.org/10.2307/1924119) and [Jan Mossin](https://doi.org/10.2307/1910098). The shared file is read-only.

### 1.4 · clarity · §4.1 Figure 4.1 and (4.1), lines 16–47 - factor indices and joint loadings

The extension is a model assumption. For stock $i$ on date $t$, $r_{i,t}=\alpha_i+\sum_{j=1}^m B_{ij,t}f_{j,t}+\epsilon_{i,t}$ reduces to (3.1) for a single market factor. Define $r$ as the stock return in excess of cash, $m$ as the factor count, $f_{1,t}$ as the earlier $m_t$ here, $f_{2,t}$ as Value, and $\beta_i^j=B_{ij,t}$ with $j$ an index. The superscripts $M$ and $BMS$ likewise label factors.

For a joint time-series projection with fixed slopes and residual orthogonal to both factors, the one-factor slope is $B_{i1}+B_{i2}\operatorname{Cov}(f_2,f_1)/\operatorname{Var}(f_1)$. Specify that a joint loading holds the other factor fixed. In a characteristic model the loading is supplied. As a diagnostic, the 2018–2019 BAC market slope changes from 1.133795 to 1.129765 when I add Value from the candidate data. The script checks the identity for both stocks.

### 1.5 · error · §§4.1, 4.3 Figures 4.1–4.2, lines 17–41, 166, 197 - the stock-specific return

Both stock equations add correctly. The side boxes and caption call $\epsilon_i$ the idiosyncratic return. Subtract the two common terms and the remainder is $\alpha_i+\epsilon_i$, exactly as in Figure 3.2, Chapter 3 lines 67–75 and §14.1.1. Unless $\alpha_i=0$, the two quantities have different means. Label $\epsilon_i$ the zero-mean residual or surprise, reserve “idiosyncratic return” for the full remainder and distinguish a fitted residual from a population surprise in Figure 4.2.

### 1.6 · error · §4.1 line 48 - what cash flow divided by price measures

Halving the price at fixed cash flow doubles this ratio with no change in operating profitability. Section 5.3.1 lists cash flow divided by market capitalization under Value and cash flow divided by assets among the profitability descriptors (Chapter 5 lines 290, 301). Use cash-flow yield and Value consistently here, or use cash flow to assets throughout the example if the intended characteristic is profitability.

### 1.7 · error · §4.1 line 48 and §4.4 lines 211–214 - realized contributions and expected returns

For two otherwise identical stocks with loading difference $\Delta B>0$, a positive estimated factor return gives a positive **fitted contribution difference** $\Delta B\,\hat f_t$. The ex ante difference is $\Delta B\,E_{t-1}[f_t]$ for predetermined loadings and equal expected specific returns. A fair $\pm1$ shock can be positive today with zero expected premium. Interpreting a fitted relation as a conditional mean given the factors also requires $E[\epsilon\mid f]=0$.

Describe the fitted difference at line 48. Qualify the takeaway with §14.4.1, $\mu=\alpha+B E[f]$. Changing $\alpha$ leaves Figure 4.2's risk inputs unchanged. A forecast of expected excess returns needs the two mean inputs as well.

### 1.8 · error · §4.1 lines 50–56 - size evidence does not imply a second common shock

[Banz (1981)](https://www.sciencedirect.com/science/article/abs/pii/0304405X81900180) finds higher average risk-adjusted returns concentrated in very small NYSE stocks and leaves the proxy question open. Size-dependent intercepts in (3.1) with mutually uncorrelated surprises already allow this pattern with one common shock. Present the display as a possible two-factor specification. It follows from (4.1) by setting $m=2$, $f_1=r^M$ in excess of cash and $f_2=r^{BMS}$.

The sign is consistent if BMS is long big and short small. For the same legs as [Fama and French (1993)](https://people.duke.edu/~charvey/Teaching/BA453_2004/FF_Common_risk.pdf), $r^{BMS}=-r^{SMB}$ and $\beta^{BMS}=-\beta^{SMB}$ preserve the contribution. A small-stock premium then has a negative BMS mean. Specify the legs before assigning it any numerical return.

### 1.9 · gap · §4.1 line 57, footnote 1 - scope of the size evidence

The assertion of a present consensus goes beyond [Alquist, Israel and Moskowitz, Exhibit 23 and discussion](https://spinup-000d1a-wp-offload-media.s3.amazonaws.com/faculty/wp-content/uploads/sites/3/2021/08/Fact-Fiction-and-the-Size-Effect.pdf#page=26). They report weak evidence for the pure size premium and stronger evidence conditional on quality. Attribute those findings to the survey. A weak mean premium also leaves open whether size helps explain covariances.

### 1.10 · gap · §4.1 line 58 - matrix size, bytes and historical claims

Symmetry leaves $n(n+1)/2=12{,}502{,}500$ entries including the diagonal. The approximation $n^2/2=12{,}500{,}000$ is sound. Four bytes per packed entry give 50.01 decimal MB before any further compression. Eight give 100.02 MB. With a diagonal residual covariance the factor representation takes $5{,}000(50)+50(51)/2+5{,}000=256{,}275$ numbers, or 1.0251 MB at four bytes each. The ratio is 48.7855. Comparing only leading terms gives 50.

State the encoding, equal precision and diagonal assumption. The 0/1 industry indicators in Table 5.1 show a possible further saving. No compression ratio follows. Treat 5,000 assets and 50 factors as illustration pending `%TODO: Source the 1980 US listing universe, distribution format, transfer rate, delivery frequency and first daily model date.` The arithmetic alone cannot date commercialization or establish its cause.

### 1.11 · gap · §4.1 lines 60, 86 - counting factors and measuring success

A count of proposed predictors does not establish how many explain returns or how many papers cover each. [Harvey, Liu and Zhu](https://doi.org/10.1093/rfs/hhv059) document extensive testing. [Fama and French (1993)](https://www.sciencedirect.com/science/article/pii/0304405X93900235) find common bond-return variation associated with maturity and default, with a qualification for low-grade corporates. Refer to proposed equity factors and this specific bond result using the existing `harvey2016` and `fama1993a` keys. The “tens” assertion needs a defined list and per-factor counts.

### 1.12 · error · §§4.1, 4.4 lines 62–67, 205–211 - which inputs determine the approach

The time-series approach cannot be necessary for all time-indexed data. Line 64 itself fits statistical models from such data. EQI §4.6, p. 83, distinguishes which of the loadings and factors are given. With asset returns in hand, one may supply factor realizations, supply loadings, or estimate both subject to identifying choices. State these as three broad approaches that can be combined. For the first, specify the dated change or surprise used as a macro factor. An interest-rate level or an employment count does not itself define a portfolio return. [Connor and Korajczyk, §§3–5](https://efalken.com/pdfs/ConnorKor07.pdf) make the distinction.

### 1.13 · gap · §4.1 lines 64–78, Table 4.1 - fit, rankings and prevalence

PCA maximizes captured sample variance at a given dimension. It need not capture a majority. With identity covariance the first 50 of 5,000 components explain 1%, and any first direction is admissible. Even when the leading equity component resembles the market, “first” requires a specified ordering. A factor permutation leaves the joint fit unchanged.

The survey above discusses the fit of particular macro models. EQI pp. 83, 114 describe characteristic models as popular. Neither supplies a manager census, a cutoff at one or two interpretable factors, or an out-of-sample ranking of all three families. “Low” data needs can mean fewer external fields even when a long return history is needed. Qualify the ratings and adoption claims as practitioner judgments, or specify the comparison universe, inputs, horizon, held-out loss and adoption sample. Separate explained variation from predictive accuracy.

### 1.14 · clarity · §4.2 lines 93–94 - centering the predictor

For $y=a+bx+e$, put $z=(x-c)/s$ with $s>0$. Then $y=(a+bc)+(bs)z+e$. With an intercept, the same observations and weights, and nonconstant $x,y$, centering alone leaves the slope fixed. Only the intercept can change, and even it is unchanged if $bc=0$. On the 503 BAC observations from 2018–2019, centering the market predictor changes the daily intercept from $-0.0009214$ to $0.0454637$ percentage points. The slope remains $1.1337952$. Standardization changes it to $1.0761458$. All three fits have $R^2=0.5081449$.

Specify which variable is centered. If it is the response $y$, subtracting $\bar y$ shifts the intercept and fitted values by $-\bar y$ and leaves the slope, residuals and $R^2$ unchanged. Without the intercept, regressing $y=x=(1,2,3)'$ on $x-2$ through the origin fits $(-1,0,1)'$ instead of $y$.

### 1.15 · error · §4.2 line 94 - what survives a change of factor coordinates

Unchanged in-sample $R^2$ does not guarantee the same risk forecast. For fixed invertible $m\times m$ matrix $C$, set $\tilde B=BC^{-1}$, $\tilde f=Cf$, $\tilde\Omega_f=C\Omega_f C'$ and $\tilde b=C^{-T}b$ for portfolio exposures $b=B'w$ and weights $w$. Then $\tilde B\tilde f=Bf$ and $\tilde B\tilde\Omega_f\tilde B'=B\Omega_fB'$. Thus $\tilde b'\tilde f=b'f$ and $\tilde b'\tilde\Omega_f\tilde b=b'\Omega_f b$, with individual contributions free to change. Keep the residual model fixed. Centering a nonzero-mean column requires the constant direction to remain available, for instance an unchanged country column. Scaling requires positive dispersion.

Require a common invertible change of coordinates, with the covariance and exposures transformed consistently. For a refitted least-squares model, keep the same observations and weights and transform any constraints along with the columns. With date-dependent coordinates, express the history in a common basis before pooling. In the script, paired sign changes preserve every fit but change the pooled sample covariance between factors from $2$ to $-2/3$. The sum's variance in the final basis would be estimated as $10/3$ instead of $26/3$. EQI §4.4.1, FAQs 4.2 and 4.4, and pp. 108–109 establish this distinction. The named `ch_stransformingmodels.tex` treats model evaluation. The rotation formulas are in `EQI_wiley.pdf`.

**Check against the brief's paper.** I rotated Market Intercept and Value from the candidate data by 45 degrees and transformed the two stocks’ 2018–2019 fitted loadings by the inverse rule above. For BAC on 2018-01-02 the two contributions in percentage points change from $0.876206+0.651772$ to $2.183720-0.655742$. Each sum is $1.527978$ to six decimals. Across both stocks, the maximum absolute changes in common returns and covariance entries on the full factor history were each below $10^{-13}$ in percentage points and squared percentage points, respectively. This is an algebra check, with fixed example loadings.

I applied the Varimax criterion of [Rohe and Zeng, eq. (1)](https://arxiv.org/pdf/2004.05387) to the centered two-column history. For $T=5{,}699$ dates and the two left singular vectors $U$, take $Z=\sqrt{T}U$ without row normalization. The criterion sums the two column variances of squared entries of the rotated $Z$, using divisor $T$. It moves from 21.17283 to 21.59094 at 45 degrees and has maximum 22.01644. A varying fourth-moment criterion is compatible with unchanged fit. Under Assumption 1 and Theorem 3.1, the population maximizers identify directions up to signs and permutation for i.i.d. latent rows with independent, centered, unit-variance, leptokurtic coordinates. This diagnostic does not establish those assumptions for daily returns.

### 1.16 · error · §4.2 lines 95–96 - units, standard deviation and gross value

A loading has units of stock return per unit of factor. It is dimensionless under the return-on-return convention. A rate shock measured in basis points gives a sensitivity per basis point. For return factors and signed dollar holdings $h$, $B'h$ is a dollar exposure. Convert all holdings to a common currency first. The same operation on portfolio weights gives a normalized exposure.

Dollar volatility is $\sqrt{h'\Omega_r h}$. There is no GMV divisor in that expression, but scaling all positions by $c$ multiplies volatility by $|c|$. Define the \$10 million as one annualized standard deviation of PnL. No annual range follows. State the denominator explicitly. If it is GMV, 10% of \$1 billion gives \$100 million of annualized standard deviation. A NAV-based figure requires NAV.

### 1.17 · gap · §4.2 lines 98–101 - annualization

For additive quantities, zero serial covariances suffice for the first equality. The next equality, replacing all 52 variances by one weekly variance, requires equal variances or an explicitly defined average variance. For increments $X_j$,

$$
\operatorname{Var}\Big(\sum_jX_j\Big)=\sum_j\operatorname{Var}(X_j)+2\sum_{i<j}\operatorname{Cov}(X_i,X_j).
$$

Even two independent zero-mean simple returns of variance $s^2$ compound to variance $2s^2+s^4$.

Restore the conditions in Chapter 3 line 483. Use additive PnL or log returns, or label the simple-return approximation. Under these conventions divide annual volatility by $\sqrt{52}=7.2111$, $\sqrt{252}=15.8745$, $\sqrt{12}=3.4641$ or $\sqrt4=2$. The book data average 251.8 sessions per year. The annualization counts are conventions.

### 1.18 · error · §4.2 lines 103–109 - heavy tails and the 80% rule

For $r=\sigma Z$ with $Z$ standard normal and density $\phi$, $E|r|=2\sigma\int_0^\infty z\phi(z)\,dz=\sigma\sqrt{2/\pi}=0.79788456\sigma$. [Leone et al., p. 544](https://stat.cmu.edu/technometrics/59-69/VOL-03-04/v0304543.pdf#page=2) support this population result. The first failure is “since” at line 109. Give an independent fair sign to $X$ with $P(X>x)=x^{-17/4}$ for $x\ge1$. Then $E[X^p]=17/(17-4p)$ for $0<p<17/4$. The signed variable has kurtosis $81/17>3$ and ratio $3\sqrt{17}/13=0.95149$.

Make the below-80% statement sample-specific. Chapter 3 line 282 counts extreme market and stock returns. For the 1,259 days in 2016–2020 I computed mean absolute return divided by sample SD using one market regression per stock over the full window. The ratios are 0.5881 for the market, 0.7005 and 0.6869 for BAC and KO stock-specific returns, 0.7001 and 0.6870 for their residuals. Across the 82 candidate series on their own full span the range is 0.5236–0.7580. These estimates support the observation in these samples only.

### 1.19 · gap · §4.2 lines 111–116 - frequency, elapsed time and drift

Marginal normality does not supply the interval means, variances or independence. For a fixed year of $K$ independent additive Gaussian increments with common mean $\mu/K$ and variance $\sigma^2/K$, $\operatorname{Var}(\bar r)=K(\sigma^2/K)/K^2=\sigma^2/K^2$. Thus the stated standard error $\sigma/K$ and signal-to-noise ratio $\mu/\sigma$ check. The annual estimate $K\bar r$ has standard error $\sigma$. Over $T$ independent, identically distributed years that falls to $\sigma/\sqrt T$. Restrict the claim to subdividing a fixed span. Use $\mu$ for annual expected stock excess return, reserving $\alpha$ for its expected specific component, and $K$ for intervals to distinguish them from $n$ stocks. Small drift relative to volatility is a separate assumption.

At 252 full 6.5-hour sessions the counts are 1,638 hour-equivalents and 9,828 ten-minute intervals, consistent with 1,640 and 9,800 after rounding. Label them approximations. Session ends leave half-hours, and intraday observations alone omit overnight returns. Equal subdivisions of a year are the mathematical assumption.

### 1.20 · error · §4.2 lines 114–115 - the confidence interval is centered on the unknown

The displayed interval is a central sampling range for $\bar r$ under the assumed mean. It contains its own fixed center $\mu/K$ with probability one. Invert $|(\bar r-\mu/K)/(\sigma/K)|\le z_{.975}$ to get

$$
\bar r\ \pm\ 1.96\,\sigma/K \quad\text{for the interval mean},\qquad
K\bar r\ \pm\ 1.96\,\sigma \quad\text{for the annual mean}.
$$

Center the interval on the observed mean. $z_{.975}=1.959964$ for known volatility. With an estimated sample SD $s$ of i.i.d. normal increments, use $t_{K-1,.975}s/\sqrt K$ as the per-interval half-width.

### 1.21 · clarity · §4.2 lines 118–119 - direction of the forecast miss

With fixed forecast-risk budget $D$ and unit-size forecast $\hat\sigma$, size is capped at $D/\hat\sigma$ if this is the binding limit. At $\hat\sigma=0.5\sigma_{\rm realized}$ this allows twice the size implied by the realized measure. A stale high estimate after volatility subsides tightens the cap. Both lags are possible (EQI §6.3.3).

Match the example to the complaint. For constrained size after a spike, make realized volatility half of predicted. If retaining the stated 50%, describe the danger of running more risk than budgeted while volatility rises. Align forecast date, realization window, holdings and horizon before diagnosing either.

### 1.22 · gap · §4.2 line 119 - dates and the three-to-six-month recovery

Table 3.10 documents March 2020 shocks. In the candidate data, the sample SDs of daily Market Intercept returns in September 2008, November 2016 and March 2020 were 3.380%, 0.681% and 6.033% respectively, versus a median 0.938% across full calendar months. The middle example needs its portfolio or factor specified. These are realized figures and contain no model predictions.

For an exponentially weighted variance with half-life $h$, an isolated shock's excess weight after $k$ periods is $2^{-k/h}$ of its initial weight. Even with a three-month half-life, one quarter remains after six months. EQI pp. 125–126 discuss varying decay speeds and faster adjustments. Give a conditional illustration or flag `%TODO: Identify the model, forecast history, realization window, normal level and recovery tolerance for the three episodes.` No general lower bound follows.

### 1.23 · gap · §4.2 lines 120–124 - beta to a portfolio benchmark needs its covariance

For normalized portfolio and benchmark weights $w,v$, §14.1.4 gives

$$
\beta(w,v)=\frac{w'\Omega_r v}{v'\Omega_r v},\qquad
\Omega_r=B\Omega_f B'+\Omega_\epsilon,\qquad v'\Omega_r v>0.
$$

The factor covariance alone omits both the holdings' exposures and potentially relevant specific risk. For two unit loadings, factor variance 1, specific variances 1 and 4 with zero covariance, and $v=(1/2,1/2)'$, stock 1 has beta $(1+1/2)/(1+5/4)=2/3$. Common risk alone gives 1.

Use the full covariance for a portfolio benchmark. A pure model factor is a different benchmark. State which is used and distinguish a loading from the predicted slope.

### 1.24 · error · §4.2 lines 121–124 - historical beta need not be equally weighted

The claim “Historical betas are equal-weighted” fails even within this book. The raw OLS slope is one historical estimator. Section 5.1.3 also estimates historical sensitivities with unequal weights. [Damodaran, third edition, Figure 8.2](https://studylib.net/doc/28349221/ebook---investment-valuation-03rd--damodaran--2012-) distinguishes Bloomberg's raw and adjusted figures. Specify the raw field, benchmark, return basis, window, frequency and weighting used for the comparison.

There is a separate evidence gap. Recency weighting, distinct smoothing parameters and regime adjustments describe possible methods. They cannot by themselves establish accuracy or optimality at two months. A global model agreeing with a regional model on the covariance submatrix used by $w,v$ gives exactly the same beta. Present the regional preference as conditional and require a named index, common horizons and held-out beta or hedge errors for claims of superiority. EQI `ch_metrics.tex` lines 183–195 describe testing beta accuracy.

### 1.25 · error · §4.2 lines 125–127 - the benchmark and the cited table

Self-beta is one for a positive-variance return. Regressing it on itself gives exactly zero residual by construction, as for the idealized market instrument in Table 3.6. In such a regression of the constituents on their own fixed-weight index, the weighted residuals also cancel identically. Positive individual residual variances and zero pairwise residual covariances would preclude that cancellation.

Table 3.7 instead considers hypothetical portfolios relative to a separate factor. For $N=1,10,100,1000$, the common dollar SD is always \$1M. Residual SD in millions of dollars is $1/\sqrt N$, giving \$1M, \$316K, \$100K and \$31.6K. Its variance share $1/(N+1)$ gives 50.00%, 9.09%, 0.99% and 0.10%. Point to Table 3.6 for the identity and Table 3.7 for approximate diversification relative to an external model.

### 1.26 · error · §4.2 lines 127–137 - omitted covariances and a bound used as an equality

The first invalid step is summing only squared volatilities. With benchmark weights $v_i$ and residual SDs $\sigma_i$,

$$
\sigma_{\epsilon,v}^2=v'\Omega_\epsilon v
=\sum_i v_i^2\sigma_i^2+2\sum_{i<j}v_i v_j\operatorname{Cov}(\epsilon_i,\epsilon_j).
$$

This is the specific component. Total variance includes common risk as well. Procedure 3.1 includes the cross terms. BAC and KO fitted residual correlations reproduce as $-0.177$ in 2019 and $+0.223$ in 2020. Perfectly comoving equal-volatility residuals give no diversification.

Assume pairwise uncorrelated residuals explicitly for the printed sum. Then $\sigma_{\epsilon,v}^2\le\sigma_{\max}^2\sum_i v_i^2$. At equal weights the exact variance is $\sum_i\sigma_i^2/n^2\le\sigma_{\max}^2/n$, hence SD is **at most** $\sigma_{\max}/\sqrt n$. Equality requires every held name to have maximum SD. With SDs 1 and 2, the variance is $5/4$ and the bound is 2.

### 1.27 · error · §4.2 line 137 - normalization does not ensure diversification

For long-only weights summing to one, $1/n\le\sum v_i^2\le\max_i v_i\le1$. Fifty names with one half in the largest and the other half equally spread give $\sum v_i^2=25/98$. With equal uncorrelated residual risks this retains 50.51% of a single stock's SD, compared with 14.14% at equal weights. Even the claim that unequal weights always worsen specific risk needs equal volatilities. In the preceding two-stock case weights $(0.8,0.2)$ lower the variance from 1.25 to 0.8.

Require sufficiently dispersed weights and small residual co-movement. Compare the result with the benchmark's total risk before calling it negligible. With unequal volatilities §14.3 defines effective breadth from $|v_i|\sigma_i$. Treat “at least 50”, “several thousands” and the proposed large-cap offset as examples or document them with dated constituents, weights and residual volatilities.

### 1.28 · error · §4.2 line 139 - authors and editor

The [survey](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=1024709) is by Connor and Korajczyk. [Portfolio Risk Analysis](https://books.google.com/books/about/Portfolio_Risk_Analysis.html?id=7y48w5XUlAYC) is by Connor, Goldberg and Korajczyk. Name all three or say “their book with Lisa Goldberg.” The rendered citation “Jurczenco” comes from `jurczenko2015`. [The publisher](https://shop.elsevier.com/books/risk-based-and-factor-investing/jurczenko/978-1-78548-008-9) spells the editor's name Emmanuel Jurczenko. Flag the editor spelling for the shared bibliography owner.

### 1.29 · error · §4.3 line 142 - a beta characteristic and the market return

Sections 5.1.1 and 5.1.3 distinguish a column of ones (Country) from historical market sensitivity (Beta). In a joint regression containing both, the portfolio isolating the Beta slope has zero exposure to the ones column, hence weights summing to zero. An external fully invested index has weights summing to one. Their returns cannot be equated by construction.

Identify the chosen index return if it is supplied as an observed factor. When historical beta is a characteristic, identify its coefficient as the return per unit of that loading controlling for the other characteristics. The candidate data distinguish “Market Intercept” from “Market Sensitivity.”

### 1.30 · error · §4.3 line 144 - large moves do not identify weak persistence

Shock size and serial dependence are separate. Let volatility switch between 1 and $H>1$ with probability 0.99 of staying in either state, in stationarity, and give each return an independent fair sign. Absolute returns then have lag-one correlation $2(0.99)-1=0.98$ for arbitrarily large $H$. Large returns are compatible with very persistent volatility.

Use dependence in absolute or squared returns as evidence for clustering. The named factors' large moves alone supply no persistence comparison. Specify a statistic, dates and data for that ranking, or restrict the claim to possible abrupt changes as in EQI §6.3.3. For the asserted ordering of shock sizes, compare actual contributions $B_{ij}f_j$ for a stated universe. Rescaling a column can change the size of $f_j$ arbitrarily.

### 1.31 · clarity · §4.3 Figure 4.2 caption and lines 196–198 - which day's characteristics

The caption correctly requires beginning-of-period inputs. The sequence of fetching today's characteristics and then fitting yesterday's returns leaves open whether today's update is used retrospectively. Section 14.6 and EQI p. 83, footnote 13, fix the information date. For the return from close $t-1$ to close $t$, pair $r_t$ with $B_t$ and regression weights known at close $t-1$. Keep the next update separate. Apply any centering and scaling to that dated universe, with stated weights, positive dispersion and an explicit SD convention. A constant country loading cannot itself be standardized.

### 1.32 · error · §4.3 Figure 4.2 lines 154–172 and step 2 - the missing intercept vector

Stacking (4.1) gives $r=\alpha+Bf+\epsilon$. The displayed regression drops $\alpha$ while retaining $r$ and the same surprise symbol. A cross-sectional constant supplies one common fitted return and cannot absorb arbitrary stock-specific means. Follow §14.1.2 by defining $y=r-\alpha$ with $\alpha$ taken as given, then fitting $y=B\hat f+\hat\epsilon$. If the operational fit uses raw excess returns, state the zero-alpha approximation or define the raw estimates explicitly as in 1.34.

Define $n$ stocks and $m$ factors before the diagram. Use `\br`, `\balpha`, `\by`, `\bepsilon` and `\hatbepsilon` for $n$-vectors, `\bB` for the $n\times m$ matrix, `\bff` and `\hatbff` for $m$-vectors. Reserve unbolded $\epsilon_i$ for one stock. Identify $t$ as the return date and the hats as estimates, consistent with Chapter 3 line 86.

### 1.33 · gap · §§4.1, 4.3 lines 63, 197–200 - uniqueness of the regression and portfolio weights

“Given the betas and the asset returns” omits the weighting and identification choices. A country column and a complete industry partition satisfy $\mathbf{1}=\sum_j d_j$. Adding a constant to the country coefficient and subtracting it from every industry coefficient leaves the fit unchanged. With this redundancy there is no portfolio with unit country exposure and zero exposure to every industry.

Use an independent set of columns or specify identifying constraints. For full column rank and symmetric positive definite $W$, differentiating $(y-Bf)'W(y-Bf)$ gives $B'W(y-B\hat f)=0$, hence

$$
V'=(B'WB)^{-1}B'W,\qquad \hat f=V'y,\qquad \hat\epsilon=(I-BV')y .
$$

State the weighting rule. Row $j$ of $V'$ gives the portfolio weights for factor $j$, since $V'B=I$ gives unit exposure to $j$ and zero to the others. In the test in 1.34 the second coefficient changes from 2.5 to 2.6 on replacing $W=I$ by $W=\operatorname{diag}(1,2,3)$. This also resolves the reference to exact weights in Chapter 5 line 108.

### 1.34 · error · §§4.1, 4.3 lines 48, 197, 200 - which factor return a portfolio replicates

Substitution in the preceding result gives

$$
\hat f=f+V'\epsilon,\qquad V'r=\hat f+V'\alpha .
$$

Line 200 is exact under line 197's raw-return convention. A mimicking portfolio's realized excess return equals its **raw regression coefficient** for that same linear estimator. Section 14.1.2 uses an alpha adjustment. Its alpha-adjusted return equals the adjusted estimate. The two estimates coincide when $B'W\alpha=0$. Neither identity guarantees recovery of the latent shock. For raw returns, the replication error contains both $V'\alpha$ and $V'\epsilon$.

For a direct test take $B=[\mathbf{1},(1,2,3)']$, $W=I$, $f=(1,2)'$, $\alpha=(2,0,0)'$, $\epsilon=(0,0,1)'$. The second portfolio has weights $(-1/2,0,1/2)'$. Its raw return is 1.5, its adjusted estimate 2.5, and the latent return 2. Specify which quantity is meant each time and condition “very similar” on a small alpha contribution and small residual risk.

### 1.35 · gap · §4.3 Figure 4.2 lines 168–190 and step 3 - what the estimated histories measure

The output triple is sufficient for risk under stated restrictions. With given loadings, fixed alpha and zero factor–surprise cross-covariance, expansion gives $\Omega_r=B\Omega_f B'+\Omega_\epsilon$. Individual SDs suffice if $\Omega_\epsilon=\operatorname{diag}(\sigma_i^2)$. Section 14.1.1 also allows sparse off-diagonal terms. Label `\bOmega_f` as the $m\times m$ factor covariance and `\bsigma` as the $n$ residual SDs for the same horizon. Identify the diagonal approximation or retain `\bOmega_\epsilon`.

Use hats on the historical inputs. Even for fixed $B,W$, with $M=I-BV'$, their population covariances are $\Omega_f+V'\Omega_\epsilon V$ and $M\Omega_\epsilon M'$. Their cross-covariance $V'\Omega_\epsilon M'$ need not vanish. With $W=\Omega_\epsilon^{-1}$ it vanishes and the added factor variance term is $(B'\Omega_\epsilon^{-1}B)^{-1}$, as in (14.5). In 1.34 with $\Omega_\epsilon=I$, fitted residual variances are $(1,4,1)/6$ despite unit underlying variances. Describe the histories as inputs to estimates, specifying the approximation if projection error is ignored.

## Build

**Compile errors.** None. `latexmk -pdfxe APC_2nd.tex` exited 0 in the repository root. The resulting `APC_2nd.pdf` has 326 pages. I checked Chapter 4 on pp. 49–60, both rendered diagrams, the table and the displayed formulas. All ten cited keys resolve. There were no unresolved references, multiply defined labels or missing-character reports in the final log.

**Chapter warnings.** Lines 99–100 have one underfull horizontal box (badness 1087). At line 159 XeLaTeX reported three missing bold TeX Gyre Pagella Math shapes, substituting regular weight for font variants (1)–(3). Greek vector symbols appear light in Figure 4.2. The final font-substitution summary reflects these warnings. BibTeX reports empty chapter and page fields for `jurczenko2015`. Chapter 4 has no overfull box.

**Other build warnings.** The final log also records the `microtype` footnote patch failure, two `unicode-math` / `mathtools` command warnings, a Chapter 3 float 38.32474 pt too tall at line 260, five overfull horizontal boxes (two in Chapter 3, one in Chapter 6, the p. 213 header and the index), 20 other underfull horizontal boxes and 17 underfull vertical boxes. The two other BibTeX warnings concern the entry type of `sec13f` and the volume/number combination of `orwell1946`. MakeIndex accepted 156 entries with one conflicting encapsulation for “Information Ratio” on p. 107.

VERDICT: fix-first
The confidence interval uses the unknown mean as its center, and the benchmark calculation treats an upper bound as an equality. The factor-mimicking claim needs the appendix’s distinction between raw and alpha-adjusted returns.
