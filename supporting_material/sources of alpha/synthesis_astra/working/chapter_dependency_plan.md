# Dependency plan for the conceptual alpha chapter

Read the four current section files and the two requested skills (`quant-memo-writer`, `quant-concept-explainer`). This is a read-only assessment of the manuscript; no source or original files altered.

## Main thesis

**An investment advantage becomes alpha only when the entry price, route to realization, and investor's constraints leave an expected return above an appropriate benchmark after costs.**

This is the common argument connecting fundamentals, expectations, flows, crowding, forecasting, and portfolio decisions. They are different links in that argument, not independent return streams.

## Tight body sequence

1. **Start with the claim and the price.** A business outcome is not an investment return. Alpha is forecast excess return relative to a stated benchmark and horizon after costs; a forecast is not evidence of skill. One compact definition suffices, and even it can be prose. Price constrains a range of beliefs, risk compensation, and desired holdings rather than uniquely revealing a consensus EPS estimate.
2. **Explain why an advantage can survive competition.** Better information or interpretation can change the investor's payoff assessment; another holder's constraints can create favorable terms; an intervention can change the payoff itself. Costly research and scarce risk-bearing capacity explain why all useful advantages need not vanish. A rational seller can buy immediacy, so a profitable buyer need not have found an irrational loser. Behavioral and rational frictions are alternatives to assess, not interchangeable proofs of inefficiency.
3. **Specify how and when the advantage pays.** Resale requires a forecast of future buyers' beliefs and capacity. A cash distribution or contractual realization can bypass agreement, subject to the claim surviving. A catalyst may resolve only part of the important uncertainty. Use one compact numerical example here: a $6 terminal advantage produces only $1.50 expected gain before an incompletely revealing event. This explains higher-order beliefs economically before any formal appendix reference.
4. **Make the forecasting consequence explicit.** Published consensus is not the market hurdle. An excellent earnings forecast can recover what prices already know; predicting the result and predicting its price consequence are distinct skills. The information must arrive before entry and remain useful until exit. A forecast system should target achievable returns using the information available at the decision time, not similarity to an unrealizable actual-input score.
5. **Bring the investor into the theory.** Forced exits, borrow, funding, execution and overlap with existing holdings determine what can be earned. Positioning matters because it changes contingent transactions and the path to realization. Flows depend on counterparties and supply; crowded selling into weak capacity can magnify losses. More forecast accuracy can have zero incremental portfolio value inside costs or when redundant. End with the complete investment thesis: what differs from price, why it persists, how it pays, and why this investor can capture it.

These are dependency steps, not mandatory five headings. The passage on flows belongs with the seller's constraints and the buyer's ability to hold; avoid giving it an autonomous “source” slot that invites double counting.

## Essential claims to retain in the main body

- Alpha's benchmark, horizon, costs and subjectivity.
- Business quality versus investment terms; physical cash-flow forecast versus price.
- Published consensus, price-implied scenarios and investors' private beliefs differ.
- A valuation gap alone does not predict its closure or provide a sale price.
- Return can come through cash delivery or payoff improvement, not solely revised expectations.
- Better data may predict already-priced information; evaluate the actual timing of entry.
- Other holders' constraints can create a concession and impede realization; no automatic crowding return sign.
- Risk-bearing, share supply and price responses are endogenous; “flow” is not a free extra return component.
- Funding/execution and incremental portfolio usefulness complete the investment decision.
- Evidence has to discriminate among these mechanisms. Use at most a few compact scholarly citations at the claims they support; do not append a literature parade.

## What belongs exclusively in the appendix

The request for all formalizations is best served by preserving and grouping their mathematics there, while allowing the body to make only the economic claims that those formalizations actually support.

| Existing formalization | Body statement it supports | Appendix treatment |
|---|---|---|
| Total return, benchmark alpha, SDF, decision definition | The object is a timed, investable payoff compared with an explicit alternative. | Define units, information sets and costs once; distinguish definition from equilibrium pricing assumption. |
| Mean–variance demand, weighted beliefs, clearing equation, premium-normalized alpha, one-step decomposition | Beliefs matter through investors able and willing to act; entry price already includes pressure. | Derive all from one model. State model-specific premium is not generic factor alpha. |
| Iterated weighted expectations and terminal case | Short-horizon resale can differ from terminal-payoff valuation. | Keep operator qualifications and supply/risk terms. |
| Quadratic coordination solution | Public information can matter because others respond to it. | Explicitly an action game, not automatically an asset price; no need for its formula in body. |
| Correlated signal combination | A precise signal can be redundant; independent information can be valuable. | Supporting example only. Do not build a second general information theory in body. |
| Research-precision/breadth example | More forecasts are not necessarily more independent opportunities. | Low-priority technical aside; its assumptions are highly specific. Body needs at most one sentence about redundancy/diversification. |
| Probability/conditional-payoff decomposition and Brier identity | Getting the business outcome right and anticipating its price consequence are different skills. | Derivation gives a clean audit of separately recorded forecasts; Brier loss does not become investment objective. |
| Gaussian catalyst and binary capture proposition | A catalyst transmits only the uncertainty it resolves before exit. | Central appendix result. Keep binary proof, assumptions and permit example arithmetic. Avoid duplicating full example in body and appendix. |
| Pre-entry public precision versus post-entry revelation | The same information can eliminate an unowned opportunity or realize an owned one. | Central explanatory result; retain squared-opportunity-versus-profit qualification. |
| Competing funding/realization hazards | The right to wait has economic value; expected payoff depends on actual exit. | Keep independence/constant advantage assumptions; joint stopping-time expectation is general object. |
| Buyback algebra and intervention discussion | Distributions, repurchases and changing business payoffs are distinct realization mechanisms. | Cash subtraction and denominator adjustment prevent double counting; body can state in one sentence. |
| Elastic supply response, impact covariance, liquidation feedback, persistent flows | Impact depends on counterparties, correlated stress, and expected persistence. | Group as implications of conditional demand. Avoid suggesting four empirically separate premia. |
| Transfer identity, feasible correlation bounds, whisper cancellation, ratio interpretation | Accurate KPI prediction need not carry useful return news. | Preserve for auditability; simplest cancellation example carries the economic point. Ratio is a conditional diagnostic, not central theory of alpha. |
| Attainable-correlation projection and representation sufficiency | Evaluate information available at the actual decision time; a KPI-only interface may discard return information. | Keep proof and population/estimation caveat. |
| Conditional nonlinear integration/Jensen issue | A point forecast can be the wrong input to a price-reaction model. | Technical modeling caveat; body does not need another example. |
| Incremental information value, matrix form, cost threshold | Research should improve the feasible portfolio decision, not merely a forecast metric. | Central final formalization; keep fixed-environment and fixed-penalty qualifications. |
| Exact enumeration and seeded simulations | The examples illustrate the model rather than establish market profitability. | Preserve code/results with technical material. Monte Carlo details need not appear in chapter body. |

## Material to remove from the teaching narrative

- Corpus inventory, local draft labels, filenames, authoring process, seven-source overlap, macro/checksum details, source access audit and reviewer history. Keep outside the chapter if needed operationally.
- Internal pooled KPI statistics and missing-notes discussion. They are a particular team's audit, not necessary antecedents to the essential theory. If preserving them, put in clearly marked technical/evidence appendix and do not treat them as general support.
- A full empirical section with coefficients from incompatible designs. Retain only evidence that changes the reader's inference: forecasting a beat need not forecast announcement returns; mechanical demand does not have one universal multiplier. Samples/version detail can sit in appendix.
- “Four experiments” implementation protocol, broad backtesting checklist, LLM contamination aside and lists of every diagnostic. They are downstream research operations, beyond an essential conceptual chapter. A closing paragraph on prospective outcome-and-reaction records is enough.
- Separate descriptions of “novel information,” “research breadth,” “public learning,” and “forecast interface” if they repeat the same contrast between predicting a business quantity and earning a return. Consolidate around the two clocks and the market hurdle.
- Any framing in which alpha must be an unexpected surprise, every counterparty must be wrong, every temporary-looking flow must reverse, or every valuation gap must close.

## Coherence check for the final body

Each paragraph should answer one of four questions: **What is the advantage relative to the price? Why is it available? What makes it pay by the relevant exit? Why can this investor capture it?** A paragraph that answers none is probably appendix material or dispensable. These questions are a diagnostic for writing, not a mandatory checklist in the chapter.

Keep the original insights modest: catalyst resolution, learning before versus after entry, joint funding survival, and decision value sharpen standard mechanisms. They support a coherent theory without being advertised as newly discovered universal laws.
