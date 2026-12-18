# Changelog - multifactor

Writer turns append here: what changed, item by item, and why.

## Turn 5 - revise

File changed: `chapter_factorintro_wiley.tex`. Build: `latexmk -pdfxe APC_2nd.tex` exits 0. The chapter now runs from page 47 to page 86 (40 pages; the brief's target is 25-35, see "Open points").

New order of sections: 4.1 From One Factor to Many; 4.2 Loadings, Exposures, and What You Do With Them (new, `sec:loadings`); 4.3 The Machinery of Risk Models (`se:characteristic models`, no longer starred, moved before the FAQ); 4.4 Are All Factors Created Equal? (new, `sec:rotations`); 4.5 starred FAQ (`sec:riskfaq`); 4.6 Takeaways; 4.7 double-starred appendix (new, `sec:multifactorappendix`). All labels and all `\index` entries of the previous version are still there. No line ends with `% keep`.

### Codex (turn 1)

- 1.1 not done - rejected.
- 1.2 done - §4.1: Ross is "then a professor at the University of Pennsylvania", his theory is named (Arbitrage Pricing Theory, new index entry) and cited (`ross1976`), and the result is restated (a factor structure and no arbitrage determine expected returns from the sensitivities). "The same year" is now "1976"; Banz "published part of his thesis in 1981"; "by the mid 70's" is now "Between the mid-70s and the early 80s".
- 1.3 done - §4.1: `sharpe1964` cited; two `%TODO` lines ask for a check of the CAPM naming, the appointments, the list of companies founded and the citation/stadium comparison. Lintner and Mossin are not cited (see "Bibliography problems").
- 1.4 done - Eq. (4.1) and Figure 4.1 use subscripts ($\beta_{i,1} f_1$) instead of superscripts; a paragraph after the equation defines $r_i$ as excess return, $m$, the factor returns, the two subscripts, and says that a joint loading holds the other factors fixed. The Big-Minus-Small equation is tied to Eq. (4.1) and its sign convention is stated.
- 1.5 done - Figure 4.1: side boxes are "Zero-mean residual"; caption says that the stock-specific return is alpha plus residual. Figure 4.4 (`fig:riskmodelprocess`): the box of the regression output is "Idiosyncratic returns $\alpha+\epsilon$".
- 1.6 done - §4.1: cash flow to price is "a valuation measure"; the "profitability" return and portfolio are now "cash flow to price" / "value".
- 1.7 done - §4.1: a positive factor return means higher realized returns in that period for high-ratio stocks; higher expected returns only if the factor return is positive on average.
- 1.8 not done - rejected.
- 1.9 done - footnote on the size effect: the survey's finding is restated (weak on its own, stronger controlling for quality) and a sentence says that a weak premium does not make size useless for risk.
- 1.10 not done - rejected.
- 1.11 not done - rejected.
- 1.12 done - §4.1: the list says that the time-series approach uses changes or surprises, and that portfolio returns are time series too; a new sentence after the list distinguishes the three approaches by what is given; "necessary whenever data are time series" is replaced; "hardly any meaning" is replaced by "not uniquely ordered or signed", with a pointer to §4.4.
- 1.13 not done - rejected.
- 1.14 not done - rejected.
- 1.15 not done - rejected.
- 1.16 not done - rejected.
- 1.17 done as modified - new appendix subsection `ssc:volscaling`: variance of a sum, the two conditions, and the linearity condition (compounding adds terms in $s^4$, negligible for small volatilities), with 1% and 3% daily examples. The FAQ answer points to it.
- 1.18 done - FAQ, absolute return: the unsupported general statement is replaced with the sample figures for 2016-2020 (59% market factor, 65% BAC, 63% KO, from `output/BAC_KO_AXUS4_daily_returns.csv`, excess returns, sample standard deviation).
- 1.19 done as modified - the assumptions and the derivation are in the new appendix subsection `ssc:meanestimation`; the main text only centres the interval on the observed average and points there.
- 1.20 done - FAQ, means: interval counts explained (six and a half trading hours; 1,638 and 9,828 before rounding, in the appendix); the notation clash ($\alpha$, $n$) is resolved in the appendix with $\mu$ and $K$.
- 1.21 done - FAQ: the question now says that predicted volatility is twice the realized one, which agrees with the answer ("overestimation").
- 1.22 done - FAQ: conditional illustration with a three-month half-life (one half after three months, one quarter after six); `%TODO` on the November 2016 example.
- 1.23 done as modified - new §4.2.4: the factor-only formula for predicted beta is stated for a benchmark with low idiosyncratic volatility; the general formula is left as an exercise (the appendix subsection `ssc:mf-betas` has it).
- 1.24 done as modified - FAQ: "In the \emph{raw} Bloomberg beta, all the observations are equal weighted." Nothing else in that answer changed, apart from the sentence required by 2.17.
- 1.25 not done - rejected.
- 1.26 not done - rejected.
- 1.27 done as modified - FAQ, benchmark: the bound is written with the Herfindahl index $H$ (idio variance at most $H\sigma^2_{\max}$); diversified portfolios have $H$ close to zero; equal weights are the example. The assumption of uncorrelated residuals is stated.
- 1.28 done - FAQ, references: the book is attributed to "the same authors with Lisa Goldberg".
- 1.29 not done - rejected.
- 1.30 not done - rejected.
- 1.31 done - §4.3, steps 1 and 2 and caption of Figure 4.4: characteristics known before the open of a day are paired with the returns of that same day, estimated after the close ("previous day" removed).
- 1.32 not done - rejected.
- 1.33 done - §4.3.3 "Three Things the Regression Needs" (estimation universe, weights, a unique answer with the country/industry example); the appendix states full column rank and the identifying constraint.
- 1.34 not done - rejected.
- 1.35 not done - rejected.

### Gemini (turn 2)

- 2.1 done - the roadmap at the end of §4.1 is rewritten; it has three items that match the three sections that follow, then the FAQ and the appendix.
- 2.2 done - sections reordered as listed above: Machinery before the FAQ, FAQ last before the takeaways.
- 2.3 done - same change as 1.21.
- 2.4 done - FAQ on z-scored vs raw: the Excel analogy is removed; the answer says what is invariant and what is not and points to §4.4 and episode 6. The FAQ now comes after the sections that define its terms.
- 2.5 done as modified - §4.3 first paragraph: the unit characteristic gives the "country, or intercept, factor"; the historical beta gives the beta factor, whose return is not the market return. "Market" is not used for either.
- 2.6 done - same change as 1.31.
- 2.7 done as modified - new paragraph after Table 4.1 supports the statement that fundamental models describe expected returns: `daniel1997` (new key), `daniel2020`, and commercial practice since `rosenberg1976`. The takeaway is kept. Sources checked on the web: econpapers pages of the two articles.
- 2.8 done as modified - the rotation material is written in the later section §4.4 (and appendix `ssc:rotationmath`); the roadmap announces it. See question 2 in the done-file.
- 2.9 done - new §4.2: membership and style loadings, z-scoring in words, loadings (stock) vs exposures (portfolio), attribution (Eq. 4.2, `eq:multifactorattribution`), risk with correlated factors (Procedure 4.1, `proc:multifactorvol`, Figure 4.2, `fig:factorangle`).
- 2.10 done - new §4.2.4 "Predicted Beta".
- 2.11 done - ten-stock, three-factor example in six episodes (Examples 4.1-4.6), Figures 4.2, 4.3 and 4.5, Insights 4.1-4.3, Procedure 4.1.
- 2.12 done - §4.3.1 (the regression turned on its side, Figure 4.3 `fig:crosssection`) and §4.3.2 (why a regression coefficient is a portfolio return; unit/zero exposures; episode 5).
- 2.13 done in this file only - new appendix §4.7 with Factor Model, Factor-Mimicking Portfolios, Percentage Idio Variance, Betas (copied from `appendix_thematicfactors_wiley.tex` §1.1-1.4, with new labels `ssc:mf-*`), Equivalent Models, the Varimax study, and the two conventions. The originals could not be removed: that file is not in this unit. A `%TODO` records it.
- 2.14 done - §4.1: new paragraph defining the covariance matrix and the estimation problem (12.5M numbers against 6.3M observations).
- 2.15 not done - left blank by the author.
- 2.16 done - same changes as 1.4 and 1.5; Figure 4.4 writes the regression as $\mathbf r=\mathbf B\mathbf f+\boldsymbol\alpha+\boldsymbol\epsilon$ and the covariance as $\boldsymbol\Omega_f$.
- 2.17 done - FAQ (Bloomberg beta) and §4.2.4: predicted beta is distinguished from the loading on the Beta factor.
- 2.18 done - FAQ: "variables", equal-variance condition and limits of the square-root rule; folded-normal answer; means answer; typos in the benchmark answer ("The sum", "is is", "large-cap", "enable the PM").
- 2.19 not done - left blank by the author. The opening box is unchanged.
- 2.20 done - the `%TODO: zero idio vol` line and the commented-out block at the end of the file are removed.
- 2.21 done - Insight 4.2 (`ins:modelblind`) "What a fundamental factor model can and cannot see".

### Grok (turn 3)

- 3.1 done - same change as 1.7; the paragraph added for 2.7 says that expected return is alpha plus loadings times expected factor returns.
- 3.2 done - §4.3 step 2 and appendix: the model does not know the alphas, so the regression residual estimates alpha plus residual; Figure 4.4 says so.
- 3.3 not done - rejected.
- 3.4 done as modified - FAQ, units: "A \$10m annualized volatility means that the standard deviation of the PnL distribution at the end of the year is \$10m."
- 3.5 done - FAQ, predicted vs realized: the opposite miss (prediction below realized) is described as the more dangerous one.
- 3.6 not done - left blank by the author.
- 3.7 done - FAQ, means: a longer history helps, not a finer sampling ($\sigma/\sqrt{T}$; 30% volatility gives plus or minus 59% after one year and 12% after twenty-five); `merton1980` cited in the appendix (new key).
- 3.8 done - same change as 2.4; §4.4 states the rule (invertible recombination) and the condition for z-scoring (a country factor).
- 3.9 done - §4.3.3 (no unique answer with country plus all industries; factor returns are estimates, with noise); timing as in 1.31.
- 3.10 done - Table 4.1 caption defines "Performance" and says which time-series models the row refers to (`fama1993a` models are not rated); the statistical-model sentence is fixed as in 1.12.
- 3.11 not done - rejected.

### Changes not tied to a single item

- Opening paragraph of §4.1 links the chapter to Insight 3.2 of the previous chapter (needed by 2.2/2.11 to motivate more than one factor).
- `\clearpage` before the appendix section, so that the floating takeaway box is printed before the appendix starts.
- The takeaway box has a third list (loadings/exposures, cross-sectional regression, rotation). Its first two lists are unchanged.

### %TODO lines in the chapter

1. §4.1 (two lines): check CAPM naming, appointments and dates, companies founded by Rosenberg, and the citation/stadium comparison.
2. FAQ, predicted vs realized: November 2016 is listed as a large volatility event; in the factor data the market factor's volatility that month was below typical. Specify the portfolio or factors meant.
3. Appendix, start: §1.1-1.4 of `appendix_thematicfactors_wiley.tex` are now duplicated here; when they are removed there, move `\label{ssc:factorestimation}` to the FMP subsection of this chapter.
4. Appendix, Varimax: confirm the dataset (see below).

### Numbers: where they come from

- Ten-stock example: all inputs are on the page (episode 1 table, episode 2 positions, episode 3 returns, episode 4 volatilities and correlations). Every other number follows from them and was recomputed by script: OLS factor returns (0.55, -0.10, 0.20)%, FMP weights, exposures (10, -25, 87.5), PnL 190 = 255 - 65, factor variance 94,375, idio variance 274,375, Model II and Model III figures, weighted-regression returns (0.615, -0.198, -0.007)%, FMP noise 0.57%.
- Folded-normal FAQ: `output/BAC_KO_AXUS4_daily_returns.csv`, columns `market_pct`, `bac_pct`, `ko_pct`, 1,259 days; mean absolute return divided by sample standard deviation = 0.588, 0.647, 0.629.
- Varimax study: `../../factordata/factor_returns_1998.csv` ... `factor_returns_2020.csv` (82 series, 5,699 dates). Each series divided by its trailing 63-day standard deviation, lagged one day: 5,636 days. Two-factor sweep: symmetric whitening of the pair, rotation by 0-90 degrees, sum of the two fourth moments. Bootstrap: 21-day blocks, 1,000 draws. Many factors: SVD of the standardized 82 columns, first four components, Varimax on the scores (Procedure 4.2). The scripts were run in a temporary folder; this turn may write three files only, so they are not in the repository. Procedure 4.2 and this paragraph are enough to reproduce the figures. The "Market Intercept" series of this dataset equals `market_pct` of the CSV above on all 1,170 common dates.

### Bibliography entries to add

```bibtex
@article{daniel1997,
  author  = {Daniel, Kent and Titman, Sheridan},
  title   = {Evidence on the Characteristics of Cross Sectional Variation in Stock Returns},
  journal = {The Journal of Finance},
  volume  = {52},
  number  = {1},
  pages   = {1--33},
  year    = {1997}
}

@article{rohe2023,
  author  = {Rohe, Karl and Zeng, Muzhe},
  title   = {Vintage Factor Analysis with Varimax Performs Statistical Inference},
  journal = {Journal of the Royal Statistical Society Series B: Statistical Methodology},
  volume  = {85},
  number  = {4},
  pages   = {1037--1060},
  year    = {2023},
  doi     = {10.1093/jrsssb/qkad029}
}

@article{merton1980,
  author  = {Merton, Robert C.},
  title   = {On Estimating the Expected Return on the Market: An Exploratory Investigation},
  journal = {Journal of Financial Economics},
  volume  = {8},
  number  = {4},
  pages   = {323--361},
  year    = {1980}
}
```

Before adding, check that the shared bibliography does not already hold these under another key. `rohe2023` is the source named in the brief; `daniel1997` follows the ruling on 2.7; `merton1980` is the optional reference of item 3.7.

### Bibliography problems (file is read-only)

- `lintner1965` and `mossin1966` list W. F. Sharpe as author. Not cited for that reason.
- `jurczenko2015`: the editor is spelled "Jurczenco"; it prints that way in the FAQ.

### Compile

- Errors: none.
- Warnings caused by this turn: three undefined citations (`daniel1997`, `rohe2023`, `merton1980`) until the entries above are added. No undefined references, no duplicate labels, no overfull boxes in the chapter.

### Open points

- Length: 40 pages against a target of 25-35. About four of them are white space left by example boxes that cannot break across pages. The natural cut, if one is wanted, is the "Many factors" part of the Varimax subsection (Table 4.2 and Procedure 4.2, about two and a half pages).
- The FAQ answer on z-scored vs raw factors lost its Excel analogy (items 2.4 and 3.8 show it is wrong). This is the only passage of the old text that was removed and not replaced in kind.
