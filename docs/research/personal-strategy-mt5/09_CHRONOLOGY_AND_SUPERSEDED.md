# Chronology and superseded conclusions

All research took place on 31 December 2026 and 1 January 2027 (UTC), on baseline commit `601bf8b`.

## Order of events

| # | Milestone | Kind | Outcome | Where |
|---|---|---|---|---|
| 0 | Script developed, November to 7 December 2026 | Canonical source | Indicator with entry plans that never appear | [document 1](01_SOURCE_AND_BASELINE.md) |
| 1 | **First study**: source review, repaired variants A and B, EURUSD, GBPUSD, USDJPY 2021–2025 | Repaired copies on historical data | **NO-GO.** Entries no better than random. REPORTED BY PRIOR RESEARCH | [recovered reports](evidence/first_study_recovered/README.md) |
| 2 | Intent check of the records | Reading, 75 synthetic checks | First return uses the block up; breaker is separate | [recovered report 03](evidence/first_study_recovered/03_STRATEGY_INTENT_RECONCILIATION.md) |
| 3 | **Strategy atlas**: 37 charts, 50 drawn scenarios, the user's own trade screenshots | Synthetic illustrations, source behaviour | 18 questions, 11 defects, first patch (not applied) | [atlas](evidence/strategy_atlas/1_STRATEGY_AND_CHART_INDEX.md) |
| 4 | The user corrects and confirms the rules in several rounds | USER-CONFIRMED | Close needed for the two-leg break; zone used once; block or imbalance; buffers; 70% and 75%; leg-2 conditions; ways of taking a low | [document 3](03_DECISIONS_AND_OPEN_QUESTIONS.md) |
| 5 | New research copy and rule tests. Market runs under earlier rule wordings were discarded without looking at profit | SYNTHETIC TEST ONLY | 559 checks pass, 24 wrong copies caught | [test evidence](evidence/strategy_evidence_package/4_TEST_EVIDENCE.md) |
| 6 | **817-part experiment**, frozen 17:10 UTC | HISTORICAL DATA TEST | **Forex negative, gold inconclusive. NO-GO stays** | [6](06_EXPERIMENT_METHODOLOGY.md), [7](07_EXPERIMENT_RESULTS.md) |
| 7 | The user explains equal lows (chart R15A) | Rule given after the results | Look-back counts only | [results, section 12](07_EXPERIMENT_RESULTS.md) |
| 8 | Liquidity V1, V2, V3, decision guide | RETROSPECTIVE ANALYSIS and reading | E6 withdrawn; six questions | [document 4](04_LIQUIDITY_V1_TO_V4.md) |
| 9 | **Liquidity V4**, 21:07 UTC | Specification | Six answers, R1 to R6 left | [V4](evidence/liquidity_investigation_v4/2_DECISION_REGISTER.md) |
| 10 | This archive, 1 January 2027 | Documentation | GitHub and Notion | – |

## The first study in short

REPORTED BY PRIOR RESEARCH; other rules, so do not compare averages one for one.

| | Variant A (only returns after confirmation count) | Variant B (first return after leaving counts) |
|---|---|---|
| +3R before the stop, 15m | 23% of 766 (random 24%) | 25% of 429 (random 24%) |
| Default settings | 69 trades, +0.26R (−0.43 to +1.01) | 48 trades, +0.20R (−0.58 to +1.09) |
| Default, plans with a broken stop removed (RETROSPECTIVE filter) | 15 trades, −16.2R in total | 12 trades, −12.2R in total |
| Loosest settings | 594 trades, −0.07R (−0.23 to +0.10) | 353 trades, +0.01R (−0.21 to +0.24) |

The small default profit came from plans whose stop had already been hit (defect 2).

## Superseded: do not repeat as current

| Statement | Where it may still be read | Now |
|---|---|---|
| "No entry against untouched equal lows" (E6), with 1R or any other distance | Evidence package, V1 | SUPERSEDED. Nearness does not refuse a trade |
| "R15A is refused by the liquidity rule" | Evidence package, chart title, V1 | SUPERSEDED. Nothing in V4 invalidates it |
| "R15A's start is conditional on what significant means" | V3 | SUPERSEDED. Its taking is panel B of D5, accepted |
| "The research copy follows every rule confirmed before the run" | Evidence package, document 11 | WRONG. 52-week levels were missing; level memory and history were cut; session opens were unusable |
| "Half is closed at 3R" as the user's rule or the source's behaviour | Several | Only a test ASSUMPTION |
| "An untaken triple may not matter for an independent setup" | V3, as an open question | Settled: a relevant one invalidates it |
| "50 candles is the rule" | V4, B1 | OPEN DECISION R1 |
| "Body ≥ 1 ATR", "three closes", "0.10 ATR" as rules | Several | ASSUMPTIONS or candidates |
| First study: PR #10 does not describe the `na` defect | – | WRONG, corrected there. It is ADR-043 |
| "37,393 comparisons, 0 differences" | Older messages | INVALID (C4) |
| Atlas: a wick can complete the two-leg break; maximum stop of 8 pips | Atlas, as source behaviour | True of the canonical source, **not** of the user's strategy |

## Failed or abandoned approaches, kept on record

- Refusing trades near equal levels: every distance tried lost money, and the user does not want the rule.
- Nearer targets and targets at equal levels: all averages negative.
- Larger buffers: lost less at 3R, never reached zero.
- Entry modes, timeframe pairs, session windows: none had a range above zero.
- The "two of three" reading, in which leg 2 could replace a leg 1 with an imbalance: withdrawn by the user, never run on market data.
