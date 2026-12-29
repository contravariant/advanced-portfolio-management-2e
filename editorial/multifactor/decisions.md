# Decisions - multifactor

Yours alone. turns.py lists each round's items here; you rule on them.

## Turn 4 - your decisions
<!-- turns: turn 4 -->
<!-- After each '=>' write: accept | reject | modify: <what to do instead>.
     Items you leave blank are not implemented. -->
- 1.1 (error, codex) §4.1 lines 12, 48 - the cited tests and the CAPM restriction => reject
- 1.2 (error, codex) §4.1 lines 12, 48–50 - what Ross assumed and when => accept
- 1.3 (gap, codex) §4.1 lines 12, 48, 50, 57 - historical attributions and citation counts => accept
- 1.4 (clarity, codex) §4.1 Figure 4.1 and (4.1), lines 16–47 - factor indices and joint loadings => accept
- 1.5 (error, codex) §§4.1, 4.3 Figures 4.1–4.2, lines 17–41, 166, 197 - the stock-specific return => accept
- 1.6 (error, codex) §4.1 line 48 - what cash flow divided by price measures => accept
- 1.7 (error, codex) §4.1 line 48 and §4.4 lines 211–214 - realized contributions and expected returns => accept
- 1.8 (error, codex) §4.1 lines 50–56 - size evidence does not imply a second common shock => reject
- 1.9 (gap, codex) §4.1 line 57, footnote 1 - scope of the size evidence => accept
- 1.10 (gap, codex) §4.1 line 58 - matrix size, bytes and historical claims => reject
- 1.11 (gap, codex) §4.1 lines 60, 86 - counting factors and measuring success => reject 
- 1.12 (error, codex) §§4.1, 4.4 lines 62–67, 205–211 - which inputs determine the approach => accept
- 1.13 (gap, codex) §4.1 lines 64–78, Table 4.1 - fit, rankings and prevalence => reject
- 1.14 (clarity, codex) §4.2 lines 93–94 - centering the predictor => reject
- 1.15 (error, codex) §4.2 line 94 - what survives a change of factor coordinates => reject
- 1.16 (error, codex) §4.2 lines 95–96 - units, standard deviation and gross value => reject
- 1.17 (gap, codex) §4.2 lines 98–101 - annualization => modify: clarify that the volality scales over aggregation with respect to time assuming linearity (small vols so that the quartic term goes away). This goes in an appendix of course.
- 1.18 (error, codex) §4.2 lines 103–109 - heavy tails and the 80% rule => accept
- 1.19 (gap, codex) §4.2 lines 111–116 - frequency, elapsed time and drift => modify: accept but make sure is in the appendix
- 1.20 (error, codex) §4.2 lines 114–115 - the confidence interval is centered on the unknown => accept
- 1.21 (clarity, codex) §4.2 lines 118–119 - direction of the forecast miss => accept
- 1.22 (gap, codex) §4.2 line 119 - dates and the three-to-six-month recovery => accept
- 1.23 (gap, codex) §4.2 lines 120–124 - beta to a portfolio benchmark needs its covariance => modify: mention that the formula holds in the case of benchmark with low idio vol. The general formula is left as an exercise
- 1.24 (error, codex) §4.2 lines 121–124 - historical beta need not be equally weighted => modify: 1. distinguish that the *raw* Bloomberg beta are equal-weighted. Don't touch the rest
- 1.25 (error, codex) §4.2 lines 125–127 - the benchmark and the cited table => reject
- 1.26 (error, codex) §4.2 lines 127–137 - omitted covariances and a bound used as an equality => reject
- 1.27 (error, codex) §4.2 line 137 - normalization does not ensure diversification => modify: express the bound using Hefindahl index and then say that for diversified portfolios H -> 0 and the result follows
- 1.28 (error, codex) §4.2 line 139 - authors and editor => accept
- 1.29 (error, codex) §4.3 line 142 - a beta characteristic and the market return => reject
- 1.30 (error, codex) §4.3 line 144 - large moves do not identify weak persistence => reject
- 1.31 (clarity, codex) §4.3 Figure 4.2 caption and lines 196–198 - which day's characteristics => accept
- 1.32 (error, codex) §4.3 Figure 4.2 lines 154–172 and step 2 - the missing intercept vector => reject
- 1.33 (gap, codex) §§4.1, 4.3 lines 63, 197–200 - uniqueness of the regression and portfolio weights => accept
- 1.34 (error, codex) §§4.1, 4.3 lines 48, 197, 200 - which factor return a portfolio replicates => reject
- 1.35 (gap, codex) §4.3 Figure 4.2 lines 168–190 and step 3 - what the estimated histories measure => reject
- 2.1 (error, gemini) §1 (lines 84–88) - broken roadmap promises a nonexistent factor catalog and misstates the next section => accept
- 2.2 (gap, gemini) whole chapter (order & starring) - core machinery is hidden behind `\starsection` and placed after the FAQ => accept
- 2.3 (error, gemini) §2 FAQ Q6 (lines 118–119) - volatility underestimation and overestimation are conflated => accept
- 2.4 (error, gemini) §2 FAQ Q1 (lines 93–94) - centering analogy is wrong and leans on undefined terms => accept
- 2.5 (error, gemini) §3 (line 142) - market beta as a characteristic is conflated with the market portfolio => modify: do not call it the 'country/market' factor, but the 'country/intercept' factor to avoid confusion
- 2.6 (error, gemini) §3 (lines 196–197) - timing mismatch between morning loadings and previous-day returns => accept
- 2.7 (error, gemini) §4 Takeaways (lines 211–215) - claims fundamental risk models describe expected returns without support => modify: search the internet for supporting evidence: commercial models use characteristics, and the work of Kent Daniel and collaborators
- 2.8 (gap, gemini) missing section (against brief) - rotations and rotational invariance ("Are all factors created equal?") are absent => modify: this will be written in later sections. Make the roadmap clear
- 2.9 (gap, gemini) §1 & missing section (against brief) - loadings are never taught in depth => accept
- 2.10 (gap, gemini) whole chapter (against brief) - missing bridge to portfolio exposures, multi-factor attribution, correlated factor risk, and predicted beta => accept
- 2.11 (gap, gemini) whole chapter (against brief) - no worked multi-factor example and sparse visuals/boxes => accept
- 2.12 (gap, gemini) §3 (lines 197–200) - cross-sectional regression and factor-mimicking portfolios are asserted without intuition => accept
- 2.13 (gap, gemini) missing chapter appendix (against brief) - mathematical appendix and Varimax empirical study are not yet in the chapter => accept
- 2.14 (gap, gemini) §1 (lines 12 & 58) - motivation for multi-factor models skips residual correlation and statistical dimensionality => accept
- 2.15 (gap, gemini) §1 Table 1 (lines 60–82) - statistical models are hand-waved and "Performance" in Table 1 is undefined => accept
- 2.16 (clarity, gemini) §1 & §3 (Fig. 1, eq. (1), line 53, Fig. 2, line 197) - notation shifts and stops across the chapter and from Chapter 3 => accept
- 2.17 (clarity, gemini) §2 FAQ Q2, Q7, Q8 (lines 95–96, 120–124) - forward references to undefined terms and loose volatility phrasing => accept
- 2.18 (clarity, gemini) §2 FAQ Q3, Q4, Q5, Q9 (lines 98–117, 126–137) - missing assumptions, unshown backward reference, and regime limits => accept
- 2.19 (clarity, gemini) introbox (line 8) - opening claim undercuts motivation for the rest of the chapter and book => accept
- 2.20 (clarity, gemini) §2 FAQ (lines 90–140) - what could be condensed or regrouped to improve flow => accept
- 2.21 (idea, gemini) §3 / new sections - add a concise box on where fundamental factor models break down => accept
- 3.1 (error, grok) opening and takeaway — a positive factor return is not a higher expected return => accept
- 3.2 (error, grok) the flowchart, the estimation figure, and the appendix are three different models => accept
- 3.3 (error, grok) FAQ on the benchmark — Pythagoras is the wrong theorem, and the general claim is false => reject
- 3.4 (error, grok) FAQ on units — volatility is not a range, and it is not independent of gross market value => modify: just say that the standard deviation of the PnL distribution at the end of the year is $10m
- 3.5 (error, grok) FAQ on a model vol at half of realized vol — the question and the answer describe opposite failures => accept
- 3.6 (error, grok) the history cites a rejection as a confirmation, and the "mid-70s" trio is not three mid-70s papers =>
- 3.7 (error, grok) FAQ on the mean — more observations do help, if they are more years => accept
- 3.8 (error, grok) FAQ on z-scoring — the experiment does not show what the question asked, and "mix and match" is false => accept
- 3.9 (error, grok) the cross-section is presented as having a unique answer; the model in the next chapter does not => accept
- 3.10 (gap, grok) the comparison table ranks "performance" without a metric, and its time-series column is not the time-series model in the literature => accept
- 3.11 (error, grok) FAQ on absolute returns — heavy tails do not imply the ratio is below 0.8 => reject
