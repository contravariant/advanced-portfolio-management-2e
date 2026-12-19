# Critic-skeptic notes — multifactor, turn 3

The chapter is the place a reader learns what a multi-factor model is. Several of its load-bearing sentences are false, and two of them contradict identities the appendix and the tour chapter already state. Recomputations are in `t03-checks.py`.

### 3.1 · error · opening and takeaway — a positive factor return is not a higher expected return

The cash-flow-to-price paragraph says: "when this return is positive, companies with high ratios have, everything else being equal, higher expected returns than companies with low ratios."

"This return" is the factor return in that period. If it is positive, high-loading stocks had higher *realized* returns. Expected return is \(\alpha_i + B_i E[f]\). A positive realization is not \(E[f]\). The CAPM analogy the sentence appeals to is a statement about a premium, which needs \(E[f] > 0\) and a pricing argument. Neither is stated. Ross is named and not cited (`ross1976` is already in the bibliography). What he added is the pricing restriction — no asymptotic arbitrage implies expected excess returns are linear in the loadings — not the picture of several arrows into a stock. The chapter uses the conclusion and omits the hypothesis.

The takeaway then says fundamental models "describe two features of returns: their expected returns; their risk." The machinery section outputs \((B, \Omega, \sigma)\). The appendix's master equation treats \(\alpha\) as an input you subtract *before* estimating \(f\), not as an output. Chapter "Understand (Some) Alpha" defines alpha as the return you expect in residual space. This chapter's estimation section never produces it. The unstarred text also promises "a list of the most important factors; their interpretation, and why they matter"; that list is commented out at the end of the file. The expected-return claim is left with nowhere to be earned.

Change: say a positive factor realization raises the realized return of high-loading stocks, holding the other factors fixed. Keep any claim about expected returns for the next chapter, and only with the sign of the premium and the no-arbitrage (or empirical) reason. Delete "expected returns" from the takeaway, or point at the alpha chapter and say this chapter estimates the covariance.

### 3.2 · error · the flowchart, the estimation figure, and the appendix are three different models

The tour writes \(r = \alpha + \beta m + \epsilon\) and defines \(\epsilon\) as the zero-mean residual. Idiosyncratic return is \(\alpha + \epsilon\). The appendix repeats that split: stock-specific return \(r - Bf = \alpha + \epsilon\), and \(\epsilon\) has mean zero.

This chapter's opening figure labels the same \(\epsilon\) "Idiosyncratic return" and still adds \(\alpha\) outside it. Under the tour's definition that double-counts alpha. Under the appendix's definition the box is mislabeled.

The estimation figure is a third model: \(r = Bf + \epsilon\), no alpha. The prose then equates "idiosyncratic returns (or residual returns)." The appendix says that regressing \(r\) on \(B\) without subtracting \(\alpha\) adds \(V'\alpha\) to the estimated factor return, unless \(B'W\alpha = 0\). Later attribution (the factor/idio split in "Manage Factor Risk" and "Understand Your Performance") treats those two pieces as a partition. They are a partition only under one of these conventions, and the chapter uses all three.

Change: one sentence, matching the appendix. \(\epsilon\) is the mean-zero surprise; the idiosyncratic return is \(\alpha + \epsilon\); the cross-sectional regression is run on returns after \(\alpha\) is removed, or the contamination \(V'\alpha\) is stated. Relabel the figure.

### 3.3 · error · FAQ on the benchmark — Pythagoras is the wrong theorem, and the general claim is false

The answer says: "By Pythagoras's Theorem (again, in Section measuring risk), the squared volatility of the portfolio is the sum of the squared volatilities of its constituents."

In the tour, Pythagoras is one portfolio, two uncorrelated pieces: market variance plus residual variance. It is not a sum across names, and it is not the whole portfolio variance. The appendix's identity is \(w'\Sigma w = b'\Omega_f b + w'\Omega_\epsilon w\). The sum \(\sum w_i^2\sigma_i^2\) is only the second term, and only if residual covariance is diagonal. The tour's reason for this chapter is that single-factor residuals are *not* uncorrelated. The FAQ assumes the conclusion.

"If the sum of the weights is one, then the sum of the squared weights is much smaller than one" is false. A one-stock portfolio has both sums equal to 1. A 90/10 portfolio has sum of squares 0.82 (`t03-checks.py`).

The equal-weight line then replaces every idiosyncratic volatility by \(\sigma_{\max}\) and says the variance *equals* \(\sigma_{\max}^2/n\). That expression is an upper bound, and only under the diagonal assumption. The question also misreads the tour. Table `portfoliocomparison` is four equal-weight stock portfolios. The zero residual is the idealized market position, and the tour says it is zero *by construction*, because that position's excess return is defined to be the factor. Diversification is a different fact, about a different object.

Change: answer the question that was asked. The market position in the tour has zero residual because it is the factor. Separately, if residuals are uncorrelated, a diversified long-only book's residual variance is \(\sum w_i^2\sigma_i^2 \le \sigma_{\max}^2\sum w_i^2\), which is small when the book is actually diversified. Do not call either result Pythagoras.

### 3.4 · error · FAQ on units — volatility is not a range, and it is not independent of gross market value

"A $10m annualized volatility means that the annual range of variation of the portfolio is $10m; this number is independent of the Gross Market Value of the portfolio."

The tour defines volatility as a standard deviation. The appendix's loss quantile for a Gaussian 1% tail is about \(2.3\sigma\), not \(1\sigma\). A range is not a standard deviation. Dollar volatility scales with positions: "Manage Portfolio Volatility" says dollar volatility, capital, and gross market value are different quantities, and that halving dollar volatility halves gross market value only if the book is otherwise unchanged. The $10m figure depends on gross market value. What the sentence seems to mean is that a dollar-vol quote can be read without a second number. That is not what it says.

The same answer says "Loadings are pure, dimensionless numbers." The machinery section standardizes only "certain" loadings. The size characteristic this chapter itself uses, log market capitalization, changes with the unit of currency until it is centered. After that step the standardized loading is dimensionless and exposure \(=\) loading \(\times\) position is in currency. Before it, the unit claim is false.

Change: volatility is the standard deviation of PnL, in dollars or in percent of a stated base (the tour already distinguishes NAV and net market value). Say loadings are dimensionless after the scaling in the estimation section, not before.

### 3.5 · error · FAQ on a model vol at half of realized vol — the question and the answer describe opposite failures

The question: the model "predicts a volatility that is 50% my current realized volatility," and "a risk budget based on predicted volatility" makes it "very difficult for me to make money."

Half of realized means the model is too low. A cap on predicted volatility then binds *less*, so the budget lets the book get bigger, not smaller. The complaint that the budget makes money hard is the opposite case: predicted vol stuck *above* realized vol, so gross has to come down.

The answer says both. It calls the episode "underestimation," which matches the "50%" clause, and then says that after September 2008, November 2016, or March 2020 it takes "three to six months" for the model "to return to normal levels," which is the model staying high. Those are different failures. The three-to-six-month lag is also an unsourced number. Nothing in the chapter measures it.

Change: split the question. If predicted vol is below recent realized vol, the danger is that the budget understates risk. If predicted vol stays high after a spike, the budget cuts gross and the book cannot take risk. Give the second one the 2008/2020 examples, and do not attach a horizon the book has not measured.

### 3.6 · error · the history cites a rejection as a confirmation, and the "mid-70s" trio is not three mid-70s papers

"It was immediately put to the test. Initial empirical studies confirmed the model" (`black1972a`, `fama1973`).

Black, Jensen, and Scholes write that the evidence "is sufficiently strong to warrant rejection of the traditional form of the model": expected excess return was not proportional to beta. Citing that paper as confirmation is false. Pairing Fama–MacBeth with it does not rescue the sentence.

"In the mid-70s, three separate contributions..." The third is Banz (`banz1981`). "That same year, Barr Rosenberg..." has no year attached to Ross in the text. Rosenberg is 1976; the APT paper in the bibliography is 1976; Banz's published paper is 1981. Three contributions in the mid-70s is not what the citations say.

The size footnote: "Today, the original size effect is not considered a real effect. A survey is `alquist2018`." That paper's abstract says there is still confusion and debate, and that the authors find no *pure* size premium. One survey is not a professional consensus, and a zero premium is not "size is not a factor." Small stocks can co-move whether or not they have a higher mean. The chapter uses Banz to justify a second factor and then, in the same breath, retires the effect.

Change: say the early tests rejected the Sharpe–Lintner intercept and left a flatter slope; date Ross 1976, Rosenberg 1976, Banz 1981; cite Ross. On size, say Alquist, Israel, and Moskowitz find no robust pure premium, and that a risk model can still need a size factor for covariance.

### 3.7 · error · FAQ on the mean — more observations do help, if they are more years

The algebra inside one year is right under the assumptions it does not state: arithmetic returns, uncorrelated increments, known \(\sigma\), no compounding. Splitting a fixed year into \(n\) pieces leaves the signal-to-noise ratio of the mean at \(\alpha/\sigma\). The annualized interval does not shrink with \(n\).

The punchline does not follow. "You can't hope to increase the accuracy of your historical estimates from historical data" and "Even if we have a very large number of observations, the accuracy does not improve." Over \(T\) years the standard error of the annualized mean is \(\sigma/\sqrt{T}\). A hundred years is ten times more accurate than one year. The derivation only shows that sampling *finer* inside a fixed calendar span does not help.

The frequencies the answer names are where the derivation's hypothesis fails. At hourly and ten-minute returns, bid-ask bounce biases the mean and inflates variance. The error does not stay the same; it gets worse. The same FAQ has just said returns are heavy-tailed, and this answer still uses the normal 1.96.

Change: keep the fixed-span calculation, label it as such, and say a longer history improves the mean at \(1/\sqrt{T}\) while a higher sampling frequency does not, until microstructure makes it worse. Merton (1980) is the standard citation if you want one; it is not in the bibliography, so it would be a new entry.

### 3.8 · error · FAQ on z-scoring — the experiment does not show what the question asked, and "mix and match" is false

The question is the right one: two models can disagree factor by factor and agree in the aggregate. The answer tells the reader to center one regressor in a univariate regression with an intercept. The slope does not change. Only the intercept changes. \(R^2\) is unchanged (`t03-checks.py`: slope 2.940 both ways; intercepts 2.024 and 2.404). The sentence "the regression coefficients have changed" is what a reader who runs the experiment will not see. Z-scoring, which the question asked about, also divides by the standard deviation, and *that* rescales the slope. The answer never says so.

"The predictive power of the regression doesn't change if you mix and match the variables" is false. Replacing \(x\) by \(x^2\) changes \(R^2\). Dropping a column changes \(R^2\).

What is true, and what the question needed: if \(B_2 = BM\) for invertible \(M\), then \(f_2 = M^{-1}f\), the residuals are identical, and \(B\Omega B'\) is unchanged. An orthogonal rotation by 60° takes \(f = (0.01, -0.02)\) to about \((-0.012, -0.019)\) and leaves the fitted returns alone. Centering a column does *not* preserve the fit unless a column of ones is already in the span. Without an intercept, the same script's sum of squared errors goes from 213 to 301.

That invariance is exactly why a named-factor hedge is not automatic. "Manage Factor Risk" and "Understand Your Performance" attribute PnL to momentum as distinct from value. Those sentences are meaningful only after the model is pinned down by constraints. The FAQ is the only place this chapter touches the issue, and it says the factors are interchangeable.

Change: state the invertible-recombination fact, including the ones-column condition for centering. Say aggregate risk and residuals are invariant and the individual factor returns are not, so a hedge of "value" after a rotation is a different trade. Delete "mix and match."

### 3.9 · error · the cross-section is presented as having a unique answer; the model in the next chapter does not

"The estimates — the regression coefficients — are the factor returns." The next chapter gives every stock a unit country loading and a unit loading on exactly one industry. Those columns sum to the country column. In a four-stock, two-industry example the \(4\times 3\) matrix has rank 2 (`t03-checks.py`). Ordinary least squares has no unique coefficient vector. The appendix already says so: "With an intercept and a complete set of industry indicators, one must first drop a redundant column or impose an identifying constraint," and it assumes \(B\) has full column rank. This chapter never says it.

"These portfolios have returns equal to the factor returns" is either a tautology or false. If "factor returns" means the coefficients just defined, the portfolio of regression weights reproduces them by construction. If it means the \(f\) in the return equation, the appendix has \(\hat f = f + V'\epsilon\). Equality fails whenever the residual is nonzero, and it also fails if \(\alpha\) was not removed (item 3.2).

The timing contradicts the figure. The caption says the regression uses characteristics "known at the start of the return period." The enumeration receives characteristics before today's open and uses them to estimate *yesterday's* factor returns. Size, value, and momentum update with yesterday's close. Using this morning's file to explain yesterday is look-ahead for every price-based loading the chapter has just discussed. The caption states the right convention. The list of steps states the other one.

This is the section later chapters cite for factor-mimicking portfolios (`se:characteristic models`, including the beta and momentum discussions). It is also marked `\starsection`. The preface says a starred section's results are not used in the rest of the book. The unstarred text of this chapter says those results "are the subject of the next section."

Change: put the appendix's rank condition and the \(V'\epsilon\) error in the estimation section before the word "are." Make the timing sentence match the caption: loadings known at the start of the window, price-based characteristics lagged. Do not star the only account of the object the rest of the book hedges.

### 3.10 · gap · the comparison table ranks "performance" without a metric, and its time-series column is not the time-series model in the literature

Table `modelcomparison` gives time-series models "Low" performance and fundamental and statistical models "High." No metric, no horizon, no universe, no citation. The prose uses "performance" both for volatility forecasts ("comparable performance for volatility prediction") and for whatever makes academics prefer time-series models ("performance concern"). Those are different questions.

The time-series box is defined as regressions on macro series: inflation, growth, confidence. The time-series models a reader of the next chapter will meet are not those. Fama and French, cited there, regress on portfolios sorted on characteristics. That construction is missing from all three rows. Macro time-series factors can be weak risk models; that does not license "Low" for every model fit by a time-series regression. "None of them dominates" is the careful sentence. The table is not.

The statistical paragraph says that past the first factor "factors have hardly any meaning." That is the same non-uniqueness as item 3.8, stated as a property of the factors rather than of the rotation. An orthogonal rotation can attach a meaning to a later component or take the market reading off the first. The chapter does not say the decomposition is not unique.

Change: define the column (bias or RMSE of a variance forecast, over what horizon) or drop it. Put characteristic-sorted portfolio factors in the taxonomy, or say explicitly that they are not the macro time-series case. On statistical factors, replace "hardly any meaning" with "not uniquely ordered or signed."

### 3.11 · error · FAQ on absolute returns — heavy tails do not imply the ratio is below 0.8

"Since we saw that both factor returns and idiosyncratic returns are heavy-tailed, the average absolute daily return is smaller than 80% of the daily volatility."

The normal benchmark is right: \(\sqrt{2/\pi} \approx 0.798\). The tour did show extra three-sigma days in 2016–2020. It did not compute \(E|r|/\sigma\). The implication does not follow from "heavy-tailed." A symmetric mixture with \(P(|X|=1) = 0.98\) and \(P(|X|=4) = 0.02\) has kurtosis about 3.6 and \(E|X|/\sigma \approx 0.93\), above the normal (`t03-checks.py`). For a Student \(t\) with 5 degrees of freedom the ratio is about 0.74, so the direction is right for the family "Manage Portfolio Volatility" uses later, and wrong as a general fact. The chapter states it as a fact.

Change: either drop the sentence, or say that for the \(t\) shapes used later in the book the ratio lies below the normal's, and that this chapter has not measured it on the tour's sample.

VERDICT: fix-first
The opening interpretation of a factor return, the three incompatible decompositions of \(\alpha\) and \(\epsilon\), and the benchmark and volatility FAQs are wrong as written, and later chapters treat those objects as already settled. The estimation section states a regression the appendix shows is not identified.
