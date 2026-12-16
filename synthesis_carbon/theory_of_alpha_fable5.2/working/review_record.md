# Review record

Paper: "An Integrated Theory of Alpha in Fundamental Investing".
Round 1 report: `review_round1.md` (independent referee, 27 November 2026). Verdict: ready
after minor corrections; four major and fourteen minor findings. The draft the referee read
is kept as `draft_before_review.tex`.

Every finding was checked against the model before it was accepted. The computations are in
`verify_theory.py`, CHECK 10, and reproduce the referee's numbers.

| # | Finding | Disposition | What changed |
|---|---|---|---|
| 1 | Major. Five rows of the estimator table do not recover their term, or omit conditions | Accepted | Table 5 rebuilt with a Conditions column. Reliability and recognition: views must be against the market's belief; the price-based slopes are given. Kappa-hat: stated to equal kappa only for a calibrated forecaster who knows what is priced; scale-free form given; the overstatement (0.25 against 0.19) is in the text. News share: the false "news variance grows with the horizon" removed; pressure identified from the autocovariance of adjacent returns. Pressure in place: conditions on the estimate and on Lambda. kappa_eta: the R-squared estimates (1 - rho) kappa_eta. Tests 1 and 2 of Section 4.4 rewritten; test 2 labelled a conjecture. |
| 2 | Major. Horizon statements hold in the calibration, not in the model | Accepted | Result 2 of Section 1.1, the calibration paragraph, the caption of Figure 1 and Implication 5 now say "in the calibration". New paragraph "How the shares move with the horizon" gives what is general: the two limits and the non-monotone news share. |
| 3 | Major. Uniform recognition is assumed silently | Accepted | Stated in Assumption 2.2(c). Table 2 gives the generalization (her own rate replaces rho in (10); factor (rho_Q/rho)^2 in (11)). Table 5 and test 1 say that the slope ratio on her own views estimates her own rate. Implication 1 mentions the catalyst. |
| 4 | Major. The abstract contradicts Proposition 3.1 on who pays for arriving flows | Accepted | Abstract rewritten: information terms (payoff, coming news, demand yet to arrive) are zero-sum; only the decay of pressure in place is the premium. |
| 5 | Theorem 3.2 uses four things outside the numbered assumptions | Accepted | Assumption 2.4 restructured: (b) independence of the found truth from what the market knows, and of her own error from pressure, news and flows; (c) the pressure estimate and the diffuse prior; (e) self-knowledge. New text: the equation of (b) is a decomposition, her own error includes what the market knows and she does not; a valuation built from the price has no pressure in its gap. Table 2 has a row for (c). |
| 6 | Definition 2.1 conflates stated and correct alpha | Accepted | Alpha is the expectation under the true law; the investor's number is her stated alpha. Calibration maps one to the other. Sentence added tying (4) to Proposition 3.3(b). |
| 7 | Table 2: three inaccurate entries, three incomplete readings | Accepted | lambda = 0 row; one-belief row (who pays investor A); cash marked as outside the model; permanent pressure still earns the carry; beta under a shared error conditional on whose error is larger; new row for the prior about the market's belief. |
| 8 | Five implications overclaim | Accepted | Implication 3 cites the $7 view; 4 and 7 labelled as arguments outside the model; 6 says "to first order" and states precision proportional to effort; 5 see findings 2 and 9. The sentence that the noise share is "hardest to keep" is cut. |
| 9 | Fundamental law: three loose ends | Accepted | The differences between (12) and the law are stated where (12) is displayed; TC* = 0.6 is called hypothetical; Implication 5 restates independence across names and periods and says the comparison is of attainable ratios. |
| 10 | "Resolution" outside the approximation of Proposition 3.2 | Accepted | "Up to terms of order phi^(T-t)" in the statement; "pressure aside" wherever resolution is used; Table 5 gives the R-squared with pressure. |
| 11 | Slips in worked numbers | Accepted | 0.50 in Example 3.3; 0.468 in Example 3.2; last sentences of Example 3.1 reworded, with the $1.00 case; valuations quoted net of the premium; Figure 2 bar widths exact. |
| 12 | The one-sentence claim covers two of four components | Accepted | Sentence and abstract extended to the news and flows she can forecast. |
| 13 | Two identifications with the practitioner's list are partial | Accepted | "Correspond to ... within limits" in the abstract; limits stated in the caption of Table 3; new paragraph "Alpha against which benchmark" with the formula. |
| 14 | Section 4.2 reuses v and drops the reaction coefficient | Accepted | v is said to be the reported number; Y = psi N + eps; psi cancels in (13). |
| 15 | Table 6: one row not verified for the survey; glosses too strong | Accepted | "Verified for the reference survey" removed. The Ball-Shivakumar figure was checked at this revision against the abstract (London Business School publication page; RePEc). Glosses for McLean-Pontiff, Mitchell et al., Gabaix-Koijen, Greenwood-Sammon and Brown et al. reworded. |
| 16 | Leftover baggage | Mostly accepted | Scope cut to three sentences and one footnote; the mapping to the survey's summary table moved to the design notes and the README; binary-claim check row removed; bibliography note fixed. Kept, shortened: the footnote naming the survey (the format requires exclusions to be footnoted) and the one sample, now a five-sentence "illustration" (it is the only place where the estimator meets real numbers). |
| 17 | Table 4 overstates the independence of three checks | Accepted | Proposition 3.2 is now checked by exact backward induction on a tree with no conjectured form; the components of Theorem 3.1 are computed from simulated price paths; equation (4) is compared with the theory's IC-squared. |
| 18 | Notation, definitions, layout | Mostly accepted | Notation table extended (c_h, variances, estimate of pressure, paper book, overlay, Section 4.2 symbols). Renamed: capacity weights q_i, overlay w-perp, correlations r_FS, r_SY, r_FY, response of flows chi; the precisions tau_a, tau_m removed so tau is only the exchange rate. "Two numbers summarize her research." The superscripted alpha of Proposition 3.1 defined. "Variant perception" and "beauty contest" explained; "KPIs" removed. Float placement reset. Not changed: the subscript a in eps_a and sigma_a beside the capacity a_i. |

Focused re-check of the changed passages: see `review_round2.md`.

## Round 2 (focused re-check of the changed passages)

Report: `review_round2.md`. Verdict: ready after minor corrections; no major findings; all
four major findings of round 1 resolved. Eight minor findings, all accepted. The statements
they concern are checked in `verify_theory.py`, CHECK 11.

| # | Finding | What changed |
|---|---|---|
| 1 | The new reading of her own error conflicted with the diffuse prior and made one sentence false | The sentence "expected payoff given what the market knows and her view" is replaced by the definition of the calibrated view. The reading of her own error is restated, with a pointer to the Table 2 row for an investor who is informed about the level of the market's belief. The three independence statements used in the proof are now written in Assumption 2.4(b) and (c). |
| 2 | "The news share is not monotone" is not general | Replaced by the criterion: it rises throughout when H >= 2/abs(ln phi), otherwise it falls before it rises (17 months against 12 in the calibration). |
| 3 | Against the conditioning benchmark delta leaves (10) in two places | Stated: delta is set to zero inside c_h as well as in the last term. |
| 4 | With a rate of her own the noise share changes too | Added to the Table 2 row. |
| 5 | "Favors short horizons because rho is concave" is not general | Replaced: the best horizon is no longer than H; shortest when pressure is slight, near H when fast-decaying pressure dominates short horizons. |
| 6 | The calibration slope corrects scale, not composition | Stated in Definition 2.1. |
| 7 | Kappa-hat: what is estimated and when it overstates | Row and paragraph say it is her share about the reported number; overstatement is for a forecaster who cannot tell what is priced; correlation form for a forecast off in scale; m defined in Section 4.2. |
| 8 | Small items | Table 4 limits described as evaluations of (8); lambda times abs(u) in Table 2; Brown et al. gloss; the script prints the ratio from the rounded inputs beside the unrounded one. Also added: rho_Q to Table 1, sigma_{a,n} and "attainable ratio" defined, the weakness of the autocovariance signal noted in Table 5. |

These last corrections are single clauses and sentences. They were not sent back for a
third reading.
