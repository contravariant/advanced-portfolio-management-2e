# Weekly review — *Advanced Portfolio Management, 2nd edition*

**Date:** 2026-11-29 (America/New_York) · **Source:** Google Drive `_STABLEPROJECTS/Advanced Portfolio Management 2nd edition` (I only read it; nothing in Drive was changed)
**Build root:** `APC_2nd.tex`. Bibliography is `../../bibliography.bib` and macros are `../../newcommands.tex`, both outside the folder. I checked citations against `APC_2nd.bbl`.

> **How line numbers work here.** All `file:line` references count `\n` newlines, the same way `grep -n` does. Five files contain lone carriage returns (`\r`): `chapter_factoradvanced_wiley` (26), `chapter_hedging_wiley` (18), `chapter_limits_wiley` (5), `chapter_performance_wiley` (77), `chapter_portfolioconstruction_wiley` (61). Editors that treat `\r` as a line break will show larger numbers in those files, so search for the quoted text if a reference looks off. Normalizing the line endings (`dos2unix`/`tr '\r' '\n'`) is itself a recommended cleanup.
>
> **Earlier reviews.** I couldn't list `~/APM2-review/` because the target machine is a phone (see the delivery note at the end). I found no earlier `review-*.md` on the box or in the bot's store, so this review has no "addressed / remaining" comparison. The list below is the baseline.

---

## Top priorities

1. **Finish or cut the empty material.** All of `chapter_execution_wiley.tex` ("Trade Your Ideas", lines 3–11) is empty section headings. Other empty sections: leverage:39–47 (five), limits:160/163 (`%NEW` Hedging Against Non-Factor Risk; IPO), performance:13 ("Deconfusing Performance Management"), appendix:348 ("Optimization Formulations"). On top of that, `finite_model_of_alpha.tex` is `\input` twice (theory_of_alpha:128 **and** appendix:146), so that whole section prints twice.
2. **Fix the substantive math and number errors** that a careful reader will catch:
   - limits:98–99: the approximate GMV ratio is inverted. The appendix (:208) has it right.
   - portfolioconstruction:28–29 (IR labelled "Sharpe") and :271 (√252 × *annualized* vol).
   - Lo (2002) standard-error wording, portfolioconstruction:280–284.
   - EWMA mean-lag equation, factoradvanced:103–105.
   - Risk-decomposition table and MCFR signs, hedging.
   - Attribution sums and the two disagreeing position tables, performance:19–23 and :200–210.
   - Leverage: \$vol example (leverage:59, \$30M should be ≈\$24M) and the table row at leverage:128 (3.50 should be 5.00).
   - Appendix: custom-factor reconciliation (appendix:321–334) and the robust-MVO limit (appendix:229, τ→∞ gives the *proportional* rule, not equal-sized).
3. **Update the stale empirics and facts, and modernize the factor material.**
   - Simons is described as alive (portfolioconstruction:14; he died 10 May 2024).
   - Factor figures stop in 2017/2020, the momentum table is as of Nov 2019 (FB), and factoradvanced:332 says value drawdowns are "not large".
   - Add the factor-zoo/replication debate, IPCA/latent factors, covariance shrinkage, and momentum crashes (see §A).

Next tier: a single, consistent notation for Sharpe/IR, covariance, and factor returns (§D). Turn `\ref` into `\eqref` for equations and add `~` before references (§E). Fix the labels that have spaces in them or misleading names (§E).

---

## A. New research ideas, grounded in the literature

Every reference below is one I am confident exists. Keys in `code` are already in the .bib.

1. **Write the empty Execution chapter around a single model you already have.** The appendix already contains the optimal event-trading Euler–Lagrange solution (appendix:530–708) and quadratic-cost drawdown control (appendix:1809ff). Bring a non-technical version into `chapter_execution_wiley` and link it to the literature:
   - Almgren & Chriss (2001), "Optimal execution of portfolio transactions", *Journal of Risk*.
   - Gârleanu & Pedersen (2013), "Dynamic trading with predictable returns and transaction costs", *Journal of Finance*. This is the natural multi-asset, alpha-decay extension of your single-asset model: aim toward a moving target portfolio.
   - Obizhaeva & Wang (2013), "Optimal trading strategy and supply/demand dynamics", *Journal of Financial Markets* (transient impact).
   - Square-root impact: Tóth et al. (2011), "Anomalous price impact and the critical nature of liquidity in financial markets", *Physical Review X*; and the book by Bouchaud, Bonart, Donier & Gould (2018), *Trades, Quotes and Prices*, Cambridge University Press.

   This would also correct appendix:564, which says the empirical cost exponent is "closer to 2". The square-root law puts impact cost near the 1.5 power of size, so the quadratic model should be presented as a tractable approximation that overstates the cost of large trades relative to small ones.
2. **Implementation shortfall with opportunity cost.** managingportfolio:85 defines shortfall without the cost of unfilled shares. Perold (1988), "The implementation shortfall: paper versus reality", *Journal of Portfolio Management*, is the reference. A worked example where the unfilled residual on a winning event costs more than impact would make the point vividly for fundamental PMs.
3. **Strategy capacity and anomaly trading costs.** Novy-Marx & Velikov (2016), "A taxonomy of anomalies and their trading costs", *Review of Financial Studies*. This fits the participation-constrained equal-sized portfolio (appendix:350ff) and the IR-vs-breadth discussion (performance:296).
4. **The factor zoo and replication** (factorintro / factoradvanced):
   - Harvey, Liu & Zhu (2016), "…and the Cross-Section of Expected Returns", *RFS*.
   - Jensen, Kelly & Pedersen (2023), "Is There a Replication Crisis in Finance?", *Journal of Finance*.

   Together they give a balanced 2026 view: many factors replicate in a Bayesian sense, but multiple-testing hurdles matter. They also help the custom-factor workflow (appendix:261ff). Add a "how many characteristics did you try?" step and the deflated Sharpe ratio of Bailey & López de Prado (2014), "The Deflated Sharpe Ratio", *JPM*.
5. **Latent and characteristic-based factor models**, as a short box in factoradvanced on what has changed since the 1st edition:
   - Kelly, Pruitt & Su (2019), "Characteristics are covariances: A unified model of risk and return", *JFE* (IPCA).
   - Lettau & Pelger (2020), "Factors that fit the time series and cross-section of stock returns", *RFS*.
   - Giglio & Xiu (2021), "Asset pricing with omitted factors", *JPE*.

   Practical angle: a PM's custom factor (appendix:261) is effectively a one-column IPCA. Say so, and show when a residual-return regression on an *orthogonalized* characteristic is the right test.
6. **Covariance estimation for sizing.** The robust-MVO section (appendix:210–245) mentions Ledoit–Wolf. Add:
   - Ledoit & Wolf (2004), "A well-conditioned estimator for large-dimensional covariance matrices", *JMA*.
   - Ledoit & Wolf (2017), "Nonlinear shrinkage of the covariance matrix for portfolio selection: Markowitz meets Goldilocks", *RFS*.
   - Fan, Liao & Mincheva (2013), POET, *JRSS-B*.

   You could also show numerically that the τ² ridge in appendix:227 is a special case of linear shrinkage of the *idio* block.
7. **Sizing: one unifying observation.** Under Grinold's "alpha = IC × σ × z", mean-variance sizing of idiosyncratic bets gives dollar idio vol ∝ z. That is the risk-parity / proportional-to-score rule. Putting this sentence in the sizing chapter (portfolioconstruction §§ on the proportional and risk-parity rules) would connect the four rules. For risk parity proper, cite Maillard, Roncalli & Teïletche (2010), "The properties of equally weighted risk contribution portfolios", *JPM*.
8. **Momentum crash and risk management.** Daniel & Moskowitz (2016), "Momentum crashes", *JFE*, gives the 2009-style rebound mechanism that belongs next to the momentum section and the drawdown chapter. Da, Gurun & Warachka (2014), "Frog in the Pan", *RFS*, is a cheap, intuitive momentum refinement for fundamental PMs.
9. **Factor definitions.** In the value/quality section (factoradvanced:295–299), refer readers to Fama & French (2015), "A five-factor asset pricing model", *JFE*, and Novy-Marx (2013), "The other side of value: The gross profitability premium", *JFE*, so the profitability items in the "value" list have a home.
10. **Drawdown math beyond one-year loss.** The leverage upper bound (leverage:87–100) controls the probability of a *one-year loss*, but calls it "max d.d.". The maximum drawdown of a drifted Brownian motion has known asymptotics (Magdon-Ismail, Atiya, Pratap & Abu-Mostafa (2004), "On the maximum drawdown of a Brownian motion", *Journal of Applied Probability*). Either rename the quantity or add a box converting "loss in a year" to "drawdown over the horizon". That would also tie the leverage chapter to the very good Grossman–Zhou appendix.
11. **Short-interest data.** performance:435 says short interest "is still not included in most commercial risk models". factoradvanced, however, displays a short-interest factor from a commercial model. Reconcile the two. A forward-looking note on the SEC's 2023 short-position reporting rule (Rule 13f-2 / Form SHO) would also be valuable. Please verify its current compliance date before writing it in.
12. **Cross-referencing.** Many derivations (factor-mimicking portfolios, MCFR, percentage idio) are treated more rigorously in *The Elements of Quantitative Investing* (Paleologo, Wiley, 2025). One pointer sentence in the appendix intro (appendix:4) would let the appendix shrink.

---

## B. Structure and exposition

- **Intro is a to-do list.** intro:4–20 reads as an internal list of new material:
  - it has duplicates;
  - it promises "allocators", "Quant research for fundamental managers" and "Epilogue" chapters that don't exist;
  - it says "skip the double-starred chapter";
  - intro:21 says appendices are at the end of each chapter, but there is a single appendix.

  The acknowledgements are copied from the 1st edition.
- **problemstatement:4** ("1995 … same tools … in 2020", "elementary book") clashes with "Advanced" and with 2026. The problem list doesn't map to the new chapters (Theory of Alpha, Managing the Portfolio, Losses). problemstatement:9–14 ends with a colon before a commented-out quote, so a dangling colon prints. problemstatement:54 references a chapter through `sec:leverage`.
- **Overlap:** limits §factor-risk and managingportfolio §how-much-idio both present the same √p table and argument. Keep one and cross-reference it. The thresholds also disagree: the limits insight (:63) says 75%, the limits takeaway (:222) says 70%, and managingportfolio says 70→80%.
- **Duplicate "FAQ About Performance"** headings: portfolioconstruction:262 and performance:443.
- **Performance chapter:** :13 "Deconfusing Performance Management" is empty and is followed by sections titled just "Factor" and "Idiosyncratic". Either write the bridge text or merge. :15 "rotates around the Sun" is a joke that falls flat in print.
- **factoradvanced:**
  - :35–38 announces four sets of factors, but the sections differ: Technical is merged into Trading, and Growth/Profitability have no subsections.
  - :32 calls industry/market groups "style factors".
  - The takeaways (:337–341) list categories that don't match the chapter.
  - :99 "first chapter" should be a `\ref`.
- **Appendix balance:** "Optimal Drawdown Policies" (appendix:709–≈2700) is about half the 3,502-line appendix. It is well written but heavy compared with the chapter it supports. Consider a separate technical note or online supplement. It also uses sentence-case subsection titles ("Why drawdown control matters", "Market model") where the rest of the book uses Title Case, plus its own `dd:` label scheme.
- **Leverage chapter:**
  - :14 says "this section", but it is a chapter.
  - :148 "main formula in this answer" is left over from the FAQ format.
  - :87–89 introduces κ as a stress multiplier without saying it applies only to the loss tail.
- **Losses chapter** is the most polished. I checked the \$ schedule (Table `tab:loss-cushion-schedule`, :204–212), the 3.95% figure (:217), the 70%×\$70M = \$49M and 2.8%-of-GMV arithmetic (:219), and the 115%→80% schedule (:232). All are correct. Its proportional-cushion rule matches the Grossman–Zhou appendix (appendix:900–925, 1157), which is a nice piece of internal consistency worth pointing out in the text.

---

## C. Technical and mathematical corrections

### Sizing (chapter_portfolioconstruction_wiley)

- **:14** says Jim Simons is alive. He died on 10 May 2024.
- **:28–29** labels the IR formula as "Sharpe Ratio".
- **:271** puts √252 × (annualized vol) in the denominator. It should be daily vol, or drop the √252.
- **:280–284.** Lo (2002) gives the SE for the *per-period* SR, SE ≈ √((1+SR²/2)/T), and then annualizes. The text applies it to the annualized SR. The worked example at :287 does it correctly. Also state the iid assumption, and point to the deflated SR (Bailey & López de Prado 2014) for multiple testing.
- **:84–87 vs :107–108.** The text says the proportional and risk-parity rules ignore conviction size and use the sign only. The procedure, however, uses κα and κα/σ. Reconcile the two.
- **:65** subtracts the industry return, which implicitly assumes unit industry beta and ignores market/style exposure. **:67** uses an undefined r̄. Linear horizon scaling of alpha ignores decay.
- **:129** says "three rules", but there are four.
- **:177 table:** NMV ≠ ER × 15.8 exactly (e.g., MSFT −0.8 → −13.2), and the NMV units are missing.
- **:204:** the regression should run over the portfolio's names, not the ≈2000-name universe.
- **:258 quarterly table:** consumer buy/sell GMV 0.71 vs vol 0.7 is shown as a +4.2% gain, which looks like a typo. TMT Gaussian 8.1% should be ≈9%.

### Limits

- **:98–99.** The approximate GMV_m/GMV_total formula inverts the Sharpe ratio. The correct ratio is g_m/g_p = (σ_p/σ_m)(SR_m/SR_p), as in appendix:208. The exact :94 formula and the 6.25% / 1% examples are correct.
- **:63** "hard to argue against a p lower than 75%" is garbled; presumably "for a p lower than". See the threshold inconsistency in §B.
- **:102** uses the undefined `\sharpe_w`.

### Hedging

- **Table `tab:riskdecomposition`:**
  - Industry \$Vol "392" should be ≈3.9.
  - Semi HW \$Vol "3.36" for 0.12% variance should be ≈0.33.
  - Every factor vol is ≈|exposure|/100 (1%/yr), which is unrealistic. Use model factor vols.
- **Momentum:** the exposure is −320, but the per-stock MCFR signs and actions (:97–102) correspond to a *positive* momentum exposure.
- **:75** "Chapter 1" should point to the tour chapter via `\ref`.
- **:127** expands ESG as "(Environment, Governance and Sustainability)". It stands for Environmental, Social and Governance.

### Factor chapters

- **factorintro:**
  - :50 "came from Chicago … Banz … Northwestern" is confusing as written.
  - :96 "volatility = annual range" is imprecise.
  - :104 "slightly smaller" for 0.8σ.
  - :119 add the April 2025 tariff shock as a factor-crash example.
  - :132–137 "sum of squared weights is much smaller than one" is not generally true for cap-weighted indices; quote the Herfindahl.
  - Takeaway :211–215 says fundamental models describe *expected* returns, which is questionable; they describe covariances.
- **factoradvanced:**
  - :55 is missing a "+" in the sum.
  - **:103–105 EWMA:** as written, the weights are an unnormalized sum starting at t=1. With w = 80/81 the mean lag of normalized weights from t=0 is w/(1−w) = 80. State the normalization, and preferably parametrize by half-life, w = 2^(−1/h).
  - :173 the "short ratio" definition is wrong; short ratio is days-to-cover, short interest / ADV. :174/:176 definitions are loose.
  - **:255** long-term reversal horizon "15 to 12 months" is wrong; De Bondt & Thaler (1985, *JF*) use 3–5 years.
  - :295–299 the value list has 7 items, but the text says "these four" and includes GP/A and ROE (profitability).
  - :329 "C/F ratio" is undefined.
  - **:332** says value drawdowns are "not large", contradicting 2017–2020.
  - Figures cover 2007–2017 / 1998–2020, and Table momentum is "as of Nov 2019" (FB). Update to 2025.

### Performance

- **:19–23:** the attribution sums contain a stray Σ over t (it mixes per-period and cumulative PnL).
- **:200 / :204 / :210:** the tall and wide position tables disagree (WMB 11 vs −6, XOM 52 vs −42, MRO day-2 sign). The equalized 54.4 matches the wide table.
- **:296** IR = (2p−1)√(252 N): state the assumptions (iid, equal idio vol, hit rate independent of magnitude). Effective N should use idio-vol-weighted positions. It also **disagrees with the appendix** (appendix:169–171), which carries the √(2/π) factor: 12.6 vs 15.9 per √N. Choose one.
- **:338** "in proportion to the constant" should be "inversely proportional".
- **:346** constant participation is POV, which is not exactly VWAP.
- **:435:** short interest "not in commercial risk models" contradicts factoradvanced (§A.11).

### Managing the portfolio

- **:85:** implementation shortfall omits opportunity cost (Perold 1988).

### Leverage

- **:59:** 20%/√70 = 2.39%, so a \$1B GMV gives ≈**\$24M** of vol, not \$30M.
- **:78 example** checks out (5, 6.7, 11.2).
- **:87–103:** the derivation is correct. However, "max d.d." is a one-year-loss quantile, not a drawdown; rename it or add the conversion (§A.10). F⁻¹(0.05) = −1.645 is printed as −1.6 (fine), and κF⁻¹(0.025) = −3.92 ≈ −4 at :142 is fine.
- **Table `tab:leverage`, row :128** (n=100, s=2.5, dd=15%): max leverage = 50 × 0.15/1.5 = **5.00**, not 3.50. I verified the other 15 rows. The caption should state σ = 20% and −κF⁻¹ = 4.

### Appendix

- **:8/:12/:18:** α is called "expected returns" while f ~ N(0, Ω_f). That makes factor expected returns zero, which contradicts the factor chapters. Either give f a mean or say "expected idio return".
- **:32:** f̂ = (BᵀWB)⁻¹ **B** W r is missing a transpose; it should be **Bᵀ**W r.
- **:40:** "minimum-variance portfolio with unit exposure…" holds for W = Ω_ε⁻¹ (minimum *idio* variance). State the condition.
- **:60:** "beta of a portfolio $\bv$" should be **w**, since v is the benchmark.
- **:75:** `\COV_\bb` should be `\COV_\bff`. MCFR is the derivative w.r.t. the *NMV* of asset i.
- **:159–160:** the expectation is garbled: `P(\sign{…}-\sign{…})` and "Σ E|w_i|" with deterministic w. It needs |r_i| independent of the sign hit; state that.
- **:177:** variables switch ŵ → x → x̂, and ŵ_i = |w_i|/GMV needs the absolute value. "N_e" vs "N_eff". **:181** "no identical" should be "non-identical".
- **:188:** "α'x" needs a bold **x**. **:202–204:** the text says "ratio of the optimal dollar volatility", but the formula is market *variance*/total variance.
- **:214:** "E[(α+Bf ε)'x] − (1/2ρ) **stdev**[…]" is missing a "+" before ε. It should also be the **variance**, as the next line (:218) uses.
- **:227–229:** with Ω_α = τ²I and Bᵀx = 0, the solution is x_i = ρ μ_i/(σ_i²+τ²) only approximately; it is exact if μ is already orthogonal to B. The ρ is missing. **As τ→∞, x ∝ μ: that is the proportional rule, not the equal-sized rule.**
- **:249:** the objective (α−x)ᵀ(tα−x) is asymmetric; it should be (tα−x)ᵀ(tα−x). **:253** drops t. **:254:** regression "tα = Bᵀβ + x" should be **B**β.
- **:285:** arctan maps to (−π/2, π/2), not (−1, 1). **:284:** with H(0)=1 the rank lies in (0, 1].
- **:321–334 (custom-factor reconciliation):**
  - c̃ = (**B** − B(BᵀWB)⁻¹BᵀW)c should be (**I** − B(BᵀWB)⁻¹BᵀW)c, also at :324–329.
  - :322 the formula for ε is garbled.
  - **:330** claims c̃ᵀWc̃ = cᵀWc, which is false. Since I−P is W-self-adjoint and idempotent, c̃ᵀWc̃ = cᵀWc̃ ≤ cᵀWc. The numerators agree (cᵀWε = c̃ᵀWr), so g̃ = g^res·(cᵀWc)/(c̃ᵀWc̃), not g^res.
  - The correct statement is that regressing *residual* returns on c̃ equals regressing *total* returns on c̃. Rewrite eq. `eq:fmp` and the conclusion at :336.
- **:552 vs :569:** the risk term is ρσ²/2 at :552 but ρ²σ²/2 at :569; b = ρσ/κ (:584) follows the latter. ρ is also *risk tolerance* in the MVO section (1/(2ρ), :188) and *risk aversion* here, which is a notation collision. I checked the ODE solution (:590–595): it is correct.
- **:564:** "exponent closer to 2" conflicts with the square-root law (§A.1).
- **:599:** "Heavyside'" should be "Heaviside's".

---

## D. Notation inconsistencies

| Concept | Variants found | Suggestion |
|---|---|---|
| Sharpe ratio | `\sharpe` (limits, managingportfolio), `\sharpesym` and bare `s` (leverage), `\text{Sharpe}`, "SR"; prose uses "Sharpe Ratio" (≈100×, chapters) vs "Sharpe ratio" (20×, appendix) and "sharpe ratio" (appendix:199) | one macro; one capitalization |
| Information ratio | `\IR` (theory_of_alpha) vs `\mathrm{IR}` (managingportfolio) vs plain `IR` (appendix:169) | `\IR` everywhere |
| Covariance | `\COV_…` (38×) and `\bOmega_…` (67×), mixed *within the same derivation* (appendix:18–20, 42–46) | one |
| Factor returns | `\bff` vs `\mathbf f` (appendix:8–18 vs :26ff) | `\bff` |
| ρ | risk tolerance (appendix:188) vs risk aversion (appendix:552) | rename one (e.g., λ) |
| Effective N | `N_\text{eff}` vs `N_e` (appendix:175/178) | one |
| Percentage idio | `p`, `p_\text{idio}`, "percentage idio" | `p_\text{idio}` |
| Section labels | `se:`, `sec:`, `ssc:`, `dd:sec:`; chapter labels `ch:` and `sec:` | one scheme (see §E) |

---

## E. LaTeX issues, typos, cross-references

**Checked programmatically** (all `.tex` reachable from `APC_2nd.tex`, plus the `.aux`/`.bbl`/`.blg`):

- No undefined `\ref`/`\eqref`, no duplicate labels, no missing `\cite` keys.
- **66 labels are defined but never referenced.** Fine, but worth pruning.
- **BibTeX warnings (.blg):**
  - `sec13f`: unknown entry type (bibliography line 6757).
  - `jurczenko2015`: empty chapter/pages.
  - `orwell1946`: both volume and number.
- **Labels with spaces:** factorintro:141 `se:characteristic models`; portfolioconstruction:37 `sec:estimating returns`.
- **Misleading or typo'd labels:**
  - portfolioconstruction:1 `ch:hedging` on the *sizing* chapter; it is cited as "Chapter \ref{ch:hedging}" at appendix:211 and elsewhere.
  - theory_of_alpha:1 `ch:idioreturns`.
  - leverage:2 `sec:leverage` on a chapter.
  - limits:148 `ssc:signlefactorexposures`.
  - factoradvanced:210 `fig:deleveragincgcycle`.
  - performance:235 a `tab:` label on a figure.
- **`\ref` used for equations (16×).** Examples: factorintro:47 "Eq. (\ref{eq:alphabeta2})"; performance:17, 417; leverage:37, 80, 87, 98, 146, 170; appendix:338, 473, 491. Use `\eqref`.
- **≈103 `\ref` without a preceding `~`**, and **47 uses of `$$`**. Use `\[ \]`/`equation*`.
- **Missing "Section/Chapter" word:** limits:82 "Appendix, \ref"; performance:382 "is in \ref{sec:customfactors}".
- performance:299: "Procedure\footnote" with the `\ref` missing.
- portfolioconstruction:129: `\footnote.{` is a real LaTeX bug and prints a stray period.
- portfolioconstruction:204: "(e.g., ~2000" renders as "e.g., 2000" with a tie; you probably meant "≈2000". portfolioconstruction:218: duplicate `\index`.
- factoradvanced:161: stray `$ $\\`. :108 "}." double period.
- factoradvanced:298: `\textsuperscript{\textcopyright}` is used for a trademark; it should be `\textregistered` or `\texttrademark`.
- factorintro:56: `''Market''` has wrong opening quotes (use ` ``Market'' `). factorintro:57: `\citep{alquist2018}` should be `\citet` + period.
- TODOs that would print or leave holes: factorintro:125, limits:85.
- Line endings: normalize the lone-CR files listed at the top.

**Typos:**

| File:line | Text | Fix |
|---|---|---|
| intro:21 | "loss ends"; "each chapters" | loose ends; each chapter |
| problemstatement:23 | "lack separation" | lack of separation |
| factorintro:104 | "given by \citep{leone1961} by" | drop one "by" |
| factorintro:118 | "50% my" | check |
| factorintro:121 | "enable to PM" | enable the PM to |
| factorintro:137 | "is is" | is |
| factoradvanced:109 | "weight if" | weight of |
| factoradvanced:137 | "affects all stock" | stocks |
| factoradvanced:145 | "it is has" | it has |
| factoradvanced:183 | "hight" | high |
| factoradvanced:254 | "one months" | one month |
| portfolioconstruction:204 | "the the" | the |
| portfolioconstruction / appendix:241 | "shrinked" | shrinkage / shrunk |
| hedging:23 | "wreak" | check context (wreck / wreak havoc) |
| performance:300 | "wtocks" | stocks |
| leverage:158 | "is a primarily a function" | is primarily a function |
| appendix:18 | "$\bepsilon_t$ and multivariate normal" | **are** multivariate normal |
| appendix:29 | "idiosyncractic" | idiosyncratic |
| appendix:192 | "volatilies" | volatilities |
| appendix:599 | "Heavyside'" | Heaviside's |

---

## Things I verified as correct (no action needed)

These are listed so they don't get re-checked:

- **Tour chapter:** tables, Hamada 1.35, duration 0.94%/9.04%, quantile table, \$ vol 145.8K/229.2K, Gaussian/Laplace tail probabilities.
- **theory_of_alpha:** 12.2%, 1/5 weight, IC 0.10, ρ = 0.98.
- **finite_model_of_alpha:** \$0.90, 62%, p = 55%, table.
- **managingportfolio:** √p table, 99.0%, 84.5%/60%.
- **limits:** sharpe-decay table.
- **Losses:** schedule table and examples.
- **Leverage:** bounds derivation and 15/16 table rows.
- **Appendix:** event-trading ODE solution; Grossman–Zhou growth scaling.

## Method

- **Files:** I downloaded 74 `.tex` files (24,510 lines) recursively from the Drive folder, plus `.bib`/`.sty` and the build `.log/.aux/.bbl/.blg`.
  - Core chapters (everything `\input` by `APC_2nd.tex`) were read in full.
  - Legacy/backup/synthesis drafts (`legacy/`, `backups/`, `synthesis_carbon/`, `output/`) were scanned programmatically only.
  - `ch_preface.tex` is empty.
- **Checks:** reference, label and cite checks were done by script against the `.aux`/`.bbl`.
- **Recomputation:** numerical claims were recomputed by hand where flagged.
