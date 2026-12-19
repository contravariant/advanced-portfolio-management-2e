# Multifactor · Turn 6 · Verification of `chapter_factorintro_wiley.tex` at `multifactor-v1`

## Model and worked examples

### 6.1 · error · §4.1 line 15 - Ross's pricing restriction is too strong

**1.2.** “The expected return of a stock is determined by its sensitivities” makes the conclusion exact for every stock. [Ross (1976), pp. 350 and 353](https://jacobslevycenter.wharton.upenn.edu/wp-content/uploads/2016/10/The-Arbitrage-Theory-of-Capital-Asset-Pricing.pdf#page=10) bounds the sum of squared pricing errors as the universe grows. An individual error can survive that bound. Present APT as an alternative pricing argument. Under its factor and diversification assumptions, ruling out arbitrage restricts expected excess returns to be approximately linear in loadings across a large universe.

### 6.2 · error · §4.1 lines 52, 91 and §4.6 lines 586–589 - the missing mean inputs

**1.7, 2.7, 3.1.** Line 91's “therefore” fails even in (4.1). Set $E[f]=0$ and allow the alphas to differ. The same loadings and risk inputs in Figure 4.4 support any vector of expected returns. A positive realized factor return raises the fitted contribution of the higher-loading stock, but a specific surprise can reverse the ranking.

[Daniel and Titman (1997)](https://onlinelibrary.wiley.com/doi/abs/10.1111/j.1540-6261.1997.tb03806.x) supply evidence on size and book-to-market. [Daniel et al. (2020)](https://academic.oup.com/rfs/article/33/5/1927/5803086) show how characteristic portfolios can carry unpriced risk. Keep this evidence separate from the model identity. Say that characteristics can help forecast returns and that a forecast via $\alpha+B E[f]$ needs estimates of both means. Qualify the takeaway accordingly.

### 6.3 · error · §4.1 line 65 - counting observations does not prove impossibility

**2.14.** Each of the 12,502,500 distinct sample covariances and variances can be computed from 1,260 complete daily vectors. The centered return matrix has rank at most 1,259. Its covariance estimate therefore gives zero sample risk to at least 3,741 linearly independent portfolio directions. Explain that sampling noise and singularity motivate the factor approximation. Given the loadings, 50 factors and diagonal specific risk reduce the covariance inputs to $50(51)/2+5{,}000=6{,}275$.

### 6.4 · gap · §4.1 lines 73–77 - the Performance caption leaves the metric open

**3.10.** “Accuracy of the model's volatility predictions” names the forecast target. It leaves the horizon and error measure undefined. Two forecasts with errors of opposite signs can have zero average bias and large root mean square error. Specify the horizon and error measure behind the comparison, or identify the unchanged ratings explicitly as the author's qualitative judgment for a stated use.

### 6.5 · error · §§4.2 and 4.4 lines 123–138, 449, 508 - the intercept refers to a billion-dollar company

**2.9, 2.11.** Size in Model II is the base-ten logarithm of market cap measured in billions of dollars. At zero book-to-price, zero Size gives the fitted 0.325% for a company worth **\$1 billion**. A one-dollar company has Size $-9$ and a fitted return of $0.325\%+(-9)(-0.25\%)=2.575\%$. Correct the unit and say “fitted return.”

Specify that the one-decimal log column is exact for all six episodes. Recomputing logs from the displayed caps at full precision gives Size exposure of −\$25.0183M and Size PnL of \$24.8781K. The [reproduction script](t06-verify-codex-check.R) reads the tagged tables, tests both conventions and uses the annual files named in the changelog. Run `Rscript --vanilla editorial/multifactor/notes/t06-verify-codex-check.R` from the book root.

### 6.6 · error · §4.2.3 lines 245–263, Figure 4.2 and line 461 - negative volatility and the angle

**2.10, 2.11.** Standalone Size volatility is $|{-25}|\times0.3\%$ in millions, or \$75K, consistent with Chapter 3 line 381, Figure 4.2 and Table 9.1. Keep −\$75K as the signed exposure times volatility in the cross term. Distinguish those two quantities in Example 4.4, Procedure 4.1 and Example 4.6. Call the inputs listed in step 4 absolute holdings times specific volatility. For short B the signed product is −\$200K.

The two PnLs have correlation $-0.5$. The arrows point $120^\circ$ apart, as drawn at line 279. The marked $60^\circ$ is the interior angle between the reversed first arrow and the second. Name it that way in lines 268 and 289. For line 255, say Value has the largest standalone risk and the other positions partly hedge it. Splitting each cross term equally as discussed after Table 9.1 gives contributions of $1{,}250,-7{,}500,100{,}625$ in squared thousands of dollars. Value exceeds the net $94{,}375$.

### 6.7 · error · §§4.2.2, 4.3.1 and 4.7.2 lines 226–230, 348–386, 631 - a regression can absorb alpha

**1.5, 2.16, 2.21, 3.2, 3.9.** “The alpha of each stock stays in its residual” contradicts line 631. Write $P=BV'$ with $V'$ from (4.5). Fitting raw excess returns gives $\hat f=f+V'(\alpha+\epsilon)$ and $\hat u=(I-P)(\alpha+\epsilon)$. An alpha common to all ten stocks goes entirely into Country. Small daily alpha does nothing to prevent the projection of $\epsilon$.

Show the fitted equation $r=B\hat f+\hat u$ in Figure 4.4, carry those estimates through both history boxes and reserve $\alpha+\epsilon$ for the model quantity. Define the vectors in words. Describe the −\$65K as what this model assigns to stock selection. In Insight 4.2 the part of an omitted loading $c$ left in the residual is $(I-P)c$. Ignoring the residual cross terms understates risk when their signed sum is positive.

### 6.8 · gap · §§4.2.3 and 4.7.1 lines 234–240, 263–264, 614 - the forecast split needs explicit assumptions

**2.10, 3.2.** Episode 4 silently switches from the fitted split in episodes 3 and 5 to the underlying risks. The two fitted PnLs need not be uncorrelated over time. Take episode 4's own model covariance $\Sigma=B\Omega_f B'+D$, with $D$ diagonal. Apply episode 5's OLS projection $P$ every day. For dollar holdings $w$, twice the covariance of the fitted and residual PnLs is $2w'P\Sigma(I-P)'w$. The difference is visible in the ten-stock book, with all entries in squared thousands of dollars.

| Split | Factor variance | Specific variance | Twice covariance | Total |
|---|---:|---:|---:|---:|
| Model forecast | 94,375 | 274,375 | 0 | 368,750 |
| OLS attribution under that forecast | 336,264.746 | 37,309.017 | −4,823.763 | 368,750 |

Introduce the model assumptions before the procedure. Factor shocks are uncorrelated with specific shocks, and the stocks' specific shocks are pairwise uncorrelated. The first permits adding the two variances. The second permits step 4. Keep episode 4 as a forecast with those inputs.

### 6.9 · error · §§4.2.4 and 4.7.4 lines 294–298, 643–662 - benchmark beta and its units

**1.23, 2.10, 2.17.** “The formula holds” overstates (4.12). Take 100 stocks with unit loading, factor variance 1 and equal benchmark weights. Give just the first stock specific variance 10 and the others zero. Benchmark specific variance is only 0.001, but its specific covariance with stock 1 is 0.1. Stock 1's beta is $1.1/1.001\simeq 1.099$ against a factor-only value of 1.

Say “approximately” and require both omitted terms to be negligible for the desired accuracy. Use a ratio of return covariances and variances for percentage beta. With dollar holdings from line 643 and benchmark weights summing to one, (4.11) gives dollar beta. Divide holdings by the portfolio's capital base for the dimensionless slope, as in Chapter 3 line 383. Give the exercise concrete inputs using A against the ten equally weighted stocks. For the verifier, the factor approximation gives 0.85 and the full beta is $1.25/1.24\simeq 1.008$. Leave the general formula for the reader to derive.

### 6.10 · gap · §4.3.1 lines 379, 385–386, 394 - pre-open can be too late

**1.31, 2.6, 3.9.** An earnings release after yesterday's close can enter a pre-open file after part of the close-to-close return has already occurred. The caption requires information at the beginning of the interval. Use the prior-close universe, characteristics, normalization and regression weights for close-to-close returns, consistent with Chapter 3 line 379 and §14.6 line 255. Distinguish file delivery from the information cutoff. If the intended window starts at the open, specify open-to-close returns.

### 6.11 · error · §§4.3.2–3 and 4.7.2 lines 396, 433, 479, 625–633 - the industry portfolios cannot all be pure

**1.33, 2.12, 3.9.** Every portfolio satisfies Country = Banks + Staples. A Banks exposure of 1 with zeros elsewhere is impossible. Constraining the two industry returns to average zero makes the Banks coefficient half the difference of the group means. Its portfolio has exposures $(0,1/2,-1/2)$ in Country, Banks, Staples order. Insight 5.1 requires neutrality to styles.

State the unit and zero result for independent columns. A constraint selects coefficients but leaves the original columns dependent. Use independent coordinates before taking the inverse in (4.5) or making the rotation argument. Distinguish the choice among redundant coefficients from an invertible change of basis.

### 6.12 · gap · §4.3 lines 300, 394, 431–435 - the intercept and the portfolios depend on the weights

**2.5, 2.12, 3.9.** With an intercept, the fitted Country return equals the weighted mean return less the other coefficients times their weighted mean loadings. It equals the mean in episode 5 because those means vanish. In Model II it is 0.325% against 0.55%, and even changing the cap unit shifts it. State the centering condition. The portfolio weights in (4.5) depend on the universe, regression weights and identifying convention as well as the loadings. Describe the Beta portfolio as a tilt toward high beta after controlling for the other columns.

Replicating every ten-stock row 100 times leaves both regression answers and their difference intact. Replace the assurance about thousands of stocks with the conditions for lower noise, namely small, dispersed portfolio weights and weak residual dependence. Distinguish lower noise from sensitivity to the weighting rule.

## Equivalent models

### 6.13 · error · §§4.4 and 4.5 lines 446, 471–479, 514, 554 - changing regression weights is outside the rotation proof

**2.4, 2.8, 3.8.** Using the inverse variances of line 431 changes the split of the same \$190K from \$255K and −\$65K to \$104.971K and **+\$85.029K**. The loadings are identical in both fits. This is a change of estimator. Holding forecast covariances fixed would preserve predicted risk, but the refitted histories need not give the same forecast.

State the conditions from (4.13)–(4.14) before episode 6. Use the same universe and regression weights for the fit, transform factor returns and their covariance together, and retain specific risk. One day's agreement cannot establish equal risk. Point to §4.7.5 for Model II's transformed inputs and use the full matrix before rounding. If the centering and scale change daily, align the histories to a common basis before estimating covariance. EQI §4.4.1 and pp. 108–109 illustrate why. Two vendors can differ through estimation alone.

### 6.14 · error · §§4.4 and 4.7.5 lines 479, 675 - when centering preserves the model

**3.8.** The “if and only if” fails for a column already at mean zero, which can be rescaled without an intercept. A named Country column is also unnecessary when the remaining industry indicators sum to one. For a full-rank design and $a\ne0$, the new column belongs to the old span exactly when $\mathbf1=Bc$ for some $c$. In that case replacing column $j$ preserves rank exactly when $1-a c_j\ne0$, since its new coefficient on the old column is $(1-a c_j)/d$. An unchanged intercept ensures $c_j=0$.

For example, take $x=(1,3)'$ and $y=(-1,1)'$. Their span contains the constant, but centering $x$ produces $y$ and loses rank. State the sufficient Country condition with positive dispersion in the main text and the precise one-column test in the appendix.

### 6.15 · error · §4.4 lines 481, 514–517, 595, 673, 680 - the Value hedge changes size

**2.11, 3.8.** In Model III, $v^{\ast}=v+s/3$. Substitution gives $f_V^{\ast}=f_V$ and $f_S^{\ast}=f_S-f_V/3$ for **every** return vector. Hence the ten unit Value portfolio weights stay identical. To neutralize Value, short the same unit portfolio scaled to \$87.5M in Model I and \$79.1667M in Model III. Use Size to illustrate a change of composition. Its new unit portfolio is the old Size portfolio minus one third of the old Value portfolio. For A, the Size weight moves from $-3/24$ to $-4/24$ while Value stays at $3/24$.

Replace “changes every” with “can change” here and in the roadmap, FAQ, takeaway and appendix (lines 97, 477, 554, 595, 673). Doubling a loading and halving its return even preserves every individual factor PnL.

### 6.16 · clarity · §§4.1 and 4.4 lines 74, 512 - principal components have an ordering

**3.10, 2.13.** PCA orders components by explained variance. Distinct eigenvalues fix their directions up to sign. A rotation within the retained subspace preserves the rank-four reconstruction in Procedure 4.2, but generally loses the principal directions. Distinguish uniqueness under the PCA convention from the many equivalent bases for the same fit. The latter freedom extends to the first factor too.

## FAQ

### 6.17 · gap · §§4.5 and 4.7.7 lines 527–529, 765–771 - the relevant scale includes the horizon

**1.17, 2.18.** In (4.16) the first omitted term relative to the retained term is $(n-1)s^2/2$. Small daily volatility alone says little over a long enough horizon. State the smallness condition there under the independent, mean-zero assumptions. In the FAQ distinguish additive returns from the approximation for compounded returns. Changing variance or an earnings jump need not break the additive calculation if covariances vanish and one uses the average variance over the horizon, as line 765 explains.

### 6.18 · error · §§4.5 and 4.7.8 lines 540–544, 774–782 - finer sampling and the mean

**1.19–1.20, 2.16, 3.7.** Line 774 acknowledges that the FAQ still uses the stock-specific symbol $\alpha$ for total expected return. Use $\mu,K$ from the outset and refer to the appendix assumptions before the interval. With observed log prices $p_j+e_j$, summed observed log returns telescope to $p_K-p_0+e_K-e_0$. More intermediate bid-ask bounces need not worsen this annual mean estimate. Limit the warning to possible dependence and distortion of short-interval variance. Replace “the opposite” with the precise claim that finer sampling can improve variance estimation under the idealized assumptions. A longer history helps that estimate too.

### 6.19 · gap · §4.5 lines 546–548 - a half-life gives no minimum recovery time

**1.22, 3.5.** The revised answer still concludes “at least three to six months.” With a three-month half-life a shock's excess variance contribution falls to one half and one quarter at those dates. Time to a given tolerance depends on the initial excess and that tolerance. End the illustration at the fractions unless an actual forecast series and definition of normality are supplied. Resolve the November 2016 TODO before naming that episode. The candidate Market Intercept's daily SD that month was 0.681% against a median of 0.938% across full months.

### 6.20 · clarity · §4.5 lines 569–574 - what a larger Herfindahl index proves

**1.27, 2.18.** Line 574's new upper bound can be attained when all specific volatilities are equal. Make the lead-in at line 569 consistent by using “at most” there too. Unequal weights increase $H$ relative to equal weighting but can lower actual specific variance. For uncorrelated stocks with variances 1 and 4, moving from equal weights to $(0.8,0.2)$ raises $H$ from 0.50 to 0.68 and lowers variance from 1.25 to 0.80. Say the upper bound rises. To infer negligible specific risk from this bound alone, show that it is small relative to benchmark variance.

## Chapter appendix and scope

### 6.21 · gap · §4.7 line 601 - the proposed appendix move would lose two labels

**2.13.** The same four subsections appear in §§4.7.1–4 and 14.1.1–4. The TODO proposes replacing `ssc:mf-fmp` and overlooks `eq:factormimickingvariance` at line 40 of `appendix_thematicfactors_wiley.tex`. In a separately authorized move, retain `ssc:mf-fmp` and `ssc:factorestimation` together on §4.7.2 and transfer the equation label to (4.7). Coordinate removal of the originals so Chapter 9 and both later appendix references still resolve. Leave the general appendix untouched in this unit.

### 6.22 · error · §§4.4 and 4.7.6 lines 520, 686–688, 710, 714, 749 - what Varimax identifies

**2.13.** With covariance $I$, Gaussian vectors also need mean zero for invariance under every orthogonal transformation. Heavy tails alone need not select a direction. Let $f=Sg$ with $g$ standard multivariate normal and an independent nonconstant positive scale satisfying $E[S^2]=1$ and $E[S^4]<\infty$. Every marginal has kurtosis $3E[S^4]>3$, yet every rotation has the same law. Center first and whiten on a nonsingular factor space.

For independent standardized components with finite positive excess kurtoses $\kappa_i$, a unit combination has kurtosis $3+\sum_i\kappa_i a_i^4$. Summing over orthogonal directions gives a maximum at signed permutations. Describe this population criterion and distinguish it from sample recovery with additional assumptions in [Rohe and Zeng, Assumption 1 and Theorems 3.1 and 4.1](https://arxiv.org/pdf/2004.05387#page=15). Label 6 and 12 as Gaussian population references. Even a Gaussian sample can produce a nonflat curve. The observed preference concerns the fourth-moment criterion. The rotated fit remains equivalent under (4.13).

### 6.23 · gap · §4.7.6 lines 685–690 - the factor data still need confirmation

**2.13 and the brief.** Line 690 states AXUS4 as a fact while the preceding TODO requests confirmation. The 23 files in `../../factordata/` have 82 complete series on 5,699 dates. Their Market Intercept matches Chapter 3 exactly on all 1,170 overlapping dates. This checks one series over part of the window. The files give only `FactorName,Return,date`. Confirm the substitute for the missing `EQI Wiley/factordata.csv` and the model version with the author. Pending confirmation, describe the actual panel and dates without asserting the product identity.

### 6.24 · error · §4.7.6 lines 692–710 - the endpoints of the comparison

**2.13.** Using the lagged 63-day scaling and symmetric whitening, I obtain the following sums of marginal kurtoses.

| Banks and Software | Sum |
|---|---:|
| Before whitening, correlation −0.144112 | 11.567000 |
| Whitened pair at 0° | 11.437027 |
| Equal absolute weights at 45° | 9.729857 |
| Near the minimum at 51° | 9.643584 |

Call 0° the whitened baseline. Relative to that baseline the equal-mix difference is **1.71**. The 51° difference is **1.79** from unrounded values, while 1.80 comes from subtracting rounded labels. Separate the equal-mix comparison from the empirical extrema at 6.19° and 51.19°.

### 6.25 · gap · §4.7.6 line 692 - the bootstrap target is ambiguous

**2.13.** The text selects 51° using these data and gives [0.92, 2.64]. “The same interval” for Size and Value could use 51°, its own minimum near 64°, or a fresh minimum in every draw. Reoptimizing forces the difference from the minimum to be nonnegative even under a flat population curve. Holding a data-selected angle fixed ignores its selection.

For a reproducible sensitivity check I drew overlapping, noncircular 21-day blocks of the scaled pairs with replacement, truncated to 5,636 days, and centered and whitened each draw again. With R 4.6.1, seed 6006 per pair, 1,000 draws and type-7 percentile endpoints, fixed 51° gives [0.89, 2.68] and [−0.34, 0.90] respectively. The discrepancy alone does not establish an error in the original draws. For an equal-mix question fix 45° for both pairs. This gives [0.77, 2.64] and [−0.45, 0.76]. Specify the statistic, resampling convention and seed, or keep the sweep descriptive and omit the inference.

### 6.26 · error · §4.7.6 line 749 - Building Products keeps a negative loading

**2.13.** With the signs of Table 4.2 and Procedure 4.2 started at the identity, the second loading of Building Products goes from −0.436093 to −0.219782. Its absolute rank falls from third to thirtieth. Say it drops out of the largest four and the four displayed series are now all technology names.

### 6.27 · clarity · §4.6 lines 591–596 and the turn 5 diff - edits outside the recorded rulings

The third takeaway list draws on the original proposal in 2.7. The author's modification asked for supporting evidence, and no separate ruling explicitly requested another list. The changelog discloses the addition. Confirm that recap with the author, or omit it and retain the evidence in §4.1. The diff also strips trailing whitespace on otherwise unchanged lines, including 4, 63, 81, 83–85 and 391. Preserve those original lines under the source-layout rule.

## Build warnings and layout

### 6.28 · gap · §§4.1 and 4.7 lines 91, 688, 780 - three unresolved citations

`latexmk -pdfxe APC_2nd.tex` returned 0 with all targets up to date. The chapter digest in `APC_2nd.fdb_latexmk` matches v1. The log and BibTeX report missing `daniel1997`, `rohe2023` and `merton1980`. They print as question marks on pp. 51, 80 and 85. The proposed entries in the changelog cannot resolve them by themselves.

Have the bibliography owner add the approved records and rebuild. The brief names Rohe and Zeng. Ruling 2.7 explicitly directs the Daniel research, though the 1997 paper is outside the brief's citation list. Merton is optional in 3.7 and absent from both brief and shared bibliography. Confirm permission for the extra keys under the citation rule or use the existing `daniel2020` and retain the mean derivation without the optional attribution.

### 6.29 · gap · §§4.2 and 4.7 lines 240 and 751 - font substitutions

`APC_2nd.log` reports three unavailable bold LibertinePress Math shapes at line 240 and an unavailable italic LibertinePress Mono shape at the Varimax procedure. The regular weight can obscure the distinction between scalar and vector symbols. Check the rendered Greek symbols and use the book's supported math and upright code styles. Refer any shared font changes to the template owner.

### 6.30 · gap · Chapter 4 pp. 47–86 - the chapter exceeds the length target

The chapter occupies 39 content pages (47–85) plus a blank verso before Chapter 5 on p. 87. The brief's upper target is 35. The log records seven underfull vertical boxes at pp. 56–58, 64, 67–68 and 81. Pages 56 and 67 are especially sparse. The §4.6 heading is stranded on p. 75, its box on p. 76. Table 4.2 and Procedure 4.2 each occupy a float page. Reflow the large examples, keep the heading with the box, and place the table and procedure closer to their explanations before considering cuts to the requested study.

VERDICT: fix-first
The regression, portfolio and rotation claims can lead a reader to misattribute PnL or choose the wrong hedge. The Varimax comparison needs a defined contrast and reproducible inference. The build has no fatal errors, but three citations still print as question marks.
