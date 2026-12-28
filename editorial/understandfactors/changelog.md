# Changelog - understandfactors

Writer turns append here: what changed, item by item, and why.

## Turn 5 - revise

Agent: Claude Code. File changed: `chapter_factoradvanced_wiley.tex`. Section, figure, table and box numbers are those of the PDF built at the end of this turn.

### Items

- 1.1 not done - rejected ("fixed"). The opening paragraph changes only under 2.18.
- 1.2 done - Figure 5.1 caption: AXUS4 medium-horizon, 82 factors, April 4, 2007 to December 29, 2017, returns divided by prior 63-day volatility, "Market" is the country factor.
- 1.3 done - §5.1: the numbered rectangles are "correlations between groups"; cluster averages (0.44, 0.34, 0.79) and rectangle averages (+0.25, +0.18, +0.17, +0.15, -0.22, -0.34); supply chain marked as my reading; new paragraph on membership versus style; Short Interest and AMH said to be outside the 82 factors.
- 1.4 done - captions of Figures 5.2, 5.3, 5.5, 5.6, 5.12: running sum of daily returns, in decimals, January 2, 1998 to August 25, 2020, short-horizon model.
- 1.5 done - §5.2.1: "unit loading", exposure as the sum of net market values, the single-country-factor condition, plus signs in the display. Loading for a stock and exposure for a portfolio in §5.2.
- 1.6 done - Table 5.3 rebuilt: one country and one sector per company (ATD, L, WMT out of Financials; F and WMT in the US), names, sector mapping and listing in the caption; commented R input updated. `%TODO` on MGI, L, BBD.
- 1.7 done (as ruled) - §5.2.1: a weighted average that can be negative on a day; the positive expected return is stated as the long-run assumption of Chapter 3; 7.6% a year, -72 points in 2007-2009. No detail on constraints.
- 1.8 done (as ruled, slowly) - §5.2.2: who gets the common part, industry return as a return relative to the market, Chapter 4's numbers (0.70%, 0.40%, 0.55%, +-0.15%), the half-dollar long/short portfolio; Insight 5.1 updated; footnote on fractional memberships; holdings count of the style portfolios (3,142) with a `%TODO` for the industry portfolios.
- 1.9 done - §5.2.3: Chapter 3 reference; S&P 500 versus Russell 3000 qualified; the exponential illustration separated from the model's own estimation (six months of daily returns, tapered ends, Scholes-Williams).
- 1.10 done - footnote: weights (1-w)w^t, mean age w/(1-w) = 80 days for w = 80/81.
- 1.11 done - §5.2.3: three objects (flat line, betting against beta, the model's factor); Example 5.2 (-4% and +2.67%); factor return -3.2% a year, positive in 8 of 22 years; the expected-PnL claim qualified.
- 1.12 done (as modified) - "fell from 0.69 at the beginning of September 2008 to 0.55 by October 20, 2008 ... and was back to 0.67 by year end".
- 1.13 not done - rejected.
- 1.14 done - §5.2.3: the z-scored benchmark beta is zero only with the benchmark's own weighted average; the model centres on the capitalization-weighted average.
- 1.15 done - §5.2.4: the model's definition, total versus idiosyncratic volatility (footnote), -6.2% a year and 5.5% volatility, "in historical tests, before trading costs".
- 1.16 not done - left blank. Overlap to check: the second bullet of §5.2.4, the paragraph after it and the profitability footnote were rewritten under 3.7 and 2.6, which are accepted and ask for part of what 1.16 asks.
- 1.17 done (as modified) - the phrase is replaced exactly; "(see EQI, reference)" is `\citep[see][]{paleologo2025}`, with a `%TODO` for the chapter or section.
- 1.18 done - captions of Figures 5.8 and 5.10: deviations from the full-sample drift, units, January 9, 2007 to January 13, 2020; the text quotes uncentred returns.
- 1.19 done - §5.4.1: short interest defined in shares before the metrics; the five metrics restated; positions, flow and loans kept apart; the spacing hack removed.
- 1.20 done - §5.4.1: Boehmer et al. numbers; dispersion is of analysts' earnings forecasts; Diether et al. (2009) is about daily flow; explanations stated as possible.
- 1.21 done - §5.4.1: gain bounded, loss unbounded; skewness positive, 33 days above +3 against 19 below.
- 1.22 done (in footnotes, as ruled) - §5.4.2: scope and dates of Form 13F; 135 = 90 + 45; the 137-day example.
- 1.23 done (as modified, in a footnote) - §5.4.2: qualifications on the holdings series and on the untested statements; `%TODO` on provider and construction.
- 1.24 done - Figure 5.9 nodes and caption, and the text: the two factors measure common positions, not forced trades.
- 1.25 done (as modified) - only "1980s" to "1990s".
- 1.26 done - Table 5.5: the six returns of November 28, 2018 to November 27, 2019 (47.7, 39.1, 20.9, 14.0, 11.8, 8.4), dates in the caption.
- 1.27 done - Table 5.5: TF positions are $3M in proportion to the returns (sum 141.9%); MO has $4M gross; arithmetic in the text.
- 1.28 done - §5.5.1 term structure: statements are about winners relative to losers; Novy-Marx's 12-7 against 6-2 months (1.20% and 0.67% a month); long-term reversal at three to five years.
- 1.29 done - Figure 5.13 caption and text: daily returns divided by 63-day volatility, medium-horizon model, April 4, 2007 to December 29, 2017; -1.70 against -1.64; 21 days below -3, 9 above +3; worst -8.7.
- 1.30 done - §5.5.1: "suggests, without proving it"; LTD is a probability; Chabi-Yo et al. 0.36% a month; Ruenzi-Weigert 11.9% to 1.8% (50 yearly returns) and 11.6% to 8.6% (23 markets).
- 1.31 done - Example 5.6: the factor return does not say which side lost; Daniel-Moskowitz: market +26%, losers +163%, winners +8%.
- 1.32 done - Example 5.6: -3.1% in February-March 2016; CHK and SDRL closing prices and dates; `%TODO` on the energy concentration.
- 1.33 done - §5.5.1 Merton paragraph: payoff of the option, sensitivity in percentage terms, footnote with a Black-Scholes example (3.7% and 6.3%), "one way, not the only one", limits (commodities, currencies).
- 1.34 done (as modified) - "tends to hold".
- 1.35 done - §5.3.1: BTOP defined; three-factor model cited as `fama1993a` and described; the 1992 result qualified.
- 1.36 done - §5.3.1: denominators of the five ratios; the Lakonishok-Shleifer-Vishny attribution; flow-to-stock sentence.
- 1.37 done - the two MSCI Barra attributions are removed, with a `%TODO`; the Axioma statement is limited to the model of this chapter.
- 1.38 done - Earnings Yield: two terms, weighted three to one.
- 1.39 done - §5.3.1: duration reading made conditional; Petkova is about HML returns; Chen-Zhang and Griffin-Lemmon stated with their limits (14% against 3% to 5.5%).
- 1.40 done - §5.3.1: Cochrane's condition; Black et al. as a long-run association, 1959-2005.
- 1.41 done - "next year's" in the three Gordon displays; the three assumptions stated.
- 1.42 done - Example 5.3 with numbers (6.6%, payout 0.5, yields 4% and 6%, growth 4.6% and 3.6%); the revision sentence conditioned on return and payout; LSV numbers (21% and 8%; 9.5% and 8.8%).
- 1.43 done - closing takeaways of §5.3: about 2% volatility against 3.7% and 7.4%; Value -17 points (May 17, 2007 to March 6, 2009), Earnings Yield almost -10, Profitability +113; the PnL statement qualified.
- 1.44 done in part - the bibliography is read-only: corrections are listed below for its owner. In the text the Fama-French paper is called "their 1992 paper".
- 2.1 done - four sets in the order of the sections; "style" only for continuous characteristics; every set has a section; takeaway list updated (old items 1 and 2 merged).
- 2.2 done - see 1.6.
- 2.3 done - see 1.2, 1.4, 1.18, 1.29.
- 2.4 done - "The next factor"; Chapter 3.
- 2.5 done - see 1.11; Insight 5.2.
- 2.6 done - "(profitability)"; the two profitability ratios moved from the Value list to §5.3.2; bullet references recounted; Earnings Yield (1.38).
- 2.7 done - see 1.27.
- 2.8 done - three to five years; the "15 months" example is removed.
- 2.9 done - thesis paragraph in §5.1; introbox items 1 and 3 and the closing sentence of the takeaways; Examples 5.1-5.8, Insights 5.2-5.7; §5.6 with Tables 5.6, 5.7 and Procedure 5.1.
- 2.10 done - Tables 5.1 and 5.2 with their reading; group names match the axis labels.
- 2.11 done - Example 5.1 (the KO/BAC pair of Chapter 3) and Insight 5.2; industries as returns relative to the country factor.
- 2.12 done - §5.2.3: estimation practices, three mechanisms (constraints, lottery demand, good and bad beta), compression and what it does to a hedge, return profile. The drivers of beta of Chapter 3 are referred to, not repeated.
- 2.13 done - §5.4 opening (definition, three ways, two mechanisms, Figure 5.7, Baltas's evidence); Short Interest (sign, fees, loan risk, 2007-2012 against 2013-2019); AMH; §5.4.3 (Table 5.4, return-based measure, correlations, Figure 5.11); Example 5.4; Insight 5.4.
- 2.14 done - §5.5.1: 12-1 definition, residual momentum, factor of factors with Example 5.5, earnings momentum, crash anatomy (Example 5.6, beta asymmetry), LTD, Example 5.7, Insight 5.5.
- 2.15 done - §5.5.2: sign convention, Figure 5.14, statistics, Da-Liu-Schaumburg, Example 5.8, Insight 5.6.
- 2.16 done - §§5.3.2-5.3.4, the paragraph reconciling duration and distress, Gordon assumptions, Insight 5.3; see 1.43.
- 2.17 done - §5.2.4: rebounds of 2009 and 2020, bond sensitivity and the rate scenario, total versus idiosyncratic. The sample ends on August 25, 2020, so "late 2020" is not covered.
- 2.18 done - opening paragraph: two jobs of a factor, three explanations; "trends" dropped.
- 2.19 done - order: overview, economic environment, company, crowding, technical, synthesis, takeaways.
- 2.20 done - the z-score display and the beta-formula display are dropped; the text refers to Chapters 3 and 4 and says what a zero Market Sensitivity exposure means.
- 2.21 done - `\chaptermark` moved; plus signs; Technology example; half-life; "interquartile"; short interest before its metrics; 90 + 45; the long momentum paragraph split, out-of-the-money glossed; bank remark; `\citet` as subject; "hight", "dispersion belief", "C/F", "earning-to-price".
- 2.22 done - sizing, hedging and limits are referred to Chapters 8 and 9.
- 2.23 done - Figures 5.7 and 5.15 (`apmflowchart`); Figure 5.11 from two existing unused assets. I could not regenerate the existing plots, so their scales are unchanged.
- 3.1 not done - rejected. The sentence is replaced under 1.3 and 2.1; `\index{Factors!Style}` kept.
- 3.2 done - see 1.6.
- 3.3 not done - rejected.
- 3.4 done - see 1.10; the one-day illustration is replaced by the 56-day half-life.
- 3.5 not done - rejected; the passage follows 1.14 and 2.20.
- 3.6 done (as modified) - I reread Frazzini and Pedersen (Section on funding shocks, Proposition 4, Table 10): betas compress toward one when a common funding shock dominates returns; their cross-sectional standard deviation of betas is 0.34 in calm credit markets and 0.29 in turbulent ones. The text now says "related, but not identical" to correlations going to one.
- 3.7 done - §5.2.4: the second bullet states what each of the three papers finds; a paragraph separates the academic tests from the factor of the model; the footnote no longer deduces the profitability premium; "have had", not "have". Ratios: see 2.6.
- 3.8 not done - rejected; the passage follows 1.24.
- 3.9 not done - rejected; the table follows 1.26, 1.27, 2.7.
- 3.10 done - see 1.28 and 2.8; Goyal-Wahal for markets outside the US; "cumulative" removed from the Q-Q caption.
- 3.11 done - see 1.30; "redundant" and "become insignificant" removed; sample sizes given; the tension with rebound crashes noted.
- 3.12 not done - rejected; the paragraph follows 1.33.
- 3.13 not done - rejected; the citations follow 1.35 and 1.39.

### Removed or merged

The z-score display and the beta-formula display (2.20); the two MSCI Barra attributions (1.37); the "15 months" example (2.8, 3.10); the `$ $\\` line (2.21); takeaway items 1 and 2 merged (2.1). The commented notes at the end of the file are unchanged.

### %TODO lines in the file

MGI, L, BBD identities (Table 5.3); holdings count of industry factor portfolios; MSCI Barra attributions; Liquidity sign against the academic evidence; chapter or section of EQI; comparison of the five short-interest metrics; provider, construction and orientation of the short interest series; the same for the holdings series; sector attribution of the momentum loss of February-March 2016.

### Bibliography entries to add

Fourteen new keys, none in `../../bibliography.bib`. Data are from the Summaries of the brief; `paleologo2025` is the book named in ruling 1.17.

    @article{ang2006a, author={A. Ang and R. J. Hodrick and Y. Xing and X. Zhang}, title={The Cross-Section of Volatility and Expected Returns}, journal={Journal of Finance}, volume={61}, number={1}, pages={259--299}, year={2006}}
    @article{bali2008, author={T. G. Bali and N. Cakici}, title={Idiosyncratic Volatility and the Cross Section of Expected Returns}, journal={Journal of Financial and Quantitative Analysis}, volume={43}, number={1}, pages={29--58}, year={2008}}
    @unpublished{bali2015, author={T. G. Bali and S. J. Brown and S. Murray and Y. Tang}, title={Betting against Beta or Demand for Lottery?}, note={Working paper}, year={2015}}
    @article{baltas2019, author={N. Baltas}, title={The Impact of Crowding in Alternative Risk Premia Investing}, journal={Financial Analysts Journal}, volume={75}, number={3}, pages={89--104}, year={2019}, doi={10.1080/0015198X.2019.1600955}}
    @techreport{blitz2014a, author={D. Blitz and B. {van der Grient} and P. {van Vliet}}, title={Interest rate risk in low-volatility strategies}, institution={Robeco}, type={Research white paper}, year={2014}}
    @article{cohen2007, author={L. Cohen and K. B. Diether and C. J. Malloy}, title={Supply and Demand Shifts in the Shorting Market}, journal={Journal of Finance}, volume={62}, number={5}, pages={2061--2096}, year={2007}}
    @article{da2014a, author={Z. Da and Q. Liu and E. Schaumburg}, title={A Closer Look at the Short-Term Return Reversal}, journal={Management Science}, volume={60}, number={3}, pages={658--674}, year={2014}}
    @unpublished{ehsani2017, author={S. Ehsani}, title={Factor Momentum and the Momentum Factor}, note={Working paper, SSRN 3014521}, year={2017}}
    @article{engelberg2018a, author={J. E. Engelberg and A. V. Reed and M. C. Ringgenberg}, title={Short-Selling Risk}, journal={Journal of Finance}, volume={73}, number={2}, pages={755--786}, year={2018}, doi={10.1111/jofi.12601}}
    @article{goyal2015, author={A. Goyal and S. Wahal}, title={Is Momentum an Echo?}, journal={Journal of Financial and Quantitative Analysis}, volume={50}, number={6}, pages={1237--1267}, year={2015}}
    @unpublished{khandani2007, author={A. E. Khandani and A. W. Lo}, title={What Happened To The Quants In August 2007?}, note={Working paper, SSRN 1015987}, year={2007}}
    @unpublished{novymarx2015, author={R. Novy-Marx}, title={Fundamentally, Momentum Is Fundamental Momentum}, note={Working paper}, year={2015}}
    @book{paleologo2025, author={G. A. Paleologo}, title={The Elements of Quantitative Investing}, publisher={Wiley}, year={2025}}
    @article{zhang2005a, author={L. Zhang}, title={The Value Premium}, journal={Journal of Finance}, volume={60}, number={1}, pages={67--103}, year={2005}}

To verify by the owner: the year of `novymarx2015` (the summary gives no date) and whether `bali2015`, `ehsani2017` and `khandani2007` should be cited in their later published versions.

Corrections to existing entries (1.44): `fama1993` is the 1992 paper; `chen1988` appeared in 1998; `petkova2006` is by Ralitsa Petkova; `beveratos2014` is a 2017 article, 44(1), 91-103; `asness2013` is volume 68; `cowles1937` is pages 280-294; `ruenzi2018` appeared in Economics Letters; `sec13f` needs a supported type and the form's date.

### Numbers recomputed

With scratch scripts outside the repository, from `../../factordata/factor_returns_YYYY.csv` (AXUS4 short-horizon, 5,699 days), the AXUS4 daily model files (loadings and predicted betas of BAC and KO on January 2, 2018; 3,142 holdings on December 29, 2017), the medium-horizon factor returns (Figure 5.13) and `figures/CIG_revised.csv` (the two proxies). All entries of Tables 5.1, 5.2, 5.6, 5.7 and of the tables in Examples 5.4 and 5.5, and every return, date and count quoted in the text. Table 5.5 and the CHK and SDRL prices are from the critic's note (1.26, 1.32). Numbers from papers are from the Summaries of the brief. Definitions of the model's loadings are from the AXUS4 style handbook (a draft), which is not cited.

### Build

`latexmk -pdfxe APC_2nd.tex` from the repository root, after the last edit: exit 0, 410 pages, no errors.

- Undefined citations: the fourteen new keys above (pp. 120-158). They go away when the entries are added. `daniel1997` and `merton1980` are in other chapters.
- No undefined reference, duplicate label or overfull box in the chapter. Eleven `Underfull \vbox` warnings (pp. 105, 117, 119, 120, 122, 144, 151, 153, 154, 155, 158): pages that stop short before a box that cannot break.
- Layout: five tables were wider than the page or their box; they now use a smaller column gap or shorter headers, with no number changed. Figure 5.11 is placed after Example 5.4, because before it the box ran off the page.

Content, not compile:

- The chapter runs from p. 105 to p. 163: 59 pages, against the 30-40 of the brief and about 27 before. By section: 5.1 six pages, 5.2 sixteen, 5.3 nine, 5.4 nine, 5.5 fourteen, 5.6 and the takeaways five. Every addition answers an accepted item; I tightened my own prose but did not drop any of them.
