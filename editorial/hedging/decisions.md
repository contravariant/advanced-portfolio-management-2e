# Decisions - hedging

Yours alone. turns.py lists each round's items here; you rule on them.

## Turn 5 - your decisions
<!-- turns: turn 5 -->
<!-- After each '=>' write: accept | reject | modify: <what to do instead>.
     Items you leave blank are not implemented. -->
- 2.1 (clarity, codex) §10.1, equation (10.1), p. 244, H25–32 — which PnL and which holdings =>
- 2.2 (error, codex) Table 10.1, p. 245, H47–63 — the industry exposures cannot be exhaustive =>
- 2.3 (error, codex) Table 10.1, p. 245, H58–63 — industry dollar volatility =>
- 2.4 (error, codex) Table 10.1 and §10.1, pp. 245–246, H41–76 — the variance shares use inconsistent totals =>
- 2.5 (gap, codex) Tables 10.1–10.2, pp. 245–247, H35–107 — missing inputs for the risk report =>
- 2.6 (error, codex) §10.1 and the IPO example, pp. 246–247 and 270, H78–82, L268–277 — signed changes and finite trades =>
- 2.7 (error, codex) Table 10.2 and Procedure 10.1, pp. 247–248, H84–117 — the five trades enlarge the short =>
- 2.8 (gap, codex) §10.1.1, p. 249, H124–125 — persistence, rotation dates and PM profitability =>
- 2.9 (error, codex) §10.1.1, p. 249, H127 — ESG =>
- 2.10 (error, codex) §10.1.1, pp. 249–251, H129–147 — the proposed constraints reintroduce nonconvexity =>
- 2.11 (error, codex) §10.2.1, Table 10.3 and Figure 10.1, pp. 252–254, L14–52 — what declines =>
- 2.12 (clarity, codex) §10.2.1 and takeaway 6, pp. 255 and 282, L60–63, L492 — the direction of the limit =>
- 2.13 (gap, codex) §§10.1–10.2 and 10.5–10.6, pp. 244–245, 253–262 and 273–276 — estimates of practice =>
- 2.14 (error, codex) §10.2.2, pp. 256–257, L80–106 — one variance share and two different GMV ratios =>
- 2.15 (gap, codex) §10.2.2, pp. 256–258, L73–80 and L105–109 — what justifies neutrality =>
- 2.16 (error, codex) §10.2.3, pp. 258–261, L112–114 and L148 — diversification and sizing units =>
- 2.17 (error, codex) §10.2.3, pp. 259–260, L114–126 — the denominator of the conviction ratio =>
- 2.18 (error, codex) §10.2.3 and Table 10.4, p. 260, L123–146 — break-even versus a feasible limit =>
- 2.19 (clarity, codex) §10.2.4, p. 261, L152 — 65 free choices =>
- 2.20 (error, codex) §10.2.4, p. 262, L153–158 — the sign of a loss and the side of the bet =>
- 2.21 (error, codex) §10.3 and §10.6.1, pp. 263 and 275, L163–170 and L341 — what the model misses =>
- 2.22 (gap, codex) §10.3.2, pp. 264–265, L180–203 — when 85% becomes 73% =>
- 2.23 (gap, codex) Insight 10.2 and Procedure 10.2, pp. 265–268, L208–215 and L228–246 — specify the trade being regressed =>
- 2.24 (error, codex) §10.3.3, pp. 265–266, L217 — overlapping stocks do not imply a full minimum-variance hedge =>
- 2.25 (error, codex) §10.3.3, p. 266, L219 — trading in order can reopen a hedge =>
- 2.26 (gap, codex) §10.3.4 and Procedure 10.2, pp. 266–268, L224 and L244 — the standard error uses residual volatility =>
- 2.27 (gap, codex) §10.3.4, pp. 264–268, L201, L224 and L237 — the two risk scales =>
- 2.28 (error, codex) Equation (10.2), Insight 10.3 and Procedure 10.2, pp. 267–268, L224–246 — use the magnitude of the statistic =>
- 2.29 (error, codex) Insight 10.3, p. 267, L228–234 — the optimum and the estimated rule =>
- 2.30 (error, codex) Procedure 10.2, p. 268, L242–246 — recalculate after stock trades =>
- 2.31 (gap, codex) §§10.4–10.4.1, pp. 269–270 and 272, L251–261 and L294 — which inputs exist on listing day =>
- 2.32 (gap, codex) §10.4.2, p. 271, L283–289 — the peer prior and the regression =>
- 2.33 (error, codex) Procedure 10.3, pp. 270–272, L280 and L299–301 — the cap and the two hedges =>
- 2.34 (clarity, codex) §§10.4–10.4.3, pp. 269–272, L253, L280 and L292–294 — scope of the IPO evidence =>
- 2.35 (error, codex) §10.5 and takeaway 7, pp. 273–274 and 282, L313–316 and L496 — “perfect” hedges =>
- 2.36 (error, codex) §§10.6–10.6.3, pp. 275–281, L336, L352, L403–406 and L430–458 — what a replay measures =>
- 2.37 (clarity, codex) §§10.6.2–10.6.3, pp. 276–280, L374, L403, L420 and L450 — comparable correlations =>
- 2.38 (error, codex) §10.6.3, p. 280, L448 — twenty-day volatility and the worst loss =>
- 2.39 (error, codex) §10.6.3 and Procedure 10.5, pp. 280–281, L452 and L460–461 — count each shock once =>
- 3.1 (error, gemini) §10.1 Table 10.2 - recommended trades have the wrong sign for Table 10.1's momentum exposure and lack a walkthrough =>
- 3.2 (error, gemini) §10.1 Table 10.1 and column definitions - corrupted `$Vol` figures, missing units, inverted group labels, and undefined `MCFR` sign convention =>
- 3.3 (error, gemini) §10.1.1 - lower bound on factor risk contradicts the NP-hardness paragraph directly above it =>
- 3.4 (error, gemini) §10.2.1 and §10.7 - inverted floor statement ("hard to argue against a $p$ lower than 75%") and conflicting 75% vs. 70%/50% limits =>
- 3.5 (error, gemini) §10.2.2 - contradictory second formula for market GMV share, notation drift, and typos =>
- 3.6 (error, gemini) §10.2.4 - inverted "lenient worst-case", missing absolute value on negative factor return, and no worked example =>
- 3.7 (error, gemini) §10.3.4 and Procedure 10.2 - "t-statistic below one" fails for negative exposures, including Example 10.2 =>
- 3.8 (error, gemini) §10.4.2 and Procedure 10.3 - hedging factor exposures before selling the peer basket double-hedges the IPO =>
- 3.9 (error, gemini) §10.6 opening - false contrast claims earlier tools all use the risk model and scenarios take none of its inputs =>
- 3.10 (error, gemini) §10.7 - "perfect hedges" claim is false, Takeaway #2 slips into Chapter 7 sizing with a typo, and new sections are compressed into one line =>
- 3.11 (clarity, gemini) §10.5 - move Systematic Hedging directly after §10.2, link Section 9.5, and add a five-level comparison table =>
- 3.12 (clarity, gemini) §10.2.1 - repeats Section 9.6 wholesale instead of referring to it, with leftover first-edition pointers =>
- 3.13 (clarity, gemini) §10.1 Box 10.1 and §10.1.1 - duplicate Steps 6–7, repeated Chapter 7 steps, and unglossed optimization objectives =>
- 3.14 (clarity, gemini) §10.6.2 and §10.6.3 - unframed Chapter 5 attribution seam, abrupt book-switching, and mixed-portfolio shock lines =>
- 3.15 (gap, gemini) Chapter opening - `introboxenv` lacks a unified thesis, `\chaptermark` is stale, and `\chapternotice` is missing =>
- 3.16 (gap, gemini) §10.2.3 - CPR derivation conflates universe size with portfolio size, skips a volatility step, and contains typos =>
- 3.17 (gap, gemini) §10.3.1–§10.3.4 - missing intuitive bridges for stock-by-stock theme subtraction, FMP noise, SE formula, and imperfect-instrument hedging =>
- 3.18 (gap, gemini) §10.4.1 and §10.4.2 - day-1 Short Interest and HF Ownership left unaddressed, unbridged precision-weight ratio, and missing early-trading caveats =>
- 3.19 (idea, gemini) §10.3.3 - add a compact comparison table of the four non-factor hedging instruments =>
- 4.1 (error, grok) tab:riskdecomposition - industry volatility of 392, and the groups that "sum to 100%" =>
- 4.2 (error, grok) tab:stockloadingsandcontributions - every recommended trade enlarges the momentum short =>
- 4.3 (error, grok) ssc:factorrisklimit - "hard to argue against a p lower than 75%" =>
- 4.4 (error, grok) ssc:marketrisklimit - the second GMV formula inverts the Sharpe ratio =>
- 4.5 (error, grok) ssc:singlestocklimit - the displayed test puts the ratio outside the square root, and the 50% sentence =>
- 4.6 (error, grok) Optimize If You Must - the program puts back the constraint the paragraph rejects =>
- 4.7 (error, grok) takeaway item 7 - "this will generate perfect hedges" =>
- 4.8 (error, grok) proc:iporisk step 4 - the peer basket double-counts the factor hedge =>
- 4.9 (error, grok) ssc:factorrisklimit - a lower p does not let you run at a lower leverage =>
