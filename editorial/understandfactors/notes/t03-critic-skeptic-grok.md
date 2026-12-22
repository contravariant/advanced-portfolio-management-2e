# Critic-skeptic notes — understandfactors, turn 3

The text is `chapter_factoradvanced_wiley.tex`. Arithmetic below is recomputed in `editorial/understandfactors/notes/t03-checks.py`. Paper results are taken from the bibliography entries and from the summaries in the library folder named in the brief. Nothing here is a proposal to add the sections the brief assigns to the writer.

### 3.1 · error · correlation figure, groups 1–4 — those groups are called style factors

**Finding.** The sentence that names the style factors names four industry clusters, and then says the rest of the chapter describes them.

**Evidence.** Groups 1–4 are the positive-correlation blocks among metals and chemicals, cyclical industrials, financials, and the consumer-durables/autos/retail chain. The sentence is: "The factors in the first four groups are termed *style factors*, and their description takes most of this chapter." The chapter after that sentence describes country, beta, industries in general, volatility, short interest, active-manager holdings, momentum, and value. It never returns to those four clusters. Elsewhere in the book a style loading is a relative characteristic (size, cheapness, volatility, market sensitivity), and an industry loading is a membership flag (`chapter_factorintro_wiley.tex`, section Loadings). The hedging chapter separates "style factors and a handful of industries."

**Change.** Delete the sentence. The four-set list that follows it (economic environment, trading environment, technical, valuation) is the taxonomy the chapter actually uses. Keep "style" for the non-industry characteristics.

### 3.2 · error · `tab:country_industry_loadings` — countries and the industry partition

**Finding.** The table contradicts the paragraph it illustrates. Several rows assign a company to the wrong country, and three rows give a stock two industries.

**Evidence.** The industry section says industries are a partition: one factor per industry, unit exposure to the industry that contains the stock, zero otherwise. In the table, ATD, L, and WMT each have 1 in both Financials and Consumer. Country flags that do not match the companies in a US-and-Canada sample: F (Ford) is marked Canada; WMT (Walmart) is marked Canada; MGI (MoneyGram) is marked Canada; BBD is marked USA and Industrials. In this sample BBD is the natural ticker for Bombardier, a Canadian industrial; the NYSE ticker BBD is Banco Bradesco, a Brazilian bank. Either reading, the printed row is wrong. The commented R fragment above the table contains the same matrix, so the error is in the source of the table, not in the TeX alignment. The double loading on L is enough to break the partition whether L is Loews or Loblaw; the country of that one row can be left until the author identifies the company.

**Change.** Rebuild the table from the country of listing and a single industry per name, and make the caption agree with that rule. A stock in the table has one country 1 and one industry 1.

### 3.3 · gap · Country, multi-country paragraph — dollar neutrality

**Finding.** Zero exposure to the single country factor is zero net market value. That identity does not survive the multi-country model introduced in the next paragraph, and the table invites the reader to apply it to one column.

**Evidence.** With a unit loading on every stock, the displayed sum is right: country exposure equals net market value. `chapter_factorintro_wiley.tex` states the same identity under that premise. The following paragraph says a regional model has one country factor per country, not one factor for the whole book. Using the unit loadings printed in `tab:country_industry_loadings`: long $10m AAPL, short $10m MSFT, long $5m RY. USA exposure is $0$. Net market value is $+\$5m$. Canada exposure is $+\$5m$. The book is neutral to the US factor and is not dollar-neutral.

**Change.** Keep the algebra for the single-country model. In the multi-country paragraph, say that dollar neutrality is simultaneous neutrality to every country factor.

### 3.4 · error · Beta, exponential-weight footnote — the horizon identity

**Finding.** The displayed equation says the weighted sum of ages equals 80 trading days, and then gives the weight $(80/81)^t$. That weight makes the left-hand side 6,480, not 80.

**Evidence.** For $0<w<1$,
$$\sum_{t=1}^{\infty} w^t = \frac{w}{1-w}, \qquad \sum_{t=1}^{\infty} t\,w^t = \frac{w}{(1-w)^2}.$$
At $w=80/81$ the second sum is $80\times 81 = 6{,}480$. The mean age, the ratio of the two sums, is $1/(1-w) = 81$ trading days, not 80. The weight that sets the mean age equal to 80 is $(79/80)^t$. The half-life of $(80/81)^t$ is about 56 trading days. The prose example just above the footnote ("yesterday weighted at 1, the day before at 1/2, the next day at 1/4") is a one-day half-life, and "the next day" points in the wrong direction. The sentence that the commercial horizon is four to twelve months is a different claim from both the example and the footnote. Checked in `t03-checks.py`.

**Change.** Decide which object the horizon is (mean age, or half-life) and print the weight that matches it. A mean age of 80 trading days is $(79/80)^t$. Replace the one-day illustration with one numerical step of that weight.

### 3.5 · error · Beta, z-scoring — the benchmark's z-scored beta is zero

**Finding.** Centering by the average loading across stocks does not send the benchmark beta from 1 to 0.

**Evidence.** The formula subtracts "the average of all loadings." The same formula in `chapter_factorintro_wiley.tex` is the average over stocks, and the ten-stock example is equal-weighted. A cap-weighted benchmark has raw beta 1 against itself. The equal-weighted mean of the constituent betas is not 1. Three stocks, betas 0.6, 1.0, and 2.0, cap weights 0.5, 0.3, and 0.2: the cap-weighted mean is 1, the equal-weighted mean is 1.2, the sample standard deviation (divisor $n-1$, as in the ten-stock footnote) is 0.72, and the z-score of the benchmark is $(1-1.2)/0.72 = -0.28$. Checked in `t03-checks.py`. The normal-tail counts (top 16%, top 2%, 0.13%) are the right normal probabilities, conditional on the "if betas are approximately normally distributed" clause.

**Change.** Say that a z-scored beta of zero is the equal-weighted average stock in the estimation universe. The cap-weighted benchmark sits at zero only when that average beta equals 1.

### 3.6 · error · Beta compression — "similar" to correlations going to one

**Finding.** Correlations moving toward one do not compress betas. With volatilities held fixed and unequal, the cross-section of betas widens.

**Evidence.** The volatility section writes the identity the compression paragraph needs:
$$\text{beta} = \text{(correlation of stock to market)} \times \frac{\text{(stock volatility)}}{\text{(market volatility)}}.$$
Two stocks, volatilities 10% and 40%, market volatility 15%. At correlation 0.5 the betas are 0.33 and 1.33 (range 1.0). At correlation 1 they are 0.67 and 2.67 (range 2.0). Checked in `t03-checks.py`. The figure can still show the Russell 3000 interquartile range falling from September 2008 to January 2009; that picture is not this mechanism. ("Interquantile range" here is the interquartile range.)

**Change.** Separate the two facts. State the condition under which betas compress: stock volatilities converge, or the estimation window is dominated by a common shock that pulls betas toward 1. Delete "a similar phenomenon occurs with betas" as the link to "all correlations go to one."

### 3.7 · error · Volatility and Value — the premium, and which ratios are profitability

**Finding.** The section tells the reader that the volatility and beta factors have negative expected returns, and also that those premia disappear once profitability and value are in the model. The ratios offered as the example of each characteristic are the other characteristic.

**Evidence.** Three sentences cannot be used together. The summary line is "the volatility factor has negative returns." The investor takeaway is "By having positive exposure to beta and volatility, the portfolio manager incurs expected losses." The second bullet says that after profitability and value are added, "the excess returns of low-vol stocks (and beta) disappear," citing Beveratos et al., Fama and French (2016), and Novy-Marx (2016). In the model this book is teaching, beta and volatility are estimated jointly with the other factors. The premium the manager "incurs" is the residual one, which the bullet says is gone. The footnote's "So" does not close the gap: "a highly profitable stock is typically a low-volatility and low-beta one" is a statement about characteristics, and the positive profitability premium is not a deduction from it. The parenthetical "profitability (e.g., Earnings-to-Price)" uses a price yield. The value section then lists "(Revenues − Cost of Goods Sold)/Assets" and "Net Income/Equity" among characteristics that "seem to describe the same returns" as book-to-price. Those are gross profitability and return on equity. The chapter's own figure treats profitability as a separate composite (return on equity, return on assets, cash-flow margins, gross margin, sales to assets) and treats earnings-to-price as earnings yield.

**Change.** Call earnings-to-price a valuation yield. Take gross profitability and return on equity out of the value list; the profitability panel already has them. Split the raw long-high-volatility portfolio from the residual factor inside a model that already contains profitability and value, and do not state a negative residual premium in the same subsection that cites the premium's disappearance.

### 3.8 · error · `sec:crowding` — short interest and holdings as one deleveraging proxy

**Finding.** Active-manager holdings and short interest are not two measures of the same deleveraging flow.

**Evidence.** The text says: "Both the AMH factor and the short interest factor are proxy measures for the deleveraging process." The cycle in `fig:deleveragincgcycle` is excess supply: funds sell the positions they hold in common. A long-short book that cuts leverage from 2×/2× to 1×/1× sells its longs and buys to cover its shorts. High-holdings names see extra supply. Heavily shorted names see covering, which is extra demand. The same shock moves the two characteristics in opposite directions. The rest of the short-interest section describes a different mechanism, informed shorting, whose average return is negative for the stock. That can sit beside squeeze risk. It is not the long-side fire sale drawn in the figure.

**Change.** Keep the fire-sale loop for overlapping long holdings. Say that covering reduces short interest while the long book is being sold. Leave the negative average return of high short interest on the informed-shorting argument already in the section.

### 3.9 · error · `tab:momentum` — trend-following weights are not proportional to the printed returns

**Finding.** The paragraph says the trend-following book is long every stock, proportional to its return. The printed weights are a halving ladder.

**Evidence.** "Trend Following is long in all the stocks, proportional to their returns." One-year returns in the table: FB 43.5, MSFT 40, GOOG 20.7, IBM 11.2, NFLX 8.2, AMZN 7.4. Weights proportional to those returns, scaled so FB is 1, are 1, 0.920, 0.476, 0.257, 0.189, 0.170. The table prints 1, 1, 0.5, 0.25, 0.125, 0.125. MSFT is tied with FB despite a lower return, and NFLX is tied with AMZN. Checked in `t03-checks.py`. The MO column does match the sentence "long (equal weights) the top two and short the bottom." The returns themselves are the author's 28 November 2019 snapshot; this note does not reprice them.

**Change.** Either replace the TF column with weights proportional to the printed returns, or describe the column as a rank ladder. Keep the proportionality sentence only if the column satisfies it.

### 3.10 · error · Momentum term structure — the sign attributed to Novy-Marx

**Finding.** The third bullet gives a negative expected return to the window that, in the cited paper, contains the strongest positive lag. The caption of the quantile plot also calls daily scaled returns cumulative.

**Evidence.** The lead-in attaches `\citep{novymarx2012}` to the whole term structure. The third bullet says: "a stock with large positive returns in the period between 15 months ago and a year ago will have negative expected returns, every other characteristic being equal." The library summary of that paper (Novy-Marx, *Journal of Financial Economics* 2012) says the mean winner-minus-loser increases with lag through month 12 and then collapses, and that the 12-to-7 window, not the recent 6-to-2 window, carries the premium. A year ago is lag 12, the peak of that profile, not the start of a negative window. The second bullet, continuation "between one month and one year," flattens the distinction the paper is about. The short-horizon reversal bullet is a separate, standard fact; lag-1 winner-minus-loser is negative in the same summary. Separately, the caption of `fig:momentum_qqnorm` says "cumulative returns, 2007–2017," while the same caption and the paragraph z-score daily factor returns by a three-month volatility. `fig:momentum_ts` is labeled 1998–2020.

**Change.** Attribute to Novy-Marx the result in the summary: the lag profile rises through month 12, and months 12 through 7 dominate months 6 through 2. Keep one-month reversal as its own fact, with its own source. If a negative window beyond twelve months is retained, cite the paper that estimates that window and do not call it Novy-Marx. In the quantile caption, delete "cumulative" and align the dates with the series actually plotted.

### 3.11 · error · Momentum, lower-tail dependence — "momentum's returns become insignificant"

**Finding.** The two cited papers do not show that momentum is redundant once lower-tail dependence is included.

**Evidence.** The text says the authors "make momentum redundant, i.e., the LTD factor has positive returns (like momentum) and, given LTD, momentum's returns become insignificant," citing `\citep{chabiyo2018, ruenzi2018}`. The bibliography entries are different papers. Chabi-Yo, Ruenzi, and Weigert (*Journal of Financial and Quantitative Analysis*) price crash sensitivity in the cross section: strong lower-tail-dependence stocks earn more than weak ones. The library summary of that paper reports a positive momentum loading of the crash portfolio; it does not report a test in which momentum's alpha disappears. Ruenzi and Weigert (*Economics Letters*, "Momentum and crash sensitivity") run a spanning regression. The library summary of their US table: three-factor alpha of UMD falls from 11.9% a year ($t=4.32$) to 1.8% ($t=0.52$) on 50 annual observations. Internationally the average alpha falls from 11.6% to 8.6%, and many country alphas stay large. Their stated conclusion, in that summary, is that a substantial part of momentum is a crash-risk premium, not that the premium is gone. An insignificant residual on 50 annual points is not a finding that the expected return is zero.

**Change.** Say that high lower-tail dependence earns a positive premium in the cross section, and that a crash-sensitivity factor overlaps momentum. Delete "redundant" and "become insignificant." If the spanning regression is kept, give the sample and the residual alpha, and say the international evidence is partial.

### 3.12 · error · Momentum, the Merton paragraph — negative momentum is not moneyness

**Finding.** A negative momentum loading does not mean the equity has become an out-of-the-money call on the firm's assets. A successful book is not forced to be long momentum.

**Evidence.** The text says: "When a company has large negative momentum loadings, the value of the option has decreased, and the company's assets have therefore lost value. If the option was in the money, now it's less so, and may in fact be an out-of-the-money option." Momentum is the stock's past relative return. A stock can fall because expected growth falls or the discount rate rises while asset value and debt are unchanged; the Gordon identities two pages later move the price for exactly those reasons. Counterexample: a stock that goes from 20 times book to 15 times book has negative twelve-month momentum and is still an equity claim far above the liquidation value of the assets. Chesapeake and Seadrill in early 2016 are the distressed case the paragraph is reaching for; the "therefore" covers every negative-momentum name. The practical sentence is also stronger than its mechanism: "A successful portfolio manager unavoidably holds a portfolio that is long momentum." A book that buys long-horizon losers and sells long-horizon winners is short the medium-term momentum factor. The chapter lists that reversal as a real technical characteristic. That manager can be successful and short momentum. What the paragraph gets right, and Daniel and Moskowitz are cited for, is narrower: the crash in a rebound comes from the short leg, the past losers.

**Change.** Keep the 2009 rebound and the energy-stock episode as episodes about the short leg. Qualify the option story as a claim about distressed names whose equity is close to the default boundary, not about negative momentum in general. Replace "unavoidably" with the mechanism that is actually true: a book that keeps its winners and its losers accumulates long momentum, and the risk model is what prices that accumulation.

### 3.13 · error · Value — the distress cite, and the three-factor cite

**Finding.** Griffin and Lemmon are cited as support for a distress premium. Their result is the failure of that premium. The three-factor-model citation points at the cross-section paper.

**Evidence.** The risk bullet says value stocks earn more as compensation for distress risk, citing Chen and Zhang, and then: "If we further sort distressed firms according to BTOP, then high BTOP companies have higher returns than low BTOP ones `\citep{griffin2002}`." The sort difference is real and is not the paper's conclusion. The library summary of Griffin and Lemmon (*Journal of Finance* 2002) says the book-to-market spread is 14.44% a year in the highest O-score quintile against about 3–5% in the low-distress quintiles, and that the extra spread comes from the growth leg: high-distress, low book-to-market firms earn 6.36% a year and have three-factor alphas of about −0.73% and −0.87% a month, with higher risk loadings, not lower. That is evidence against "higher expected return is compensation for bearing those priced risks," which is the sentence the cite is attached to. Separately, "their influential three-factor model `\citep{fama1993}`" resolves, in `bibliography.bib`, to the entry titled "The Cross-Section of Expected Stock Returns" (volume 47, number 2, pages 427–465). The three-factor paper is the other key, `fama1993a`, "Common Risk Factors in the Returns on Stocks and Bonds." The later phrase "their 1992 paper" is the cross-section result and currently has no citation of its own; the year field on `fama1993` is 1993, so a cite to that key will not typeset as 1992. The bibliography is outside this unit.

**Change.** Leave Chen and Zhang on the risk hypothesis, and say that it is a hypothesis, as the text already does. Move Griffin and Lemmon out of that bullet. State their result: among distressed firms the book-to-market spread is large because the distressed growth stocks earn low returns and the three-factor model does not price them. Point the three-factor sentence at `fama1993a`. Point the "1992 paper" sentence at `fama1993`, and flag the year field for the bibliography owner.

VERDICT: fix-first

The style sentence, the loadings table, the age-weight identity, the benchmark z-score, the compression analogy, and the trend-following column are false as written, each by a counterexample that uses only the page. The Novy-Marx sign, the lower-tail-dependence redundancy claim, the Merton step, and the Griffin and Lemmon attribution are the citations that will mis-teach a reader who trusts the footnotes.
