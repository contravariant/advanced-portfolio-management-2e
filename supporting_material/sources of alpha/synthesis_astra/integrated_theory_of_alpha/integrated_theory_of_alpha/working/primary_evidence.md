# Narrow primary-source evidence check

Checked 2026-11-27. Local full-text copies were used for substantive context; official publisher/author/institutional URLs checked for metadata. The two submitted manuscripts remain the synthesis corpus. These four publications supply primary support for selected claims, not a complete literature review.

## Schafhäutle and Veenman (2024)

**Use:** In covered firm-quarters, the pre-announcement difference between crowdsourced and sell-side consensus forecasts predicts whether earnings/revenues meet or beat sell-side expectations, but the authors find no statistically significant incremental association with announcement-window abnormal returns. This supports the distinction between forecasting the published surprise and forecasting unpriced news; it does not prove exact zero alpha.

**Location/design:** Table 3, printed p.431; discussion p.437. Initial Estimize sample: 48,586 firm-quarters, 2,668 firms, 2012–2020 (Table 1). Return window is [0,1]. Table 3 includes forecast-difference bins, firm controls and historical meet/beat frequencies; standard errors cluster by firm and calendar-year-quarter. Covered firms are relatively large (mean CRSP size decile 8.1).

**Boundary:** Table 2 separately finds realized surprises measured against crowdsourced forecasts incrementally explain announcement returns. Do not conflate this ex-post explanatory relationship with the pre-release forecast-gap result. Coverage was not randomized, and results concern this sample/predictor, not all crowd forecasts or all forecasts.

Verified version: final published TAR 99(2), 421–456, DOI 10.2308/TAR-2021-0055. Full text: https://pure.uva.nl/ws/files/228699463/Crowdsourced_Forecasts_and_the_Market_Reaction.pdf

## Haddad, Huebner and Loualiche (2025)

**Use:** Institutional investors become more price-sensitive when competitors are less aggressive, but estimated strategic adjustment only partially offsets a shift toward passive investing. Their model counterfactual attributes roughly an 11% reduction in individual-stock demand elasticity to the historical passive shift after allowing for active responses.

**Location/design:** Institutional 13F holdings, 2001Q1–2020Q4; demand system with price and aggregate-elasticity instruments based on investor assets and investment universes. Table 2, p.999: strategic response χ=2.97, GMM SE 0.47. Section V.A, pp.1005–1007: pass-through approximately one-third at average active share .68; thus active responses offset about two-thirds.

**Boundary:** The 11% is a structural counterfactual, not the raw observed elasticity change or an estimate applying to every stock/date. χ is a strategic-response coefficient, not the demand elasticity itself. Holdings-based stock-level identification does not establish a universal aggregate-market multiplier or a passive-ownership-to-alpha causal law.

Verified final AER 115(3), 975–1018; DOI 10.1257/aer.20230505. Official: https://www.aeaweb.org/articles?id=10.1257/aer.20230505 ; author full text https://loualiche.com/docs/HHL_AER.pdf

## Shleifer and Vishny (1997)

**Use:** Delegated arbitrage capital can leave after adverse interim returns, forcing arbitrageurs to reduce positions precisely when the underlying pricing gap has widened. Anticipating this can also reduce initial willingness to arbitrage.

**Location/model:** Sections I–II, pp.38–46. Three dates; known terminal fundamental value, pessimistic noise traders, limited funds and performance-sensitive capital. Proposition 3 (p.45): when initially fully invested and withdrawal sensitivity exceeds one, a worsening noise shock forces liquidation; Proposition 4 (p.46) gives amplified price sensitivity in that regime.

**Boundary:** A theoretical mechanism, not a calibrated termination hazard or evidence for a particular annual profit loss. General ex-ante efficiency need not decrease monotonically with performance-sensitive funding; p.45 explicitly discusses possible accelerating convergence after partial recovery.

Verified JF 52(1), 35–55; DOI 10.1111/j.1540-6261.1997.tb03807.x. Author metadata: https://shleifer.scholars.harvard.edu/publications/limits-arbitrage ; publisher https://onlinelibrary.wiley.com/doi/10.1111/j.1540-6261.1997.tb03807.x

## Allen, Morris and Shin (2006)

**Use:** In their rational-expectations model, prices involve iterated cross-investor average expectations. These averages do not generally satisfy a tower property. With risk-averse short-lived traders, dispersed private signals and noisy supply, supply-averaged prices put excess weight on public information relative to average fundamental beliefs before the final trading date.

**Location/model:** Section 2 pp.726–738; equations (6)–(9), pp.729–730; Propositions 1–3 pp.731–732; Appendix A pp.742–743. Investors observe current and past prices; noisy supply prevents full revelation. The geometric naive-average formula is the introductory illustration or a limiting case as risk tolerance approaches zero, not the generic equilibrium.

**Boundary:** This establishes neither a universal beauty-contest coefficient equal to a DCF resale share nor a numerical claim that high duration suppresses private information by 98%. Belief averaging, price learning and risk capacity must be modeled together. The single common-market-belief model is a specialization that removes this mechanism.

Verified RFS 19(3), 719–752; DOI 10.1093/rfs/hhj036. Author/institutional full text https://economics.mit.edu/sites/default/files/publications/morris-beautycontestsanditeratedexpectations.pdf

## Reusable BibTeX

```bibtex
@article{schafhautle2024,
  author = {Schafh{\"a}utle, Sandra G. and Veenman, David},
  title = {Crowdsourced Forecasts and the Market Reaction to Earnings Announcement News},
  journal = {The Accounting Review}, year = {2024},
  volume = {99}, number = {2}, pages = {421--456},
  doi = {10.2308/TAR-2021-0055}
}
@article{haddad2025,
  author = {Haddad, Valentin and Huebner, Paul and Loualiche, Erik},
  title = {How Competitive Is the Stock Market? Theory, Evidence from Portfolios, and Implications for the Rise of Passive Investing},
  journal = {American Economic Review}, year = {2025},
  volume = {115}, number = {3}, pages = {975--1018},
  doi = {10.1257/aer.20230505}
}
@article{shleifer1997,
  author = {Shleifer, Andrei and Vishny, Robert W.},
  title = {The Limits of Arbitrage},
  journal = {The Journal of Finance}, year = {1997},
  volume = {52}, number = {1}, pages = {35--55},
  doi = {10.1111/j.1540-6261.1997.tb03807.x}
}
@article{allen2006,
  author = {Allen, Franklin and Morris, Stephen and Shin, Hyun Song},
  title = {Beauty Contests and Iterated Expectations in Asset Markets},
  journal = {The Review of Financial Studies}, year = {2006},
  volume = {19}, number = {3}, pages = {719--752},
  doi = {10.1093/rfs/hhj036}
}
```
