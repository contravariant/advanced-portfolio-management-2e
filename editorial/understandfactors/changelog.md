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

## Turn 8 - revise

Agent: Claude Code. File changed: `chapter_factoradvanced_wiley.tex`. Rulings: `decisions.md`, "Turn 7 - your decisions". Section, figure, table and box numbers are those of the PDF built at the end of this turn. Two figures are gone, so the numbers have moved: the old Figures 5.12, 5.13 and 5.14 are now 5.11, 5.12 and 5.13.

### Items

- 6.1 done - §5.1, reading of Table 5.2: "a dollar of exposure to the country factor contributed 7.6 cents a year on average, on that line of the attribution"; "and none to the others" is gone. §5.2.2: the industry portfolio is short a basket of all the industries "with the weights of that rule"; a new sentence says that its exposure to the other industries is not zero; the extra stocks eliminate the exposure "to the country factor and to the style factors in the model".
- 6.2 done as modified - §5.2.2: "usually ranging in the thousands" is kept. New sentence: every factor portfolio, industry or style, comes from one regression on the whole estimation universe (Section 4.3) and holds nearly all its stocks, 3,142 on December 29, 2017. The %TODO is deleted.
- 6.3 done - §5.1, list under Figure 5.1. Group 2: "five of these industries, from Construction & Engineering to Machinery". Group 4: the names are given as examples "among the four industries on one side" and "among the six on the other", and the 0.15 is "over the whole rectangle".
- 6.4 done - §5.2.1: "two prolonged bear markets, and the sharp sell-off of 2020"; the 72 points of 2007-2009 are kept, and the fall of 41 points between February 19 and March 23, 2020 is added.
- 6.5 done as modified - Table 5.3: the MGI row is deleted (also in the commented R input), the first column is headed "Company code", L is Loblaw and BBD.B is Bombardier. The %TODO is deleted.
- 6.6 done - §5.2.3, with 6.31: the z-score paragraph now refers to Section 4.2 and states the two cases. For a dollar-neutral portfolio a Market Sensitivity exposure of zero means that longs and shorts have the same dollar beta, measured with the raw betas; for a fully invested portfolio it means that each dollar has the average beta that the model subtracted. In neither case does it fix the predicted beta (Insight 5.2). The three normal percentiles and the sentence on rotations are gone.
- 6.7 done - Example 5.1 uses the opening numbers throughout, and says so: "these are the loadings and the predicted betas of December 29, 2017, the previous trading day". BAC: 1.028 and 1.640 (KO is unchanged at this precision). Exposures: Market Sensitivity -$2.25M, predicted beta -$1.45M.
- 6.8 done - §5.2.3, item 2: the equal-dollar portfolio "does earn that alpha", but it is short the market, and what it loses when the market goes up can more than offset the alpha. Example 5.2 shows the alpha: -4% - (-1) x 6% = +2%. In the sentence on Frazzini and Pedersen I did not use the verifier's "CAPM alpha of 0.51% for equal dollars", which I could not check; I used what the Summary of the brief says of the same two portfolios: returns of 0.51% and 0.03% a month, and the same four-factor alpha, 0.45% a month. See "Choices to check".
- 6.9 done - §5.2.3, new paragraph after the one on beta compression ("Here is the step in between"). It uses the equal-betas portfolio of Example 5.2: long $2 at a beta of 0.5, short $0.67 at 1.5; halfway to one, 2 x 0.75 - (2/3) x 1.25 = +$0.67. A book that was short beta becomes less short, not necessarily long. With a short position in the market the beta of the hedge stays at one. The Chapter 3 case is described as a hedge drift: KO moved toward one, BAC away from it.
- 6.10 done as modified - §5.2.4: "nearly uncorrelated" in the two places, and one footnote: the definitions of the loadings given in this chapter are simplified versions of the model's. Nothing else from the handbook.
- 6.11 done - §5.2.3: the loss applies to a book that "has kept a constant positive exposure"; with a changing exposure the sign is not determined, and the daily contributions have to be added (Section 4.2). §5.2.4, takeaways: the same qualification. §5.3.4, takeaways: the largest drawdowns "are not small, and they are slow", and a new sentence gives the fast move: Profitability lost 1.6 points in four days of August 2007, against a volatility of 2.2% a year.
- 6.12 done as modified - §5.3.1: both attributions are back, with the model: Sales-to-price and cash-flow-to-price "are two of the four descriptors of the Value factor in its US Total Market Equity Trading Model (USFAST; datasheet of March 2015)", and Dividend Yield "is a factor of its own in USFAST and in the model of this chapter". The %TODO is deleted. The datasheet is named in the prose and has no `\cite`: see "Bibliography".
- 6.13 done - Insight 5.3 begins "For the same payout ratio, a low multiple of next year's cash flow has one of two reasons", and adds that book-to-price alone does not tell which. §5.3.1: the stock "moves toward" the glamour stocks and need not become one: with growth of 4.1% the second company of Example 5.3 has a yield of (6.6% - 4.1%)/0.5 = 5%, above the 4% of the first.
- 6.14 done as modified - §5.3.2: "two companies with the same assets, the same price". §5.3.3 opens: "The Growth factor measures mostly past growth, while Gordon's formula needs the growth of the future"; the later sentence that said the same is removed. Nothing else from the item was added.
- 6.15 done - §5.4: the similarity of a pair of portfolios is on a scale from -1 (opposite positions) to +1 (identical); "the average over all pairs" is about 0.9 for long-only and about zero for dollar-neutral portfolios, and "an average of zero does not rule out shared positions". "Market-neutral" became "dollar-neutral", which is what the experiment constrains.
- 6.16 done as modified - Table 5.2: the two proxy rows are recomputed on 3,276 trading days; the caption says so. Every number that comes from them is updated: §5.1 (tails), §5.4.1 (-3.2% a year, volatility 2.6%, 31 days above three times the recent volatility against 16 below), caption of Figure 5.8 (-3.2%), §5.4.2 and caption of Figure 5.10 (+1.2%). Figure 5.11 of the previous version (the two quantile plots, `fig:crowding_qq`) is deleted, and §5.4.3 refers to Table 5.2. Details under "Numbers recomputed".
- 6.17 done as modified - §5.4.1: the series is "an index series whose daily change is the return of heavily shorted stocks relative to the others", and its behaviour is described in relative terms. §5.4.2: short interest is the aggregate short position, "those of informed investors among them". The footnote says that the two series are those of the first edition, that the funds are those named in the text and that the signs are as stated, as facts; no provider is named. §5.4.3: the correlations with momentum are "what you would see if" funds owned past winners, "but a correlation between returns cannot show what anybody holds". Table 5.4, returns row: "Co-movement that the risk model does not explain; common trading is one possible cause". Example 5.4: the two moves are relative returns, both groups may have gone up, and the numbers "are consistent with" an unwind and cannot prove forced trades or common owners. The two %TODO lines on the series are deleted.
- 6.18 done - §5.4.1: the figures of Boehmer et al. are four-factor alphas, with the weights: -1.2% and -0.9% a month for the most shorted stocks, +1.4% and +0.5% for the least shorted; the raw return of the least shorted, equally weighted, was 2.1% a month.
- 6.19 done - §5.4.2: "managers meeting a reporting threshold of $100M"; the footnote keeps the technical test. The 137 days are "the case of a manager who files on the last day allowed", and a manager who files earlier is seen earlier. Table 5.4: "Short positions, derivatives that are not reported, trades within the quarter".
- 6.20 done - §5.4.2: "+5.0% in total in the ten years from 2010 to 2019"; a decline of the line "need not be a loss", and the series without the subtraction gained over those ten years although it lost 1.4 points in 2018.
- 6.21 done - Example 5.4: $1.255M + $0.477M = $1.732M, "about $1.73M". The second part concerned the diagram of Figure 5.15, which ruling 6.31 deletes; Table 5.7 and the text under it give the market move as +1.4%.
- 6.22 done - the yearly correlations are labelled as computed on returns "not divided by their volatility" at first use (§5.1), in Example 5.5 and in §5.6. Example 5.5 now uses complete years: 21 years from 1999 to 2019, correlation 0.57; for Value, 7 years after a negative return (-0.32) and 14 others (-0.09).
- 6.23 done - §5.5.1, "Momentum as a factor of factors": the rotating exposures belong to "a simple portfolio that is long the winners and short the losers"; the momentum factor of a risk model is built to have no exposure to the other factors; the comparison of December 29, 2017 is given (-$0.41 of Market Sensitivity for the sort, -$0.002 for the factor portfolio); what changes for the factor is the correlation of its returns. Example 5.5: "the table shows correlations between returns, and not positions". Example 5.6: "therefore held short" is gone, the loss of the factor is separated from the simple portfolio, and the leg returns are those of "the two portfolios of Daniel and Moskowitz, past winners and past losers". Insight 5.5 and Insight 5.7 follow. §5.6: the opening observation of 2016 is the sort of December 31, 2015 (-$0.83), and the correlation of -0.48 describes the returns during 2016.
- 6.24 done - §5.5.1: the bullet on long horizons has the link with Value (at an unchanged positive book value a lower price raises book-to-price). The sentence on industries says that at one month the returns of an industry can persist while stocks revert within their industry, and limits the result on the skipped month to "one test reviewed by Jegadeesh and Titman, with six months of ranking and six of holding".
- 6.25 done - §5.5.1: the two counts are separate (the market rose in all 15 worst months and had fallen over the two previous years in 14); the betas are about -1.5 and -0.7, "both from the third column of their Table 3"; the portfolio is "their portfolio, which is a simple sort".
- 6.26 done - footnote of §5.5.1: 6.4%.
- 6.27 done - §5.5.2: the loading is positive "if it has done better than the other stocks in the last month, whether or not it has gone up", with Microsoft on March 23, 2020 (-20.4% in twenty trading days, loading +0.49); the academic trade is "in the opposite direction ... with weights and controls of their own"; a positive exposure is a tilt toward the recent relative winners, long them or short the relative losers. Example 5.8: "Suppose that the model gives both the same negative Short-Term Momentum loading". Insight 5.6 is reworded in the same way.
- 6.28 done - §5.5.2: the three points are in the order of the paper. First the industry comparison (0.67% to 1.20% a month), then, within industries, the removal of the expected return and of the news in the forecasts (1.57%, "another 0.37 points"); the remainder "is what the forecasts do not explain; selling pressure is one of the things that it can contain".
- 6.29 done - §5.6: before Table 5.6 the text says that the six exposures are held fixed on every day and that the book is assumed to have no other exposure; the caption repeats the first. "These six lines lost $2.99M". "One bet" is "a reasonable hypothesis, to be checked on the stocks of the book". The limits of the replay: the specific returns are left out and the replay "says nothing" about them, and the result is the size and sign "of the contribution of the factors". §5.1: the market block is a question to ask, with the 1,668 days of mixed signs out of 5,636. Insight 5.7: "often", "can make", and "hypotheses to check on your own book, and not ... rules".
- 6.30 done as modified - §5.1: the sentence on excess kurtosis is kept; the yardstick is about eleven days on each side in 5,636 days and about six for the two proxies, "because the recent volatility is itself an estimate, made from 63 days only". §5.5.1, Figure 5.12 (the old 5.13): "about five, because the volatility is itself estimated".
- 6.31 done as modified - (a) the z-score paragraph is two sentences plus the two cases (6.6); (b) Figure 5.15 (`fig:factorregimes`) is deleted, and the sentence that referred to it ends at "signature"; (c) the three paragraphs longer than 400 words are split: the explanations of the beta anomaly in two, those of short interest in three, the description of 13F data in two; the longest paragraph is now 388 source words; (d) repetitions removed, listed under "Removed or merged". No other cut. The chapter takes 57 pages, pp. 105-161 (59 before). To get there I also changed the placement of six floats, which changes no content: see "Choices to check".
- 6.32 done as modified - caption of Figure 5.6: "The four panels have different vertical scales." No new figure.
- 6.33 done in part - the pinpoint is added: `\citep[see][Section 6.3.4]{paleologo2025}`. I took it from the manuscript of April 2025, not from the printed book, and that section speaks of a mild short-term autocorrelation without the "one or two days": a %TODO above the passage says both. The fourteen keys are still unresolved, because `../../bibliography.bib` is read-only for me: see "Bibliography".
- 6.34 done as far as this turn can - nothing in the chapter is wrong; the errors are in the shared bibliography, which I may not write. The corrections for its owner are under "Bibliography".
- 6.35 done - Table 5.4 has ragged-right paragraph cells: the twelve underfull horizontal boxes are gone and the narrow columns are no longer stretched. Page breaks rechecked after the last edit: see "Build".

### Removed or merged

- Figure 5.11 of the previous version, the quantile plots of the two proxies, with its label `fig:crowding_qq` (ruling 6.16). The label was created in turn 5; nothing else in the book refers to it.
- Figure 5.15, the diagram of the three regimes, with its label `fig:factorregimes` (ruling 6.31). Same remark.
- The MGI row of Table 5.3 (ruling 6.5).
- §5.2.3: the z-score lesson (the two steps, the three percentiles, the sentence on rotations with its reference to Section 4.4). The index entries `Z-scoring` and `Betas!Centered` are kept.
- Repetitions (ruling 6.31), each one sentence or clause:
  - §5.3.3, "It is, then, mostly past growth": merged into the new first sentence (6.14).
  - §5.4.1, "The figure does not show this drift, because the average return was subtracted before plotting; it shows when the factor did better or worse than its own average": the caption of Figure 5.8 says it.
  - §5.4.2, "Even though the cycle is initiated by an external event that serves as catalyst, the deleveraging phenomenon is endogenous": the paragraph says two sentences earlier that the shock is exogenous and the risk endogenous.
  - §5.5.1, "The return of the last 20 days is the loading of a separate factor, Short-Term Momentum": the introduction of §5.5 and the first sentence of §5.5.2 say it.
  - §5.5.1, "it has no anchor, and its own success makes the signal stronger": the caption of Figure 5.7 says it of divergent trades, in almost the same words; the sentence now only names momentum as one.
- Five %TODO lines, on the author's rulings: the three tickers (6.5), the holdings of industry portfolios (6.2), MSCI Barra (6.12), the two proxy series (6.17).

No `\index` entry is lost, and no `\label` other than the two above.

### %TODO lines in the file

Four. Liquidity sign against the academic evidence (§5.3.4, unchanged); the section of the cited book, to confirm against the printed copy (§5.4, reworded under 6.33); comparison of the five short-interest metrics (§5.4.1, unchanged); sector attribution of the momentum loss of February-March 2016 (Example 5.6, unchanged).

### Bibliography entries to add

`../../bibliography.bib` is unchanged (SHA-1 `f582504...`, as in the task). The fourteen keys of Turn 5 are still missing; the entries given there stand, with one update from the verifier's note 6.33, which answers my question on the year:

    @techreport{novymarx2015, author={R. Novy-Marx}, title={Fundamentally, Momentum Is Fundamental Momentum}, institution={National Bureau of Economic Research}, type={Working Paper}, number={20984}, year={2015}}

The keys: `ang2006a`, `bali2008`, `bali2015`, `baltas2019`, `blitz2014a`, `cohen2007`, `da2014a`, `ehsani2017`, `engelberg2018a`, `goyal2015`, `khandani2007`, `novymarx2015`, `paleologo2025`, `zhang2005a`. No new key in this turn.

Corrections to existing entries, for the owner (6.34):

- `fama1993`: the paper cited is the one of 1992; the text says "their 1992 paper" and the citation prints 1993b.
- `chen1988`: year 1998.
- `beveratos2014`: year 2017, 44(1), 91-103.
- `petkova2006`: author Ralitsa Petkova.
- `asness2013`: volume 68.
- `cowles1937`: pages 280-294.
- `ruenzi2018`: appeared in Economics Letters.
- `chincarini2018a`: author field `Salvatore Bruno and Ludwig B. Chincarini and Frank Ohara`; with the present comma the text prints "S. Bruno and Ohara".
- `sec13f`: nothing to do; drop it from the list of Turn 5.

The MSCI datasheet of March 2015 (ruling 6.12) is named in the prose and not cited: I have neither its title nor its address, and I did not make up an entry. If you want a `\cite`, I need those.

### Numbers recomputed

With scratch scripts outside the repository, on the files used in Turn 5. I also ran `notes/t06-verify-codex-check.py` without changing it (exit 0); every number that I took from the verifier's notes is printed by it or follows from numbers on the page.

- Proxy rows of Table 5.2 (6.16). `figures/CIG_revised.csv` has three dates twice (January 4, 5 and 8, 2007) and 119 dates that are not trading days. I kept the first row of each date, kept the dates of the short-horizon factor file from January 8, 2007, and took daily changes of the levels: 3,276 days, January 9, 2007 to January 13, 2020. Mean and volatility are annualized with 252 days; skewness, excess kurtosis and the two counts are on returns divided by the volatility of the previous 63 trading days (3,213 days from April 11, 2007). Short Interest: -3.20, 2.57, 0.69, 4.60, 16, 31, -42.7. Active Manager Holdings: 1.17, 1.25, -0.22, 2.10, 17, 14, -2.3. The counts are those of the verifier.
- Other proxy numbers, same calendar: sum of the Short Interest returns -41.7 ("-42"), -31.6 in 2007-2012 and -9.9 in 2013-2019, only positive year 2018, largest scaled move +8.67 on September 18, 2008. Holdings: +4.11 in 2008, +3.78 in 2009, +5.00 in 2010-2019, -1.38 in 2018, -2.33 between July 17, 2015 and March 8, 2016, largest scaled move -6.32 on September 28, 2015 (it was -6.4 on the old calendar). Example 5.4 is unchanged (+3.30 and -0.85 over the four days, -1.3 on August 10), and so are the three correlations of §5.4.3 (-0.37, +0.18, -0.22).
- Yearly correlations (6.22), on raw daily returns and complete years: 0.57 over 1999-2019; Value, -0.32 over 7 years and -0.09 over 14. The table of Example 5.5 was already on raw returns and is unchanged.
- Yardsticks of 6.30, from a Student t distribution with 62 degrees of freedom: 10.9 days on each side in 5,636 days, 6.2 in 3,213 and 5.3 in 2,706.
- Country factor: -41.01 points from the close of February 19 to the close of March 23, 2020.
- Arithmetic on the page: Example 5.1 (-2.253 and -1.446), Example 5.2 (+2%), beta compression (+0.67), Example 5.3 (5%), Example 5.4 (1.255 + 0.477 = 1.732), Da et al. (1.57 - 1.20 = 0.37), option footnote (3.534 to 3.760 is +6.4%).

### Choices to check

- Float placement (6.31, 6.35). After the text edits the chapter took 60 pages, one more than before, because six figures and tables sat alone on pages that were otherwise empty. I changed their placement options, and nothing else: Figure 5.2, Figure 5.6 and Figure 5.12 from none to `[!tb]`; Table 5.3, Figure 5.3 and Figure 5.8 from `[!htbp]` to `[!htb]`. The chapter then takes 57 pages. The verifier asked for this ("use the space on chart pages before cutting material"); your ruling does not mention it. To undo it, restore the six options. Two float pages remain (Figure 5.5 on p. 124; Figure 5.11 with Table 5.5 on p. 146): moving them too gave the same page count and more stretched pages, so I left them.
- 57 pages, not 55. The cuts are the four that you listed. Getting lower needs a cut that the ruling excludes, or the removal of the two float pages above.
- Frazzini and Pedersen (6.8). The verifier's note and the Summary of the brief describe the appendix table differently. I followed the Summary, which I could read: returns 0.51% (equal betas) and 0.03% (equal dollars) a month, four-factor alpha 0.45% for both. If the paper's Table B9 says otherwise, this sentence in §5.2.3 is the one to change.
- Example 5.1 (6.7). Of the two options I took the opening loadings, so that the box compares like with like against the -$1.72M of Chapter 3.
- The sort portfolios of 6.23 are described as "equally weighted", which is how the verifier's script builds them.
- In §5.4.3 I gave the dates of the two largest moves of the proxies in place of the reference to the deleted figure.

### Build

`latexmk -pdfxe APC_2nd.tex` from the repository root, after the last edit: exit 0, 408 pages, no errors.

- Undefined citations: 18 warnings, the fourteen keys above (pp. 120-156). `daniel1997` and `merton1980` are in Chapter 4, and the undefined reference `tab:stress_scenarios` (p. 61) is in another chapter.
- In the chapter: no undefined reference, no duplicate label, no overfull box, no underfull horizontal box (twelve before).
- Fifteen `Underfull \vbox` warnings, on pp. 105, 112, 114, 116, 118, 119, 121, 122, 128, 143, 144, 149, 150, 151 and 153 (eleven before; sixteen after the text edits and before the float changes). These are pages that stop short before a box or a heading with a footnote that does not fit, and are stretched. The most visible are p. 112 and p. 122, where a gap opens between the figure at the top and the text, and p. 118, where it opens between the items of the list. I could not remove them without moving text.
- Table 5.4 (p. 143) reads well. The example boxes: none is split and none runs off the page.

Content, not compile:

- The chapter runs from p. 105 to p. 161: 57 pages. By section: 5.1 five pages, 5.2 about fifteen, 5.3 eight, 5.4 eleven, 5.5 twelve, 5.6 and the takeaways five.
- The takeaway box is alone on p. 161: it does not fit in the half page left on p. 160 under Procedure 5.1 and the heading of Section 5.7, which therefore has nothing under it. The box is a float whose placement is set in `../../newcommands.tex`, not in the chapter file, so I left it.

## Turn 11 - revise

Revision of `chapter_factoradvanced_wiley.tex` on the rulings of Turn 10 (`decisions.md`), for the thirteen items of `notes/t09-verify-codex.md`: twelve accepted, one left blank. Line numbers are those of the file after this turn. Thirteen passages changed and one line was added; nothing else in the file was touched.

- 9.1 done - Section 5.6, line 692. Under Table 5.6: "Three of them are the three largest losses ...; Value lost another \$116,000" replaces "Three of them produce the loss". "They are one event" is deleted. The last sentence says that "the factors still cost the book \$2.99M while the market rose", where it said that the book lost money. The hypothesis of one bet, "to be checked on the stocks of the book", is as it was.
- 9.2 done - Section 5.5.2, line 639, end of the first paragraph. The description of the tilt stays. "On average the factor has worked against you" is replaced by: a constant positive exposure would have cost money on average over the sample; with an exposure that changes over time, as in your own book, you have to add up the daily contributions (Section 4.2). The wording follows the one already used for Beta in Section 5.2.3.
- 9.3 done - Section 5.5.2, line 639, opening. First sentence as the verifier wrote it: "The model starts with the stock's return over the last 20 trading days, the month that Medium-Term Momentum leaves out." A second sentence says that the loading is the z-score of that return, in the words of Section 4.2: zero for a stock that has done as well as the average stock, +1 for one that has done better by one standard deviation. The Microsoft numbers are unchanged.
- 9.4 done - Section 5.5.1, line 582: "the tenth of the stocks in the model's estimation universe ..., 314 stocks on each side". Section 5.6, line 692: "the equally weighted portfolio of Section 5.5.1, long a dollar of the tenth of the stocks in the estimation universe ..., 317 stocks on each side". The two exposures, -\$0.41 and -\$0.83, are unchanged.
- 9.5 done - Example 5.5, line 600: the momentum portfolio of the model "is built to have no Market Sensitivity exposure. A simple portfolio of winners and losers is not, and it can pick up a large one, as it did at the end of 2017." Insight 5.5, line 635: "which is built to be neutral to them" replaces "which has no such exposures".
- 9.6 done - Section 5.5.2, line 656, second point on Da, Liu and Schaumburg. They "subtract two estimates" from the return: the return that the stock was expected to earn, and the news about its cash flows inferred from forecast revisions. "The first part tends to continue" is deleted. 1.57\% a month and "another 0.37 points" are kept, and so is the sentence on selling pressure; the remainder is now "what the two estimates do not explain". I also changed the words in italics that open the point: see "Choices to check".
- 9.7 done - Captions of Figure 5.8 (line 447) and Figure 5.10 (line 488). Each now says that the average subtracted is the one over the 3,395 dates of the series, of which 119 are not trading days, and that -3.2\% and +1.2\% are the annualized means of Table 5.2, computed on the 3,276 trading days. The two PDF charts are not regenerated: they are not in my file list.
- 9.8 done - Section 5.2.3. Line 201: "the portfolio's raw beta equals the average beta that the model subtracted, and not zero". Line 261: with the index hedge "the book acquires positive dollar beta if the weighted beta of the longs rises, and negative dollar beta if it falls". The KO and BAC sentence that follows is unchanged, and agrees: the weighted beta rose and the book had +\$3.35M.
- 9.9 done - Section 5.4, lines 375-376. The citation now follows "a minor short-term dependence in returns". "It dissipates after one or two days" is deleted. The conclusion is advice in the first person: "I would not advise a fundamental investor to rely on it." The `%TODO` above the paragraph is now a plain source comment: what the cited section documents, the page the verifier found, and that the advice is the author's.
- 9.10 not done - left blank by the author. Nothing was needed in the chapter: the owner has added the fourteen keys to `../../bibliography.bib`, and the build has no undefined citation left.
- 9.11 done - by the owner of the bibliography, not by me; the file is read-only and the chapter did not need a change. I checked the eight records in `../../bibliography.bib` (SHA-1 `fcc1203...`, the guard of this turn): `fama1993` 1992, `chen1988` 1998, `beveratos2014` 2017, `petkova2006` one author (R. Petkova), `asness2013` volume 68, `cowles1937` pages 280-294, `ruenzi2018` Economics Letters, `chincarini2018a` three authors. In the PDF, p. 128 prints "their 1992 paper (Fama and French, 1992)" and p. 135 "Bruno et al. (2018)".
- 9.12 done - The figures stay out. `\label{fig:crowding_qq}` is back in the caption of Table 5.2 (line 76), next to `tab:factorstatistics`, and `\label{fig:factorregimes}` in the caption of Table 5.7 (line 699), next to `tab:synthesisscenarios`. A comment line above each caption (lines 75 and 698) says that the label is an alias and why. Every label of understandfactors-v2 is in the file again.
- 9.13 done - `\clearpage` before `\section{Takeaway Messages}` (line 740), kept after looking at both builds. Without it the heading was in the middle of p. 159 with nothing under it, p. 160 held Procedure 5.1 and Insight 5.7, and the box was alone on p. 161. With it p. 159 ends with the text, p. 160 is the same, and p. 161 has the heading directly above its box. Same number of pages. The three pages to recheck are under "Build".

### %TODO lines in the file

Three, all from earlier turns and unchanged: line 367 (the positive average return of the Liquidity factor against the academic evidence), line 437 (no test of the five short-interest metrics on a common sample), line 617 (sector contributions to the momentum loss of February and March 2016). The fourth, on Section 6.3.4, is resolved by 9.9.

### Bibliography entries to add

None. No new key in this turn, and none is missing.

### Numbers recomputed

I ran `notes/t09-verify-codex-check.py` without changing it, from the repository root (exit 0). Every number that this turn prints is in its output or follows from numbers on the page.

- 9.4: December 31, 2015, 3,177 stocks in the estimation universe, 317 on each side, exposure -0.829; December 29, 2017, 3,142 stocks, 314 on each side, -0.413.
- 9.7: 3,395 dates in the two charts and 3,276 trading days in Table 5.2, a difference of 119. Daily means removed in the charts: -1.2268 and +0.4471 basis points. On the trading days: -1.2714 and +0.4633, which times 252 give the -3.20 and 1.17 of Table 5.2.
- 9.1: in Table 5.6, -1.174 - 0.668 - 1.172 + 0.140 - 0.116 = -2.990; the Value line is -\$0.116M, that is \$116,000.

### Choices to check

- 9.6, the words in italics. The point opened with "News does not revert; the rest does." The comparison of 1.20\% with 1.57\% does not test the first half, so it now opens with "The reversal is stronger once the news is taken out." Restore the old words if you prefer them.
- 9.6, what I left alone. Example 5.8 ("news tends to continue") and Insight 5.6 (the same words) are not named by any item and are unchanged. After this turn the list above them no longer says that news continues; the support left in the chapter is the paragraph on earnings in Section 5.5.1 ("a company that beats expectations goes up, and tends to beat them again").
- 9.1, the last sentence. "Because it is short the stocks that move the most with the market" is as it was. With the amount now in the same sentence it can be read as explaining all of the \$2.99M; the Market Sensitivity line is \$1.17M of it.
- 9.3 drops "In the model of this chapter" from the opening, since the verifier's sentence starts with "The model".
- 9.7: the caption of Figure 5.10 says +1.2\%; Table 5.2 prints 1.17.
- 9.12: a label with the prefix `fig:` now points to a table. `\ref{fig:crowding_qq}` prints 5.2 and `\ref{fig:factorregimes}` prints 5.7. Nothing in the book refers to either.
- The MSCI datasheet (line 309, "datasheet of March 2015") is still named and not cited. It is not among the items of Turn 10, and there is no `msci2015` key in the bibliography.
- Reading. I read the files of the task in order and in full up to `chapter_leverage_wiley.tex`. Of the three appendix files I read the first 70 lines of `appendix_thematicfactors_wiley.tex` and searched all three for the terms that these edits use (estimation universe, autocorrelation, dollar beta, hedge drift, reversal, the labels of this chapter): there is no occurrence. The three files have not changed since Turn 7. In `../../bibliography.bib` I read the records named above, and I used no macro that the chapter did not already use.

### Build

`latexmk -pdfxe APC_2nd.tex` from the repository root, after the last edit: exit 0, 409 pages, no errors.

- Undefined citations: none in the book (18 warnings in Turn 8). One undefined reference, `tab:stress_scenarios` on p. 61, in another chapter, as before.
- In the chapter: no undefined reference, no label defined twice, no overfull box, no underfull horizontal box.
- Twelve `Underfull \vbox` warnings, on pp. 105, 112, 114, 116, 118, 119, 121, 142, 144, 149, 150 and 151 (fifteen in Turn 8).
- The pages that 9.13 asks to recheck. P. 112: the gap between the caption of Figure 5.2 and the text is still there. P. 118: the gaps between the three list items are still there. P. 122: the gap under Figure 5.4 is small and the page is no longer in the log. I changed nothing for the first two: the item asks for a check.

Content, not compile:

- The chapter runs from p. 105 to p. 161, 57 pages, as in Turn 8; p. 162 is the blank page before Chapter 6. The book has one page more than in Turn 8 (408). It is not in this chapter; I did not look for it, and my guess is the bibliography, which now prints the entries that were missing.

## Turn 12 - tighten

Plain-style line edit of `chapter_factoradvanced_wiley.tex` (Gemini). Added no new claims, examples, citations, caveats, or mathematics. Preserved all 52 `\label` entries (including the two Turn 11 alias labels `fig:crowding_qq` and `fig:factorregimes`), 112 `\ref`/`\eqref` entries, 80 `\cite*` commands, 94 `\index` entries, 3 `%TODO` comments, `\clearpage` before Takeaways, all equations and numerical results, and the single-line-per-paragraph source layout (773 to 771 lines; only the tour-guide transition sentence at old line 263 and its blank line were deleted). There were no `% keep` lines in the file.

### Word count

- `texcount -brief -sum chapter_factoradvanced_wiley.tex`: **20,288 -> 17,103** (-3,185 words, -15.7%).
- `wc -w chapter_factoradvanced_wiley.tex`: **22,612 -> 19,427** (-3,185 words, -14.1%).
- 120 individual paragraphs/lines edited; chapter length in PDF dropped from 57 pages (pp. 105--161) to 53 pages (pp. 105--157).

### Changes by Part 2 heading (A to F)

- **A. Contrast and reveal:** 17 changes (removed teased reveals such as "Here is the thesis of the chapter." and "Here is the step in between.", self-answered questions such as "How is this relevant to the fundamental investor?", and reflex corrective antitheses such as "not promises", "not a risk or a mistake", "not a definition of value"; kept contrasts that correct genuine reader misconceptions).
- **B. Symmetry and number:** 11 changes (cut manufactured counts on unnumbered lists such as "Three things stand out.", "Two remarks.", "Three features are worth noting.", "They make three points...", "Three lessons come out of the table."; folded punchy mirror closers and repaired the sentence fragment in §5.6).
- **C. Staging and signposting:** 18 changes (deleted tour-guide transition at old L263 and staging lead-ins such as "Start from a puzzle.", "The third family needs an explanation.", "it is worth going slowly", "It is more important to understand", "This section does the two things that I promised..."; cut importance announcements such as "very relevant" and "important paper").
- **D. Diction:** 38 changes (replaced stock/learned wording and dead weight such as "by means of", "in order to", "the fact that", "serves as", "is indicative of", "nuanced", "exhibits", "quite strong", "very different", "a large number of", "on a daily/periodic/quarterly basis", and harmonized "non-null" to "non-zero"; plus ~28 mechanical grammar and typo fixes from first-edition text such as "some researcher push", "others industry clusters", "neutral the country factor", "SPDRS", "in pieces", "weight if", "all stock", "it is has survived", "papers attempts", "12-months", "return-on- equity", "bonds yields", "none of whom able", "U. S.", "Asset under Management", "This in turns", "between one months", "runup", "out-of-the money", and a double period after a footnote on L228).
- **E. Padding and false depth:** 16 changes (cut formula openers such as "the last decade has seen the emergence of", removed repeated restatements of the same point across consecutive sentences in Country, Industries, Volatility, Value, AMH, and Momentum, and trimmed participle tails).
- **F. Rhythm and layout:** 12 changes (merged choppy short-sentence runs, tightened repetitive factor definitions in §5.3.1, fixed inconsistent capitalization in §5.4.1 and stray dash punctuation in §5.5.1, while preserving the author's informal voice, jokes, and images).

### Ten largest changes (by single-paragraph word reduction)

Line numbers are after this turn (previous line number in parentheses).

1. **§5.4.2 Active Manager Holdings (AMH), L488 (was L490), -120 words (288 -> 168):**
   - Before: `\emph{Interpretation}. AMH gives the investor some visibility into the investment choices of her peers. There is variation across investors, but there is commonality as well; and it is captured by the factor. ... Neither the AMH factor nor the short interest factor measures forced trades directly. ... In this sense, both the AMH factor and the short interest factor are proxy measures for the deleveraging process.`
   - After: `\emph{Interpretation}. AMH gives you visibility into peers' positions and captures what active portfolios have in common. ... Neither AMH nor short interest measures forced trades directly; both proxy for deleveraging risk by tracking shared positions exposed to a common unwind.`
2. **§5.5.1 Medium-Term Momentum, L620 (was L622), -104 words (388 -> 284):**
   - Before: `The reason behind the bullwhip return of the short side of momentum is not entirely clear. An intuitive explanation, which should resonate with the fundamental investor, is the following. According to the well-known Merton Model of corporate debt...`
   - After: `Why the short side of momentum snaps back with this bullwhip return is not entirely clear, though the Merton model of corporate debt... offers an intuitive explanation for fundamental investors.`
3. **§5.5.1 Medium-Term Momentum, L607 (was L609), -101 words (343 -> 242):**
   - Before: `In addition to behavioral explanation of momentum, the last decade has seen the emergence of risk-based explanations. In this view, the return of a momentum strategy is compensation for risk, and specifically for \emph{tail risk}... These results are confirmed and extended in an important paper by Daniel and Moskowitz \citep{daniel2016}.`
   - After: `Risk-based explanations have also emerged alongside behavioral ones. In this view, momentum's return compensates for \emph{tail risk}... Daniel and Moskowitz \citep{daniel2016} confirm and extend these results.`
4. **§5.3.1 Value, L308 (was L310), -99 words (312 -> 213):**
   - Before: `These five characteristics differ from BTOP in that they are ratios of a flow quantity (dollars per year) to a stock quantity... The relationship among the above characteristics, and between them and dividend yield, is similarly nuanced.`
   - After: `These five ratios divide a flow (dollars per year) by a stock... Just as volatility and profitability (often called \emph{quality}) overlap as defensive factors, these valuation descriptors overlap with one another and with dividend yield.`
5. **§5.2.2 Industries, L185 (was L185), -86 words (305 -> 219):**
   - Before: `The same rule tells you what the industry portfolio holds. ... If you inspect the industry portfolios estimated with a factor model, you will notice that they contain a large number of stocks, usually ranging in the thousands. The reason is that...`
   - After: `The same rule fixes what the industry portfolio holds. ... Because every factor portfolio, industry or style, comes from one regression on the whole estimation universe (Section \ref{se:characteristic models}), each industry portfolio holds thousands of stocks, even when the industry itself has only a few hundred: the extra stocks eliminate exposures to the country and style factors.`
6. **§5.3.1 Value, L339 (was L341), -82 words (283 -> 201):**
   - Before: `A similar conclusion may be obtained with the earnings-to-price (E/P) ratio. However, we can read Gordon's formula the other way around: ... Specifically, Lakonishok, Shleifer and Vishny rank US stocks by their past sales growth and by their valuation ratios, which they read as a measure of the growth that investors expect.`
   - After: `The same reasoning applies to earnings-to-price (E/P). Reading Gordon's formula in reverse: ... Lakonishok, Shleifer, and Vishny rank US stocks by past sales growth and valuation ratios, which they treat as expected growth.`
7. **§5.2.4 Volatility, L279 (was L281), -76 words (195 -> 119):**
   - Before: `How is this relevant to the fundamental investor? There are a few take-aways. First, the characteristics of beta, volatility, and profitability... The comparison with bonds is more than a figure of speech: in a long US history...`
   - After: `For a fundamental investor, beta, volatility, and profitability... overlap heavily and describe ``bond-like'' companies that pay dividends and fluctuate less than their peers. In long US histories, low-volatility stocks have indeed been more sensitive to government-bond returns than the broad market \citep{blitz2014a}.`
8. **§5.2.4 Volatility, L263 (was L265), -73 words (324 -> 251):**
   - Before: `\subsection{Volatility}... The volatility factor is easy to describe broadly: its returns are those of a portfolio that is long high-volatility stocks and short low-volatility stocks. Go down one level, and there are plenty of details...`
   - After: `\subsection{Volatility}... Broadly, the volatility factor is the return of a portfolio long high-volatility stocks and short low-volatility stocks. One level down, the details matter: total or idiosyncratic volatility, and over what window?`
9. **§5.2.2 Industries, L126 (was L126), -70 words (246 -> 176):**
   - Before: `Industry factors... are a natural extension of countries. In a global risk model, countries are a partition of the global investment universe. In a country risk model, industries are a partition of a country's investment universe.`
   - After: `Industry factors... extend countries in the natural way: just as countries partition a global universe, industries partition a country's universe.`
10. **§5.4.2 Active Manager Holdings (AMH), L456 (was L458), -68 words (345 -> 277):**
    - Before: `We saw that short interest data describes the aggregate short positions in a stock, those of informed investors among them. Is it possible to obtain similar data for the long positions? ... This drawback can be partially remedied by resorting to commercial data sets.`
    - After: `Short interest tracks aggregate short positions, including those of informed investors. Can we get similar data on the long side? ... Commercial datasets ease this delay by aggregating holdings from sources such as prime brokerages, with shorter lags and coverage beyond the United States.`

(Close runners-up at -67 words each: §5.2.3 L261 on beta compression/hedge drift, 233 -> 166; and §5.3 L284 opening on valuation factors, 143 -> 76. Also note old L263, a 26-word tour-guide transition into Volatility, was deleted in full.)

### Passages left for the author

- **Three existing `%TODO` items** (L365: Liquidity factor's positive average return in this model vs. academic evidence; L435: no common-sample comparison of the five short-interest metrics; L615: sector breakdown of the February--March 2016 momentum crash): left intact because resolving them requires new analysis or empirical evidence.
- **Uncited MSCI Barra USFAST datasheet of March 2015** (§5.3.1, L307): still named in prose without a `\cite` key (no entry in `../../bibliography.bib`), as flagged in Turns 8 and 11.
- **Example 5.8 and Insight 5.6 ("news tends to continue")** (§5.5.2, L659 and L663): left untouched because Turn 11 removed the matching claim from the preceding bullet list (ruling 9.6) while leaving these two boxes unchanged; deciding whether to revise or retain the claim is a content decision.
- **Attribution closing clause in §5.6** (L690, "the factors still cost the book \$2.99M while the market rose, because it is short the stocks that move the most with the market"): kept as in Turn 11; as Turn 11 noted, Market Sensitivity accounts for \$1.17M of the \$2.99M, so rewording the causal scope is left to the author.
- **Short-term factor dependence reference** (§5.4, L374, `\citep[see][Section 6.3.4]{paleologo2025}`): left as revised in Turn 11 (ruling 9.9).
- **Turn 11 structural choices preserved verbatim:** alias labels `\label{fig:crowding_qq}` (Table 5.2) and `\label{fig:factorregimes}` (Table 5.7), `\clearpage` before `\section{Takeaway Messages}` (L738), and commented-out draft/code notes (L29--33, L112--116, L127--151, L420--425, L751--771).

### Build

`latexmk -pdfxe APC_2nd.tex` from the repository root, after the last edit: exit 0, 405 pages (down from 409 in Turn 11), no errors.

- Undefined citations: none in the book. One pre-existing undefined reference, `tab:stress_scenarios` on p. 61, in another chapter.
- In Chapter 5: no undefined reference, no duplicate label, no overfull `\hbox`, no underfull `\hbox`, no overfull `\vbox`.
- Ten `Underfull \vbox` warnings in Chapter 5, on pp. 105, 112, 117, 118, 144, 145, 146, 147, 148, and 149 (down from twelve in Turn 11).

Content / layout, not compile:

- Chapter 5 runs from p. 105 to p. 157: **53 pages** (down from 57 pages in Turn 11; p. 158 is the blank verso before Chapter 6 on p. 159). By section: §5.1 five pages (106--110), §5.2 thirteen pages (111--123), §5.3 seven pages (124--130), §5.4 ten pages (131--140), §5.5 eleven pages (141--151), §5.6 five pages (152--156), and §5.7 Takeaway Messages cleanly headed above its box on p. 157.
