# Decisions - riskperformancetour

Yours alone. turns.py lists each round's items here; you rule on them.

## Turn 4 - your decisions
<!-- turns: turn 4 -->
<!-- After each '=>' write: accept | reject | modify: <what to do instead>.
     Items you leave blank are not implemented. -->
- 1.1 (error, codex) §3.9 lines 529–551, Table 3.10 - compounding excess returns => modify: remark that the formula holds well as an approximation for small returns in absolute values => reject: I fixed it myself
- 1.2 (error, codex) §3.9 lines 529, 543, 550–551 - terminal loss and drawdown use different starting marks => accept
- 1.3 (gap, codex) §3.9 lines 529–542, 552 - a market move alone does not determine total PnL => modify: the suggested correction is not clear. So add a note at the end of the section titled: \paragraph{suggested rewrite} with your own rewrite of the entire section
- 1.4 (gap, codex) §3.9 lines 551–556 - what the KO replay can establish => reject
- 1.5 (error, codex) §3.8 lines 520–523 and §3.9 line 529 - full-year betas available only in hindsight => reject
- 1.6 (gap, codex) §§3.5.2, 3.8 lines 308, 520, 523 - stability and crisis speed => accept
- 1.7 (error, codex) §3.8 lines 491 and 523 - gross and margin depend on existing positions => reject
- 1.8 (clarity, codex) §3.8 lines 491–493 - country exposure and the hedge instrument => reject
- 1.9 (error, codex) §§3.7–3.8 lines 485, 493, 510–518 - beta cancellation and replication => reject
- 1.10 (clarity, codex) §3.8 line 493 - short-sale carry => modify: replace the text `(earning a rebate less a borrow rate\index{Shorting Stocks!Borrow Rate})` with `(earning a rebate less a borrow rate\index{Shorting Stocks!Borrow Rate}\footnote{Note that some brokers, such as Interactive Brokers, already quote the rebates net of borrow fees.})`
- 1.11 (error, codex) §3.7 lines 475–483 - variance share does not allocate profits => reject
- 1.12 (error, codex) §3.5.2 lines 387–390 and line 577 - projection absorbs part of an omitted driver => modify: make this subtle point in a footnote. 
- 1.13 (error, codex) §3.5.2 lines 387–390 - same industry does not establish a strong correlation => modify:  this belong in a footnote
- 1.14 (error, codex) §§3.5.1 and 3.9 lines 208, 210, 259, 527, 556 - volatility, units and horizon => accept
- 1.15 (error, codex) Insight 3.1 lines 235–259 - the table gives an exceedance threshold => accept
- 1.16 (clarity, codex) Insight 3.1 lines 220–225 - normalization in the cited test => accept
- 1.17 (gap, codex) Insight 3.1 and §§3.6, 3.9 lines 213–231, 424–440, 541–542 - precision needed for the examples => accept
- 1.18 (clarity, codex) §3.6 lines 424–445 - what the \$87.4K measures => accept
- 1.19 (clarity, codex) §3.5.2 lines 374–378, p. 35 - one identity has two equation numbers => accept
- 1.20 (clarity, codex) §3.3 lines 86–88 - what the confidence intervals establish => accept
- 1.21 (clarity, codex) §3.4 lines 150, 189–193 - the industry betas use return innovations => reject
- 1.22 (clarity, codex) §3.4 line 182 - debt risk and the probability of default => reject
- 1.23 (gap, codex) §3.3 line 127 - the cross-reference gives a practitioner estimate => accept
- 1.24 (error, codex) §3.3 line 130 - access does not imply public information => accept
- 1.25 (gap, codex) §§3.2–3.3, 3.5.2, 3.7–3.8 lines 77, 90, 130–135, 379, 419, 477–485, 493, 520 - scope of practice claims => reject
- 1.26 (clarity, codex) Figures 3.1–3.3 and lines 67, 138, 177–181, 374–387, 477–481 - symbols and units => modify: just define symbols when they appear
- 2.1 (gap, gemini) Whole chapter vs. brief - missing chapter-end appendix and unharmonized footnote algebra => accept
- 2.2 (gap, gemini) Whole chapter vs. brief - missing qualitative backbone and practitioner intuition from `factors201.tex` => accept
- 2.3 (gap, gemini) §§3.5–3.9 vs. brief - disconnected example portfolios instead of a unified single-factor episodic arc => accept
- 2.4 (gap, gemini) §§3.5–3.9 vs. brief - second half of the chapter has zero visuals =>
- 2.5 (clarity, gemini) §3.1 lines 20–60 & Fig. 3.2 - undefined terms and symbolic flowchart appear before alpha and residual are introduced => accept
- 2.6 (error, gemini) §3.2 line 75 - expectation, diversification across stocks, and market neutrality are conflated => accept
- 2.7 (clarity, gemini) §3.2 lines 67–74 - unannounced shifts between fitted OLS line, population model, and conditional expectation => accept
- 2.8 (gap, gemini) §3.3 lines 86–136 - missing intuition for why returns pin down beta but not alpha, missing link to Chapter 6, and undefined closing terms => accept
- 2.9 (gap, gemini) §3.4 lines 138–197 - volatility used before definition, missing 2018–2019 volatility/correlation inputs, and unmotivated symbols in Example 3.1 => accept
- 2.10 (clarity, gemini) §3.4 footnotes 6–10 (lines 147–185) - dense empirical-survey footnotes interrupt the chapter's teaching voice => reject
- 2.11 (error, gemini) §3.5.1 Insight 3.1 (lines 212–260) & line 282 - uncheckable Coca-Cola 3-sigma loss, hidden Student-t rescaling, and contradiction on equal-volatility tail risk => accept
- 2.12 (clarity, gemini) §3.5.1 lines 212–282 - Insight 3.1 appears before the normal baseline table and empirical tail counts that motivate it => accept
- 2.13 (gap, gemini) §§3.4, 3.5, 3.7 (lines 196, 210 fn, 402 fn, 483 fn) - unstarred main text leans four times on a starred FAQ section in Chapter 4 => accept
- 2.14 (clarity, gemini) §§3.5.2 & 3.7 (lines 308–352, 385, 402, 481–483) - one mechanism (Pythagoras for uncorrelated variances) explains four results but is only named for the first two => accept
- 2.15 (error, gemini) §3.5.2 line 387 & Procedure 3.1 - correlated-residual volatilities cannot be reproduced from printed numbers, and Step 3 skips correlation-to-covariance => accept
- 2.16 (gap, gemini) §3.5.2 lines 290, 383, 419 & §3.9 line 550 - NMV, GMV, and NAV/AUM are defined piecemeal, causing unit and drawdown-denominator stops => accept
- 2.17 (error, gemini) §3.6 lines 422–446 - Jan 2, 2018 PnL numbers do not follow from printed inputs, and per-leg attribution hides a key sign insight => accept
- 2.18 (clarity, gemini) §§3.5.2, 3.6 & 3.7 (lines 374–380, 472–485) - split of ex-ante variance decomposition across §3.6, 1926 real-return opening detour, unnamed percentage idio variance, and mixed tracking-error horizons => accept
- 2.19 (gap, gemini) §3.8 lines 491–518 - unexplained ETF short-rebate/futures mechanics and no non-unit-beta worked case for Procedure 3.2 => accept
- 2.20 (gap, gemini) §3.9 lines 526–557 & Table 3.10 - unstated formulas for factor-shock vs. historical-replay scenarios, rounding mismatches, and missing ex-ante performance scenarios => accept
- 3.1 (error, grok) First Steps in Risk Decomposition — 73% of variance is not 73% of PnL => accept
- 3.2 (error, grok) Insight `ins:volatilityscale` — "volatility is (almost) all you need to manage risk" => accept 
- 3.3 (error, grok) Lessons under Table `tab:stress_scenarios` — March 9 is not the Coca-Cola story => reject
- 3.4 (error, grok) Simple Hedging — "$3.35M when 2020 arrived" => accept
- 3.5 (error, grok) Simple Hedging — "almost doubled the stock-only GMV of $15M" => accept
- 3.6 (gap, grok) Cash-flow duration — the cited fit explains almost none of beta => accept
- 3.7 (gap, grok) Table `tab:BACestimates` — "95%" after the chapter rejects the errors those intervals assume => accept
- 3.8 (gap, grok) Where Does Alpha Come From? — "as we will see" in Section `sec:trading` => reject

## Turn 7 - your decisions
<!-- turns: turn 7 -->
<!-- After each '=>' write: accept | reject | modify: <what to do instead>.
     Items you leave blank are not implemented. -->
- 6.1 (error, codex) §3.2, line 76 (2.6) - When expected return equals alpha => reject: fixed it already
- 6.2 (error, codex) §3.3, line 89 (2.8) - The proposed calculation misses the market adjustment => accept
- 6.3 (error, codex) §§3.3 and 3.12.1, lines 87 and 788–792 (1.20, 3.7) - What the 95% calculation assumes => modify: you must understand that the main text is not for a quantitative audience so it must not be exceedingly precise. So edit accordingly
- 6.4 (clarity, codex) §§3.2–3.4 and 3.9, lines 76, 89, 141 and 611 (1.26, 2.9) - Definitions still arrive late => reject
- 6.5 (gap, codex) Example 3.1 and §3.12.2, lines 194–196 and 795–799 (2.9, 2.1) - Assigning the entire beta to one source => modify: §3.12.2 as a whole is really unclear. Comment the entire subsection with a %TODO: add in chapter 6
- 6.6 (error, codex) §3.5.1, lines 237–252 (1.16, 2.11) - What survives rescaling => reject
- 6.7 (error, codex) §3.5.2, line 370 (2.16) - NAV changes with performance => reject: I have fixed myself. Check that NAV are never conflated with AUM.
- 6.8 (gap, codex) §3.5.2, line 409, footnote 20 (1.13) - Which pairs the median covers => reject: you are nitpicking
- 6.9 (error, codex) Procedure 3.1, step 3 and §3.12.4, lines 419, 859 and 869–871 (2.15) - Shorts and zero residuals => reject
- 6.10 (error, codex) §3.5.2, line 441 (2.16) - Industry tilts and long–short risk => reject: fixed it myself
- 6.11 (gap, codex) §3.6, lines 508–511 (2.2, 1.18) - What the rally explains => reject
- 6.12 (error, codex) §3.7, line 555 (2.2) - Good alpha and the value of market exposure => reject: I fixed it
- 6.13 (gap, codex) §3.8, line 565 (2.19) - Margin on the ETF short => reject: irrelevant
- 6.14 (gap, codex) §3.9, both versions of episode 5, lines 642–659, 679–696 and 917–921 (2.20) - The quarter is a new modeling assumption => reject: small returns and linear approximation
- 6.15 (error, codex) §3.9, suggested rewrite, line 668 (1.3, 1.14) - The normal model has no finite loss cutoff => reject
- 6.16 (gap, codex) §§3.12.5 and 3.12.7, lines 896 and 923–927 (2.1, 1.1) - Linking daily excess PnL => reject
- 6.17 (error, codex) §3.7, line 555 (2.18) - Missing citation and wrong publisher => reject: fixed it in text
- 6.18 (error, codex) §3.3, pp. 25–26 - The Table 3.1 link goes to Koller => accept
- 6.19 (gap, codex) New footnotes, pp. 38 and 50 - Missing PDF destinations => accept
- 6.20 (clarity, codex) §§3.6–3.7, pp. 43–45 (2.3) - Two lines occupy page 43 =>  accept
- 6.21 (clarity, codex) §3.9, pp. 51–52 (1.3) - The original ending floats into the alternative => reject: I will fix it myself
