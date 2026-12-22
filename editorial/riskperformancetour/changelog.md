# Changelog - riskperformancetour

Writer turns append here: what changed, item by item, and why.

## Turn 5 - revise

Agent: Claude Code. File changed: `chapter_tour_wiley_edited.tex`. Section, table and box numbers below are those of the PDF built at the end of this turn. The turn was done in two sessions; this entry covers both.

### Items

- 1.1 done (as modified) - §3.9: the 24-day returns are still the compounded daily excess returns, now printed to two decimals (−35.49%, −46.95%, −36.44%); the table entries are unchanged. A footnote says that this is an approximation which holds well when returns are small in absolute value, names what it leaves out (products of a cash return and an excess return), and gives the exact figures: cash 0.11% over the window, losses of $10.08M and $1.50M. The text says the positions are opened at the close of February 18, 2020. §3.12.7 has the two formulas. The critic's switch to separately compounded returns was not made, as the ruling says.
- 1.2 done - §3.9, lesson 1: $1.50M is "the loss over the window". "Drawdown" is defined as the decline from the highest value reached, with a footnote: the hedged book was up $0.18M on February 21, so its drawdown was $1.68M (recomputed from the daily file). The text and the caption of Table 3.10 say that each row is a separate test from the listed holdings, and that the two single days are not steps of the 24-day test.
- 1.3 done (as modified) - a `\paragraph{suggested rewrite}` closes §3.9 (pp. 51–55) with my rewrite of the whole section. A scenario has to fill both terms of Equation 3.2: the stock-specific part is set to zero, to your forecasts, or to history. Table 3.11 lists the stock returns that each market shock implies, so all five rows are holding times return, and lesson 3 says the zero is the result of two assumptions and not a forecast. The original section stays above it, so the chapter carries both until you choose. A `%NOTE` comment above the paragraph says what to relabel if you adopt it.
- 1.4 not done - rejected.
- 1.5 not done - rejected. The §3.8 sentence it mentions is changed by 3.4, which is accepted; the label "2020 stress betas" in §3.9 is unchanged.
- 1.6 done - §3.5.2: "holds reasonably well in calm markets and frays during regime shifts" now reads: an assumption, not a fact; when beta changes, an old estimate leaves part of the market's moves in the residual, which can be a substantial exposure, including during a crisis. Insight 3.3, point (4): "betas shift fastest in crises" replaced by the same statement. §3.12.4 gives the covariance that an old beta leaves.
- 1.7 not done - rejected.
- 1.8 not done - rejected.
- 1.9 not done - rejected.
- 1.10 done (as modified) - §3.8: the footnote you wrote, after "earning a rebate less a borrow rate".
- 1.11 not done - rejected. The bullet it mentions is changed by 3.1, which is accepted.
- 1.12 done (as modified) - §3.5.2: a footnote to the sentence on industry shocks says that only the part of an industry shock that the market return does not explain stays in the residual. Main text and Insight 3.2 are unchanged.
- 1.13 done (as modified) - same footnote: how strong the correlation is depends on the size of the shared shocks; 0.73 for Bank of America and JPMorgan in 2019; median 0.14 across same-industry pairs in 2019. I recomputed both this turn from the licensed Axioma 2019 files (0.7281; 0.1383 over 110,325 pairs). Insight 3.2 still says "almost always": the ruling asked for a footnote.
- 1.14 done - §3.5.1: "ordinary day-to-day variance" is now "the ordinary day-to-day dispersion of returns". The paragraph before Insight 3.1 restricts the claim to a given horizon and a chosen distribution; the table heading says the shortfall is measured from the mean. §3.9, first paragraph: ordinary days are "not the only threat"; twelve losing days of one daily volatility cost the unhedged book 12 × $229.2K = $2.75M. Insight 3.4: one sentence added (volatility does not say where a run of losing days ends).
- 1.15 done - Insight 3.1: the table heading is "Shortfall below the mean exceeded with probability p".
- 1.16 done - Insight 3.1: Plerou et al. "rescaled the daily returns of US stocks with the mean and standard deviation of their company-size group". The common shape across stocks stays an assumption ("Suppose we model...").
- 1.17 done - Insight 3.1: Bank of America 0.073% and 2.197%, Coca-Cola 0.035% and 1.258%, and the arithmetic behind the 6.52%. §3.6: January 2, 2018 with returns of −0.7595% and +1.2688%, giving −$20,283, −$13,347 and −$6,936. Footnote to Table 3.8: the table uses the daily returns and the betas before rounding; with rounded betas the two figures are −$82.9K and +$87.2K. A source comment names the two CSV files. Table 3.10: the March 9 and March 16 returns to two decimals.
- 1.18 done - §3.6: the $87,400 is what is left after the market contribution as estimated with the betas of the year before, so it also contains the effect of any error in those betas. §3.12.5 shows the term.
- 1.19 done - Equation 3.2 is one numbered `equation` with `aligned` inside. The label `eq:simpleperformanceattribution` is kept.
- 1.20 done - §3.3: the intervals are called "conventional"; a footnote says they are model-based and when the 95% is exact; "its estimates are hardly constant" and "estimated annual beta". Added: nine of the ten annual beta intervals exclude zero (the exception is KO in 2017) and none of the alpha intervals does. I checked the count against `output/BAC_KO_AXUS4_estimates.csv`.
- 1.21 not done - rejected.
- 1.22 not done - rejected.
- 1.23 done - §3.3, Catalysts: "event-driven moves account for" is now "in the experience of practitioners earnings-related bets can account for". The reference to `sec:trading` now names its chapter (`ch:performance`), as 2.8 asks.
- 1.24 done - §3.3, Corporate access: "The information is public" is now "Take the public part of them, such as earnings calls and investor days. Everyone hears the same statements, but...".
- 1.25 not done - rejected.
- 1.26 done (as modified) - symbols are defined where they appear: slope and R² in the text next to Figure 3.1; m, β, r, α, ε in the caption of Figure 3.2; asset, debt and equity betas and D, E before the leverage formula; x and y in the caption of Figure 3.3, which also says the drawing is not to scale. The footnotes that carried formulas now point to the appendix, where each symbol is defined at first use.
- 2.1 done - new §3.12, "Appendix: The Single-Factor Model in Formulas" (`sec:tourappendix`), after `\clearpage` following the takeaways, as in Chapter 4. Seven subsections: the model, two sources of beta in a present-value model, volatility and loss quantiles, the variance of a portfolio, performance attribution, tracking error and the market hedge, scenarios. Notation follows Chapter 4 (`\bw`, `\bbeta`, `\COV_\epsilon`, `\transpose`). The formulas that were in footnotes moved here. "Volatility and Loss Quantiles" is copied word for word from `appendix_thematicfactors_wiley.tex`. I may not edit that file, so the original is still there, and the copy has new labels (`ssc:tour-volatilityquantiles`, `eq:tour-lossquantilescale`): the item's "keep the label" would have defined it twice. See the `%TODO`.
- 2.2 done - from `factors201.tex`: §3.1, why stock-specific returns are more fundamental than the price on the screen; §3.5.2, the medical checkup; §3.6, episode 2 and the paragraph after it ("the stock is up, so how can my idiosyncratic PnL be negative?"); §3.7, a fund is a product, and the three arguments for carrying beta.
- 2.3 done - five `examplenev` episodes on the $25M book: 1 dollar beta and daily volatility (§3.5.2); 2 a good day for the wrong reason, January 16, 2020 (§3.6); 3 where the risk sits (§3.7); 4 the hedge (§3.8); 5 what could happen (§3.9). Episodes 1, 3 and 4 box text that was already there; 2 and 5 are new. The pair trade stays in §3.6 as the companion example, with its own box for January 2, 2018. The chapter stays single-factor.
- 2.4 not done - no ruling.
- 2.5 done - §3.1: excess return defined at first use; footnote 2 in plain words with a pointer to Chapter 4; the slopes 1.13 and 0.44 stated next to Figure 3.1. Figure 3.2 moved into §3.2, after Equation 3.1; its boxes read "Stock-specific return" with alpha plus residual.
- 2.6 done - §3.2: three separate statements. The expected excess return is alpha plus beta times the expected market return, for a stock and for any portfolio. Diversification averages out the realized residuals. The portfolio earns its alpha alone only when its beta is zero (pointer to §3.8).
- 2.7 done - §3.2: "Keep two things apart" (the true alpha and beta, and their estimates from a sample). The conditional-mean assumption and its comparison with zero covariance moved to §3.12.1.
- 2.8 done - §3.3: the text says Table 3.1 uses one year, 2018; new paragraph "Why can one year of daily returns pin down beta and not alpha?"; chapter numbers added to the references to `sec:trading` and `sec:crowding`; the closing paragraph recast without "exposures" and "cross-sectional", with pointers to Chapter 4 and to `ch:idioreturns`.
- 2.9 done - §3.4: volatility defined at first use; the 2018–2019 volatilities (1.51%, 1.01%, 0.95%) and correlations (0.713, 0.414) printed, with the checks 0.713 × 1.51/0.95 = 1.13 and 0.414 × 1.01/0.95 = 0.44 and the two squares; asset beta and debt beta defined and the symbols of the formula spelled out; the example "Two stocks with the same beta" now has a numerical version (payouts cut by 12%; required return from 6.6% to 7.5%), and the news decomposition moved to §3.12.2; predicted beta points to `sec:loadings` of Chapter 4.
- 2.10 not done - rejected.
- 2.11 done, with one change of place - Coca-Cola's mean and volatility and the three-sigma arithmetic are in Insight 3.1. The paragraph before it says why the insight is about single stocks and not portfolios. The note on the Laplace distribution and the one on the rescaled Student's t are in a short paragraph immediately before the Insight, and not inside it as the item proposed: see "Layout" below.
- 2.12 done - §3.5.1 reordered: normal baseline and Table 3.4, then the 2016–2020 tail counts, then Insight 3.1.
- 2.13 done - §3.5.2: new paragraph on the √252 rule and where it is only an approximation, built on the variance addition rule. The pointers to `sec:riskfaq` now say "of Chapter 4".
- 2.14 done - Figure 3.3, caption: the legs are the $98.0K and $108.0K of the BAC holding and the hypotenuse is $145.8K. Pythagoras is called back in the √252 paragraph, in the diversification paragraph and in the tracking error of episode 3.
- 2.15 done - §3.5.2: $111.0K and $224.9K computed on the page from −0.177 × 108 × 51; a footnote gives the figures before rounding ($111.2K, $224.8K). Procedure 3.1, step 3, rewritten with residual dollar volatilities and pairwise residual correlations.
- 2.16 done - §3.5.2: NMV, GMV and NAV defined together where Table 3.6 introduces the book, with NAV tied to the AUM of the leverage chapter; the old GMV footnote is folded into it and its index entries kept. "Percentage beta" explained as a pure number. The long–short paragraph has a caveat that points to Insight 3.2. §3.9, lesson 1: "more than 40% of the $25M of capital behind it", and 6% for the hedged book.
- 2.17 done - §3.6: January 2, 2018 in an `examplenev` with a table by leg and a paragraph on the BAC leg; one sentence on the daily reset. Precision as in 1.17.
- 2.18 done - "percentage idio variance" named and indexed in episode 3 (27.2%) and used in episode 4 (100%); tracking error shown per day (0.028%, 0.478%, 0.479%) and then per year (0.44%, 7.58%, 7.60%); the 1926/1957 note moved to the paragraph on cheap index funds in §3.7, with `\citep{sbbi2019}` in place of the Wells Fargo link (the S&P link is kept); a bridge sentence opens §3.7. The order of the sections is unchanged.
- 2.19 done - §3.8: how a short ETF position and a short futures position use cash and balance sheet; a case with a hedge beta of 0.98: −$14.15M/0.98 = −$14.44M.
- 2.20 done - §3.9: the two kinds of test, each with its formula in words; two-decimal returns in the text and in Table 3.10; lesson 3 reconciles $335K with the $0.34M of the table; episode 5 pairs forecasts of +4% on BAC and +2% on KO with market returns of +10%, 0 and −10%, for the unhedged and the hedged book.
- 3.1 done - §3.7, absolute-return bullet: the market accounts for 73% of the variance of PnL, and therefore for most of its volatility; whether it dominates the PnL of a period depends on the market return that is realized.
- 3.2 done - Insight 3.1, last sentence: "once a distribution is chosen, volatility sets the scale of losses. Choosing the distribution, and dealing with path risk and gap risk, is the rest." The multipliers 3.1 and 5.1 at a tail probability of 0.1% are quoted in the paragraph before the Insight.
- 3.3 not done - rejected. Lesson titles and the March 9 explanation are unchanged.
- 3.4 done - §3.8: "when 2020 arrived" is gone. The betas fitted on the year ending February 18, 2020 are 1.30 and 0.41 (recomputed from the daily file), which gives +$0.90M of dollar beta; the $3.35M is described as measured after the fact, with the betas of the whole of 2020.
- 3.5 done - §3.8: "(the GMV of the two stocks is unchanged at $15M; the hedge alone is now almost as large)".
- 3.6 done - §3.4: after the duration example, two sentences say it is a mechanism, and that in the cited study duration accounts for about 2% of the differences in beta (adjusted R² of 0.02).
- 3.7 done - Table 3.1 and §3.3: "conventional 95% OLS confidence intervals", and the footnote clause of 1.20 on when the 95% holds. The conclusion on alpha and beta is unchanged.
- 3.8 not done - rejected. "As we will see" is kept; the change in that sentence is the one 1.23 asks for.

### Layout

- Insight 3.1 is a float in a box that cannot break across pages, and in v1 it filled its page to within one line. With the additions of 1.14, 1.16, 1.17, 2.11 and 3.2 inside it, it ran 144pt past the bottom of the page and its last sentences were not printed. I kept in the box what has to sit next to the claims (the Coca-Cola figures, the three-sigma arithmetic, the Plerou wording, the new last sentence) and moved the rest to the paragraph before it (the two notes of 2.11, the 3.1 and 5.1 illustration, "at a given horizon"). The box is back to its v1 height. Any further line added to it will overflow again. If you want the notes inside the box, the table of multipliers has to leave it.
- The tables in the January 2, 2018 box and in episode 2 were wider than their boxes (by 13pt and 61pt). Their headers are now on two rows. No number changed.

### %TODO lines in the file

- Above §3.12.3: "Volatility and Loss Quantiles" now appears twice in the book, here and in `appendix_thematicfactors_wiley.tex`. When the original is removed, move `\label{ssc:volatilityquantiles}` and `\label{eq:lossquantilescale}` here in place of the two `tour-` labels.
- The `%TODO` that the first session left above the residual-correlation paragraph of §3.5.2 is removed: the two figures it asked to confirm are confirmed (see 1.13).
- Not a TODO: a `%NOTE to the author` comment above `\paragraph{suggested rewrite}`.

### New labels

`sec:simplehedging` (on the existing section "Simple Hedging"), `sec:tourappendix`, `ssc:tour-model`, `ssc:tour-cfdr`, `ssc:tour-volatilityquantiles`, `ssc:tour-variance`, `ssc:tour-attribution`, `ssc:tour-te`, `ssc:tour-scenarios`, `eq:tour-lossquantilescale`, `tab:stress_scenarios-rewrite`. No label was renamed or deleted. No `\index` entry was removed. New index entries: Return!Excess, Volatility!Change of Horizon, Net Asset Value, NAV (see), Percentage Idio Variance, Drawdown.

### Bibliography entries to add

`sbbi2019` is cited in the footnote of §3.7 (item 2.18) and is not in `../../bibliography.bib`. The source is the one your v1 footnote names. I took author, subtitle and publisher from the publisher's page for the series and from a library record of the series, not from a copy of the 2019 volume, and I could not confirm an ISBN. Please check the entry against your copy.

```bibtex
@book{sbbi2019,
  author    = {{Duff \& Phelps} and Ibbotson, Roger G.},
  title     = {2019 {SBBI} Yearbook: Stocks, Bonds, Bills, and Inflation. {U.S.} Capital Markets Performance by Asset Class 1926--2018},
  publisher = {John Wiley \& Sons},
  address   = {Hoboken, NJ},
  year      = {2019}
}
```

### Numbers recomputed

From `output/BAC_KO_AXUS4_daily_returns.csv` and `output/BAC_KO_AXUS4_estimates.csv`, with scratch scripts that are not in the repository. Every number in the revised passages matches. The ones that are new on the page:

- 2016–2020 daily mean and volatility: BAC 0.0729% and 2.1967%, KO 0.0346% and 1.2585%. 2018–2019: volatilities 1.5097%, 1.0098%, 0.9492%; correlations 0.7128 and 0.4136.
- January 16, 2020: market +0.8826%, BAC +0.1393%, KO +0.2067%.
- Year ending February 18, 2020 (252 days): betas 1.3034 and 0.4106.
- February 19 to March 23, 2020: daily excess returns compounded give −35.4894%, −46.9499%, −36.4447%, and −$10.066M and −$1.495M; with the two-decimal returns on the page, −$10.066M and −$1.495M. Total and cash compounded separately give −$10.077M and −$1.497M. Cash returned 0.1122%. The hedged book peaked at +$0.180M on February 21, and its drawdown was $1.675M or $1.677M according to the convention; both round to $1.68M.
- March 9 and March 16, 2020, with the two-decimal returns on the page: −$2.591M and −$0.630M; −$3.122M and −$0.103M.
- Table 3.1: the intervals reproduce with the usual OLS standard errors and the 97.5% quantile of Student's t with n − 2 degrees of freedom, as §3.12.1 says.
- Episode 5: $400K + $100K = $500K; ±10% × $24.15M = ±$2,415K; $119.4K × √63 = $947.7K.

### Build

`latexmk -pdfxe APC_2nd.tex`, run from the repository root after the last edit: exit 0, 356 pages, no errors.

Compile warnings:

- Undefined citation `sbbi2019` (p. 45). It goes away when the entry above is added.
- Undefined citations `daniel1997`, `rohe2023`, `merton1980` in other chapters. Not from this unit.
- `xdvipdfmx` warns about a link that breaks across pages 25–26 (§3.3). The v1 build does not have it; it comes from the new pagination and will move with the next edit. The text prints correctly.
- Five `Underfull \vbox` warnings in the chapter (pp. 36, 40, 44, 46, 52); the v1 build has none. Each is a page that stops short because the example box that follows cannot break across pages, so the page is stretched to fill. Page 52 shows it most.
- Font warnings for the bold shape of `LibertinePress-Math`. The v1 build has them too.
- No undefined references, no labels defined twice, no overfull lines in the chapter, no "Float too large".

Content, not compile:

- The chapter runs from p. 21 to p. 64: 44 pages, against the 25 to 40 of the brief. About 4 of them are the suggested rewrite, which repeats §3.9, and 7 are the appendix. With one version of §3.9 it is about 40.

## Turn 8 - revise

Agent: Claude Code. File changed: `chapter_tour_wiley_edited.tex`. Section, footnote and page numbers below are those of the PDF built at the end of this turn. The rulings are those of `## Turn 7 - your decisions`.

### Items

- 6.1 not done - rejected ("fixed it already"). The paragraph is as you left it.
- 6.2 done - §3.3, second paragraph: "we add up the daily returns" is replaced by the calculation that Table 3.1 uses. Subtract from each day's return the estimated beta times that day's market return, average what remains, multiply by 252. The 16% of residual noise and the rest of the paragraph are unchanged.
- 6.3 done (as modified) - Main text, footnote 6 of §3.3: the last two sentences are replaced by one, "The 95% rests on textbook assumptions about the residuals that daily data need not meet; Section 3.12.1 states them." Gone are "exact only if", the appeal to the tail counts of §3.5.1, and "The comparisons made in the text do not depend on it"; no robustness check takes its place. Appendix, §3.12.1: two sentences after the description of the intervals give the sufficient conditions (given the market returns, residuals $\epsilon_{i,t}$ independent and normal, with mean zero and the same variance every day: exactly 95%; otherwise the probability can differ, which is why the chapter says "conventional"). This is my reading of your ruling: the main text stays plain and the conditions go in the appendix. If you meant the main text only, delete those two sentences of §3.12.1 and the last clause of the footnote.
- 6.4 not done - rejected.
- 6.5 done (as modified) - The subsection "Two Sources of Beta in a Present-Value Model" (§3.12.2 in v3) is commented out, line by line, under `%TODO: add in chapter 6`. Two changes follow from it, so that nothing points at text that is no longer there: in Example 3.1 the sentence "Section 3.12.2 has the decomposition." is removed (the two sentences before it and the Campbell-Mei citation stay), and the opening paragraph of the appendix no longer lists "the two sources of beta in a present-value model". The numbers of the example are untouched. The remedy the critic proposed is not applied: the sentences it concerned are the ones commented out.
- 6.6 not done - rejected.
- 6.7 not done - rejected ("I have fixed myself"). The check you asked for is under "NAV and AUM" below. I changed nothing.
- 6.8 not done - rejected.
- 6.9 not done - rejected.
- 6.10 not done - rejected ("fixed it myself").
- 6.11 not done - rejected.
- 6.12 not done - rejected ("I fixed it").
- 6.13 not done - rejected.
- 6.14 not done - rejected.
- 6.15 not done - rejected.
- 6.16 not done - rejected.
- 6.17 not done - rejected ("fixed it in text"). See "Noticed in your v3 edits" below.
- 6.18 done - §3.3, "Valuation analysis" item: the citation is now `\mbox{\citep{koller2015}}` and cannot break across lines or pages. In this build it is on one line of p. 26. In footnote 6 the link on "Table 3.1" goes to p. 26 and the link on "3.12.1" to p. 58. `xdvipdfmx` prints no warning, and there is no overfull line. A scratch build of the v3 text shows that your edits had already moved the page break off the citation; the `\mbox` keeps it that way after the next reflow.
- 6.19 not done in the text - the cause is in `APC_2nd.tex`, which this unit may not modify. It is diagnosed and tested: see "For the book owner: footnote links" below.
- 6.20 done - The comment line and the `\filbreak` before Figure 3.4 are removed. Page 44 now holds the last two lines of §3.6, Figure 3.4, the heading of §3.7 and its two-line introduction; episode 3 starts p. 45. The page with two lines is gone and the chapter ends one page earlier, on p. 63. What is left: p. 44 is still a short page, stretched to fill (wide gaps around the heading of §3.7), because the box of episode 3 cannot break and does not fit under the introduction. I added no page-breaking command; that would go beyond the item.
- 6.21 not done - rejected ("I will fix it myself").

### %TODO lines in the file

- `%TODO: add in chapter 6`, above the commented-out subsection (your ruling on 6.5).
- In Example 3.1, above "A present-value model makes this idea measurable.": point to the decomposition once it is in Chapter 6. The pointer to the commented-out subsection was removed.
- Unchanged from turn 5: the one on "Volatility and Loss Quantiles" appearing twice in the book.

### Labels

`\label{ssc:tour-cfdr}` is commented out with its subsection, by the ruling on 6.5. Nothing in the book refers to it any more (checked in every file the book includes). No other label is changed and none is added. The appendix subsections after it renumber (Volatility and Loss Quantiles is now 3.12.2, Scenarios 3.12.6) and so do the appendix equations; every reference is by label and resolves.

### Numbers recomputed

From `output/BAC_KO_AXUS4_daily_returns.csv`, BAC, 2018, 251 days, with a scratch script that is not in the repository:

- Slope 1.0866. Sum of the daily excess returns −15.480%; 252 times their mean −15.542%; 252 times the slope times the mean market return −4.676%; 252 times the mean of (return less slope times market return) −10.865%, the −10.9% of Table 3.1. This agrees with item 6.2.
- Residual standard deviation 1.0338% a day; times √252, 16.41%. 252 times the standard error of the daily alpha, 16.45%.

No number on the page is new: 1.03%, 252 and 16% were there.

### NAV and AUM (the check asked for under 6.7)

Searched every file the book includes.

- "NAV" or "net asset value" occurs once in the book: §3.5.2 (p. 39), "A fund reporting returns on net asset value (NAV) divides by its NAV." The sentence is in v0.
- "AUM" occurs in §3.5.2 (p. 37: your v3 definition, and "GMV is several times its AUM") and in the leverage chapter (leverage is GMV over AUM; the return is PnL over AUM; "5% of AUM").
- No sentence equates the two or uses one in place of the other.
- Two things to know, neither changed. NAV is now used once without a definition (v3 removed it), as the denominator of reported returns, which is the role the leverage chapter gives to AUM. And `\index{AUM|see {Assets Under Management}}` points to an index entry that exists nowhere in the book; there is also a space before the full stop that follows it.

### For the book owner: footnote links (6.19)

- Cause: `APC_2nd.tex`, line 47, loads `setspace` after the class has loaded `hyperref`. `setspace` redefines the command that sets footnote text and drops the anchor that `hyperref` had put there. The footnote marks keep their links; the destinations `Hfootnote.N` are never written. The same line produces "Package microtype Warning: Unable to apply patch `footnote'".
- Tested outside the repository on a four-line document with the book's class (`gappybook`, `libertinepress`), two footnotes, `pdfinfo -dests`:
  - as in the book (`\usepackage{setspace}` after the class): two links, no destination;
  - without `setspace`: `Hfootnote.1` and `Hfootnote.2` present, no microtype warning;
  - `\RequirePackage{setspace}` before `\documentclass`: both destinations present, no microtype warning;
  - `\PassOptionsToPackage{hyperfootnotes=false}{hyperref}` before `\documentclass`: no footnote links at all.
- No file the book loads uses a `setspace` command (`\setstretch`, `\doublespacing`, `spacing`, ...), so deleting line 47 is the simplest fix. Moving it above `\documentclass` as `\RequirePackage{setspace}` keeps the package. I did not test either on the whole book: that needs an edit to `APC_2nd.tex`.

### Noticed in your v3 edits (not changed)

- §3.7, footnote 25 and the sentences before its mark (p. 46): the text says "about 6.9% a year after inflation"; the footnote gives 10.02% and 3.0% and writes "$1.102/1.03-1\simeq6.78\%$". 1.1002/1.03 − 1 is 6.82%, and 1.102/1.03 − 1 is 6.99%. The footnote also has "Damoradan" for Damodaran, and its second sentence starts " reports compound annual rates" with no subject.
- §3.7, same page: "market exposure makes the portfolio worse (. The third is" has an open parenthesis and nothing after it.

### Build

`latexmk -pdfxe APC_2nd.tex`, run from the repository root after the last edit: exit 0, 356 pages, no errors. The chapter runs from p. 21 to p. 63.

Compile warnings:

- Undefined citations `daniel1997`, `rohe2023`, `merton1980` (pp. 69, 98, 102), in other chapters. Not from this unit. `sbbi2019` is no longer cited.
- Six `Underfull \vbox` warnings in the chapter (pp. 30, 37, 41, 44, 46, 52 as the log counts them). A scratch build of the v3 text has the same six (30, 37, 41, 45, 47, 53), so this turn adds none. Page 30 is new since turn 5: Example 3.1 does not fit under "Cash-flow duration" and moves to p. 31.
- "Package microtype Warning: Unable to apply patch `footnote'": see the section on footnote links.
- Font warnings for the bold shape of `LibertinePress-Math`, as before.
- No undefined reference, no label defined twice, no overfull line in the chapter, no "Float too large", no `xdvipdfmx` warning.
