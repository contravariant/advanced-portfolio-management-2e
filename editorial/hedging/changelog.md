# Changelog - hedging

Writer turns append here: what changed, item by item, and why.

## Turn 1 - draft

Agent: claude. Base: `a3a217c` (`hedging-v0`). Files changed: `chapter_limits_wiley.tex`
(+205 / -8 lines), `chapter_hedging_wiley.tex` (3 lines, each with one sentence
appended). Line numbers below are those of an editor or `grep -n`.

### What changed, item by item

`chapter_limits_wiley.tex`

1. **Section 10.3, "Hedging a Portfolio Against Non-Factor Risk"** (lines 161-248;
   was `TO DO`). New label `sec:nonfactorhedging`. Four subsections, one per step
   the brief asks for: State the Risk; Measure the Sensitivity; Choose the
   Instrument; Decide How Much to Hedge. Boxes: Example "The technology portfolio
   and a theme that the model does not have" (on the six stocks of Table 10.2);
   Insight `ins:hedgecorrelation` (a hedge removes the squared correlation);
   boxed rule `eq:hedgefraction` (fraction to hedge = 1 - 1/t^2, zero below t = 1);
   Insight `ins:hedgefraction` (its derivation); Procedure `proc:nonfactorhedge`.
   The section also keeps two promises made earlier in the book: Chapter 4,
   line 435 ("Chapter 10 returns to this noise when we use these portfolios to
   hedge") and Chapter 3, Section "Simple Hedging" ("In Chapter 10 I will extend
   this calculation to hedging several factor exposures").
2. **Section 10.4, "Modeling and Hedging the Risk of an IPO"** (lines 249-304;
   was `TO DO`). New label `sec:iporisk`. Three subsections: What You Know on the
   First Day; Hedge With Peers, and Learn as You Go; What a Hedge Cannot Reach.
   Boxes: Example "An IPO in the technology portfolio" (a $10M position added to
   Table 10.1); Procedure `proc:iporisk`.
3. **Section 10.6, "Scenario-Based Risk Management"** (from line 335).
   - New opening paragraph (line 336): what a scenario is, with a pointer to
     Section 3.x (`sec:scenarioanalysis`).
   - New subsection 10.6.1 "What the Risk Model Does Not See" (`ssc:unmodeledrisk`,
     lines 338-347): the brief's "understanding unmodeled risk".
   - New subsection heading 10.6.2 "Replaying History" (`ssc:replayinghistory`,
     line 349) placed above your text, which is otherwise unchanged except for
     the three phrases the brief names:
     - "So far we have examined factors one by one ... the chapter's model" ->
       "In Chapter \ref{ch:factordetails} we examined factors one by one ...
       that chapter's model".
     - "three regimes from earlier in the chapter" -> "three regimes that we met
       in Chapter \ref{ch:factordetails}".
     - "is the subject of Chapters \ref{ch:managingportfolio} and
       \ref{ch:managingfactorrisk}" -> "is the subject of Chapter
       \ref{ch:managingportfolio} and of the earlier sections of this chapter".
   - New subsection 10.6.3 "Formulating a Scenario of Your Own"
     (`ssc:formulatingscenarios`, lines 423-464), after your boxes
     `proc:factorreplay` and `ins:factorbets`: Table `tab:scenarioformulation`
     (from the factor data) and Procedure `proc:formulatescenario`.
4. **Takeaways**: one item added (item 8), naming non-factor risk, IPOs and
   scenarios. One item only, because the box sits after your `\newpage` and has
   room for about two more lines before it moves to a page of its own.
5. **Section 10.2.2, line 89**: the sentence "The optimal percentage variance
   allocated to the market is" ended with no formula; the formula was in a
   comment (lines 85-88) under your `%TODO:`, written with `\text{\sharpe}`,
   which does not compile. I left your four comment lines as they are and added
   the same formula below them in the notation of line 80:
   (market variance)/(total variance) = 1/(1 + (Sharpe_port/Sharpe_m)^2).
   It reproduces the numbers in your text (1/10, 5.9%, 2.7%). **Please rule on
   it**: it is the one place where I added to an existing passage.
6. **Line 111**: `\label{ssc:singlestocklimit}` added to the subsection
   "Setting an Upper Limit on Single-Stock Holdings", which had no label and
   which the new sections refer to.

`chapter_hedging_wiley.tex`

7. **Opening box** (lines 6, 8, 10): one short sentence appended to each item:
   "And three more: non-factor risks, IPOs, scenarios."; "And no risk model sees
   every risk."; "You will run scenarios regularly." They are this short on
   purpose: with two more lines the box no longer fits under the chapter title
   and floats to the second page, after the heading of Section 10.1.

Nothing was removed. No `\label` or `\index` was removed or renamed; 13 labels and
20 index entries were added. The bare carriage returns inside lines of both files
(18 in `chapter_hedging_wiley.tex`, 5 in `chapter_limits_wiley.tex`, now lines
137-139) are still there, byte for byte. TeX counts them as line ends, so line
numbers in `APC_2nd.log` for `chapter_limits_wiley.tex` are 5 higher than the ones
above after line 139.

### Length

Built PDF: Chapter 10 is pp. 243-282, **40 pages**; Chapter 11 opens on p. 283.
The brief's limits are "not less than current" (27 pages of text plus a blank
verso in your build of December 30) and "not more than 40pp". The chapter is
**at the ceiling, with about half a page of slack** (p. 281 has 18 lines before
your `\newpage`). Any net addition in later turns needs a cut of the same size.
The first draft came to 48 pages. To reach 40 I cut, from my own text only:
a TikZ figure of the hedge-fraction curves; the corrected risk decomposition as
a table (now one sentence); a table of what is known on the first day of an IPO
(now one sentence); a table of correlation against variance removed (now one
sentence); longer bullet lists; three more takeaway items. Each can come back if
you raise the ceiling.

### Assumptions

1. **The brief has three unfilled placeholders.** Thesis: I used the example in
   the placeholder ("keep factor risk low, know which trades reduce it, and hedge
   the risks the factor model does not see"). Non-factor risk "which?": the
   worked example is a theme, spending on artificial-intelligence infrastructure,
   on the six stocks of Table 10.2; oil, rates and tariffs appear as one-line
   illustrations. "Anything else": nothing assumed.
2. **Every input of the two new examples is hypothetical**, and the page says so
   ("Suppose that...", "The betas are invented for this example; they are not
   estimates for these companies"). See "Where the numbers come from".
3. **How much to hedge.** The rule 1 - 1/t^2, with a floor at zero, is the
   shrinkage factor of *The Elements of Quantitative Investing* for hedges built
   on estimated time-series betas; Insight `ins:hedgefraction` derives it on the
   page with one-course statistics. It shrinks toward zero, which is right when
   you had no reason to expect an exposure.
4. **The IPO hedge shrinks toward one, not toward zero.** Before there is data,
   the guess is the average beta of the peers to their own basket (one), and the
   variance-minimizing hedge for a guess of that kind is the guess itself. With
   data, estimate and guess are combined with precision weights (as in
   `sec:variant`), which is shrinkage toward one (as in `ssc:beta`). I did
   **not** use the sentence of the other book, "It is common practice to shrink
   predicted loadings toward zero", because I could not derive it on the page
   for a peer-based guess. An earlier version of my draft applied 1 - 1/t^2 to
   the day-one hedge; that was wrong and is gone.
5. **Noise in factor-mimicking portfolios.** Appendix 14.8 proves that with the
   model's own portfolios the exact hedge is optimal even when they carry
   residual risk. So the text separates two cases: own-model portfolios (hedge in
   full, cite 14.8) and instruments whose noise is unrelated to the book (ETF,
   bank basket, a mimicking portfolio on other stocks), where the best hedge is
   the squared correlation times the exposure. Chapter 4's ten-stock example
   (0.4% and 0.57% a day) gives 0.33.
6. **The theme is counted, not hidden, in the model's idiosyncratic variance.**
   The model counts it stock by stock (18.0) and misses the cross terms (25.60 as
   one bet). This is why the total moves little (14.1 to 14.4) while the split
   moves a lot (85% to 73% stock-specific).
7. **Scenario horizon**: twenty trading days, stated as the choice of the
   example. "Worst window" means the lowest sum of daily returns, the same
   convention as your replay tables, with exposures held fixed.
8. **Recommendations written in your voice that are mine, for you to confirm or
   strike**: "A hedge is for a risk on which you have no opinion"; "If it
   accounted for less than one percent ... I would not trade. I would set a
   limit ... and keep the theme among my scenarios"; for an IPO, "use the high
   end of the range of the peers" for idiosyncratic volatility, zero for
   Momentum, and "Do not ask for more than you would be content to receive in
   full"; for a scenario without history, "err on the large side".
9. **`\chapternotice` not added.** AGENTS.md lists it in the structure of a
   chapter and Chapter 10 does not have it. I added it and took it out again: it
   pushes the opening box to the second page and costs a page. `\chaptermark{Factor
   Risk}` is where you put it (after the box) and still says "Factor Risk", so the
   running head is "CHAPTER 10. FACTOR RISK".

### Open questions for the author

1. Is the thesis in Assumption 1 the one you want?
2. Is an AI-infrastructure theme the right worked example, or do you want oil or
   rates, which could be done with real series?
3. Do you want estimated betas in the Section 10.3 example (TODO at line 178) and
   a real listing in Section 10.4 (TODO at line 259)? Both need data that are not
   in the repository.
4. The formula restored at line 89 (item 5 above): keep, change, or remove?
5. `\chapternotice` and the text of `\chaptermark` (Assumption 9).
6. Citations of *The Elements of Quantitative Investing* (`paleologo2025`): I had
   the LaTeX source, not the printed book, so the three citations carry no
   section number. Add them if you want them.
7. The footnote "Reference added by Claude on December 30, 2026." follows the
   first citation of each of the three new references (lines 208, 253, 280). Say
   if you want another form.
8. Table `tab:scenarioformulation` uses twenty-day windows. A five-day version is
   computed (worst five days for the book: June 2-8, 2020, -$3.77M) and is not in
   the text. Do you want it?
9. The points under "Noticed in your text and not changed".

### TODOs left in the text

| File | Line | TODO |
|---|---|---|
| `chapter_limits_wiley.tex` | 85 | Yours, empty (`%TODO:`), above the commented formula. Untouched. See item 5. |
| `chapter_limits_wiley.tex` | 178 | The six theme betas, the 12% theme volatility and the standard error of 0.15 are illustrative inputs, not estimates. Estimates need daily idiosyncratic returns of the six stocks and a theme return series. |
| `chapter_limits_wiley.tex` | 259 | The peer averages (0.8, 1.0), the 35%-60% range of peer idiosyncratic volatilities, the $10M allocation, the 0.4 dispersion of peer betas, the 25% basket volatility and the regression beta of 1.6 are illustrative inputs. A real listing needs loadings and returns of listed peers. |

### Bibliography entries to add

None of the three is in `../../bibliography.bib` (searched; `figlewski1981` there
is a different paper). Until they are added, the build reports three undefined
citation keys.

```bibtex
@article{ederington1979,
  author  = {Ederington, Louis H.},
  title   = {The Hedging Performance of the New Futures Markets},
  journal = {The Journal of Finance},
  year    = {1979},
  volume  = {34},
  number  = {1},
  pages   = {157--170}
}

@article{field2001,
  author  = {Field, Laura Casares and Hanka, Gordon},
  title   = {The Expiration of {IPO} Share Lockups},
  journal = {The Journal of Finance},
  year    = {2001},
  volume  = {56},
  number  = {2},
  pages   = {471--500},
  doi     = {10.1111/0022-1082.00334}
}

@article{rock1986,
  author  = {Rock, Kevin},
  title   = {Why New Issues Are Underpriced},
  journal = {Journal of Financial Economics},
  year    = {1986},
  volume  = {15},
  number  = {1--2},
  pages   = {187--212},
  doi     = {10.1016/0304-405X(86)90054-1}
}
```

How they were checked (web search on December 30, 2026) and what each supports:

- `ederington1979`: journal, volume, issue and pages confirmed from two
  reference lists. I believe the DOI is 10.1111/j.1540-6261.1979.tb02077.x but
  did **not** confirm it, so it is not in the entry. Supports: the share of
  variance a minimum-variance hedge removes is the squared correlation.
  <https://www.dallasfed.org/~/media/documents/research/papers/1980/wp8001.pdf>
- `field2001`: confirmed on RePEc. The abstract gives the four numbers used in
  Section 10.4: 1,948 lock-ups, "typically 180 days", a "permanent 40 percent
  increase in average trading volume", a "three-day abnormal return of -1.5
  percent". I read the abstract, not the paper.
  <https://ideas.repec.org/a/bla/jfinan/v56y2001i2p471-500.html>
- `rock1986`: confirmed. Supports the sentence on allocations (you receive
  little of the offerings everybody wants and all of those nobody wants). I
  relied on descriptions of the paper, not on the paper itself.
  <https://scilit.com/publications/8f9d54932a924ad890b41308c4a4073f>

### Where the numbers come from

**From the factor data** (`../../factordata/factor_returns_YYYY.csv`, 5,699 trading
days, January 2, 1998 to August 25, 2020; returns in percent; rolling sums of
daily returns; exposures of Table `tab:synthesisattribution` held fixed). Two
independent scripts, one in plain Python and one in pandas, agree; both first
reproduce your tables (2016: -2.989; 2008: +9.279; 2009: -10.908; 2007: -1.700).

- Table `tab:scenarioformulation`, left: the twenty-day window most adverse to
  each exposure. Market Sensitivity +13.31% (April 5 to May 3, 2001); Volatility
  +8.59% (May 18 to June 15, 2020); Medium-Term Momentum -7.69% (March 20 to
  April 14, 2000); Profitability -2.17% (December 28, 1999 to January 25, 2000);
  Value +5.32% (December 29, 2000 to January 29, 2001). Line PnLs -2.662, -1.718,
  -3.076, -0.434, -0.532; total -8.422.
- Right: the twenty-day window with the lowest total PnL, March 9 to April 3,
  2009: +8.97, +8.20, -4.44, +0.03, +3.29; lines -1.794, -1.640, -1.776, +0.006,
  -0.329; total -5.533 (from the rounded lines; -5.532 from unrounded data).
- Standard deviation of the daily factor PnL of the book over the whole sample:
  $0.1914M; times sqrt(20) = $0.86M; 5.533/0.856 = 6.46 ("about six and a half
  times").

**Hypothetical inputs** (stated as such on the page): theme betas -0.20, +0.30,
+0.25, +0.10, +1.20, +0.40; theme volatility 12%; idiosyncratic volatility 36%
and 400 days in the standard-error illustration, hence 0.15; IPO: $10M, peer
loadings 0.8 and 1.0, peer idiosyncratic volatilities 35%-60%, typical
idiosyncratic volatility 30%, dispersion of peer betas 0.4, basket volatility
25%, residual volatility 60%, regression beta 1.6 after 60 days; scenario
returns: Momentum -6%, theme +15%, stock -30%.

**Derived on the page from those and from your tables**: theme exposures and
their total (-42.18); $5.06M; 18.0, 25.60, 30.25, 151.00, 206.85, $14.4M and the
shares 14.6%, 12.4%, 73.0%; 26,527 and 162.9; $24.4M, t = 1.73, 0.665, $28M,
-$14M; 0.33 from Chapter 4's 0.4% and 0.57%; MCFR sum -7.0; $6.0M, $14.3M, 18%;
n/(n+36) and 0.5, 0.625, 0.87; 1.375 and $13.75M; $3M against 13.0/16 = $0.8M;
0.5025, -$5.5M, -$2.4M, $6.3M.

### Taken from *The Elements of Quantitative Investing*

Read in `latex_old/EQI - USE THIS DIRECTORY/ch_hedging.tex` (lines 1-355 and
603-642) and `ch_statsmodels.tex` (around lines 779-785). Used: the minimum-
variance hedge ratio and the hedged variance (1 - rho^2); the shrinkage factor
1 - 1/t^2 for hedges on estimated betas and the remark that in more than one real
instance the hedged portfolio was riskier than the unhedged one; the list of
hedging instruments (futures, ETFs, banks' thematic baskets); imputing the
loadings of a new stock by regression on the characteristics that are known.
Not used: a closed-form answer to an exercise on hedging with factor-mimicking
portfolios, which does not agree with Appendix 14.8 of this book.

### Noticed in your text and not changed

1. Section 10.2.2, lines 94-103: two formulas for the same ratio. With the
   numbers of the example (3%, 15%, 0.5, 1.5) the first gives 1/16 = 6.25%, as
   the text says; the second (lines 98-101) gives 0.6. With its two Sharpe
   ratios swapped the second gives 1/15, which is the market's GMV as a fraction
   of the portfolio's GMV, not of the total, and then agrees with the first:
   (1/15)/(1 + 1/15) = 1/16. The example also writes `\sharpe_w` where the
   formulas write `\sharpe_{port}`.
2. Table 10.1: INDUSTRY has $Vol "392" (3.9?); Semi HW has $Vol 3.36 with an
   exposure of -33 (0.33?); the industry rows sum to 7.70% against 7.4%.
3. Tables 10.1 and 10.2 are not on the same scale: the six positions have a
   gross value of $315M, the book has an idiosyncratic volatility of $13.0M and
   exposures up to $320M. My examples take both tables as given.
4. Takeaways, item 6: "Don't go below 70% idio var"; Section 10.2.1 says 75%.
5. Section 10.2.3 derives the single-stock limit for stocks "all of the same
   volatility". Section 10.4 relies on this to scale the limit for an IPO.
6. Chapter 3 has an undefined reference, `tab:stress_scenarios` (p. 63). Not in
   this unit.

### What I did not read in full

The task asks for the whole book to be read before writing. Read in full: the
task, the brief, the plan, both unit files, `APC_2nd.tex`, the preface, Chapters
1-5, the main file of Chapter 6, Chapters 7-9 and 11-13, and the appendix up to
line 412 (which includes Sections 14.5, 14.7 and 14.8). **Not read line by line**,
only outlined by headings and searched for hedging, scenarios, IPOs, lock-ups
and stress tests (no hits that bear on this unit): `finite_model_of_alpha.tex`,
`chapter_idioreturns_appendix.tex`, `chapter_theory_of_alpha_appendix.tex`, and
the appendix from line 412 to the end (optimal event trading, optimal drawdown
policies). `../../newcommands.tex` and `../../bibliography.bib` were searched, not
read end to end.

### Build

`latexmk -pdfxe APC_2nd.tex`, five runs, the last on the final text: exit 0,
415 pages, no errors.

Warnings in the last run:

- Undefined citations: `ederington1979` (p. 265), `field2001` (pp. 269, 271),
  `rock1986` (p. 270). Expected until the entries above are in the bibliography.
- Undefined reference `tab:stress_scenarios` on p. 63 (Chapter 3; not this unit).
- In the two unit files: no overfull boxes; 7 underfull boxes in
  `chapter_limits_wiley.tex`, none in `chapter_hedging_wiley.tex`.

Layout, which is content rather than a compile issue: every insight and
procedure box is a float, so a box that does not fit where it is written moves
to the next page. As built, each new box lands in its own section; Insight 10.3
and Procedure 10.2 are on pp. 267-268, the last two pages of Section 10.3.
