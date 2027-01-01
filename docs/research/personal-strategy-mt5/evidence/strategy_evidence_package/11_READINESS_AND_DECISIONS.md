# Readiness and decisions

## Recommendation

**The evidence does not justify starting the MT5 EA.** The rules are clear enough to test, and the tests are sound. But on new data the tested rules lost money and picked entries no better than chance. An EA would carry out a losing plan faster. Passing rule tests is not evidence of profit.

## Seven separate conclusions

| Area | Conclusion | Evidence |
|---|---|---|
| **1. Strategy-rule correctness** | **Good, with open points.** The research copy follows every rule you had confirmed before the run. **Your later rule E6, no entry against equal lows, is not in it.** 307 runs, 559 checks, 0 failed; 24 wrong copies all caught. Five cases about taking the low, and several numbers, are my assumptions | `4_TEST_EVIDENCE.md`, `8_DEFINITIONS_AND_STATES.md`, `9_TRACEABILITY_MATRIX.md` |
| **2. Historical performance and confidence** | **Negative on Forex.** −0.39R a trade with your targets (−0.58 to −0.19; 400 trades) and −0.26R at 3R (−0.36 to −0.14; 823 trades). +3R was reached as often as at random. **Inconclusive on gold** (34 and 73 trades). No session, buffer, entry mode or timeframe has a range above zero | `5_RESULTS_AND_RECOMMENDATION.md`, `10_SESSIONS_AND_TIMING.md` |
| **3. Data and execution model** | **Good enough for this conclusion.** Recorded bid and ask, all 817 parts reconciled, gaps shown. Weak points: real slippage, financing, missed fills at the touch, 2026 without May to July. They would more likely make the result worse than better | `12_RECONCILIATION_REPORT.md`, `5` §9 |
| **4. PineScript parity** | **Your source does not match your rules today.** The research copy does. The research copy was run in an offline Pine runtime, **not in TradingView**. An optional patch exists as a separate proposal and is not applied | `2_COVERAGE_MATRIX.md`, `proposal/PATCH_PROPOSAL.md` |
| **5. MT5 specification** | **Complete as a document, except for your decisions.** States, formulas, broker limits, errors, restart, several symbols and tests are described. Nothing was tried on a terminal | `7_MT5_EA_PREPARATION.md` |
| **6. Unresolved decisions** | Listed below | `3_OPEN_QUESTIONS.md` |
| **7. EA implementation readiness** | **Not ready.** Area 2 fails. Area 6 is open | This page |

## What kind of statement is it?

| Kind | Where |
|---|---|
| Confirmed strategy rules | Marked **YOU** in `1`, `8` and `9` |
| Unresolved user decisions | Below and `3` |
| Research assumptions | Marked **ASSUMED** in `7` and `8`; list in `3` |
| Backtest findings | `5` and Part B of `10` only |
| Execution-model limits | `5` §9, `12` §7 |
| MT5 requirements | `7`; my suggestions there are marked **PROPOSED** |

## Decisions only you can make

**First: do you want to go on at all, given this result?** The rest matters only if yes.

About the strategy:

| # | Decision | Used in the tests |
|---|---|---|
| 0 | Equal lows: how near below the stop refuses a long? Do daily levels and session opens refuse too? May a pool nearer than 10R be the target? | Rule missing |
| 1 | One small close below the low, and the next candle closes back above: a grab or not? It happens at 7% of broken levels | Not a grab |
| 2 | How big is a "significant" candle, and how many closes are "plenty"? | 1 × ATR(14) and 65% body; 3 closes |
| 3 | A clear break of leg 1: 15% or 25%? | 15% |
| 4 | Leg 1 has an imbalance and the pullback reaches 75%: no entry at all? | No entry |
| 5 | How narrow is a "narrow" imbalance? | Half of ATR(14) |
| 6 | Which hours do you trade? Did you mean 00:00–09:00 UTC, not Tokyo, for Asia? | No hours blocked |
| 7 | The trend filter for 4h setups | Daily |

Only needed if an EA is ever built:

| # | Decision | Used in the tests |
|---|---|---|
| 8 | Order type and lifetime | Limit order, 24 hours |
| 9 | Share closed at 3R; what happens to the rest | Half; fixed stop |
| 10 | Stop buffer per market. One gold pip = $0.10? | 1 pip Forex; 5 pips = $0.50 gold |
| 11 | Shorts: leave the stop at structure + buffer, or add the spread as a visible extra? | Left as it is |
| 12 | Risk per trade, and limits per day, currency and account | None |
| 13 | Holding over the weekend | Held |
| 14 | When the trading day starts | 00:00 UTC |

No decision is hidden in the code: each of these is either an input or a listed assumption.

## Not requested here

I am **not** asking for approval of EA work. The optional patch to your Pine Script is a separate matter. It would make the script follow your rules; it would not make them profitable.
