# Investigation: R15A, gaps, results, test plan

**Third version.** Research only. No price test was run and no result was recalculated. The rules are in [1_LIQUIDITY_SPECIFICATION.md](1_LIQUIDITY_SPECIFICATION.md), the questions in [2_DECISIONS.md](2_DECISIONS.md).

## 1. R15A under your clarified rules

![L1](charts/L1_r15a_under_your_clarified_rules.png)

USDCHF long, 24 December 2026, times UTC.

| Stage | What happened | Result |
|---|---|---|
| **Formation** | Three lows: 04:30 at 0.863615, 06:00 at 0.863625, 07:00 at 0.863625 | Same position visited three times |
| **Establishment** | Between the visits price reached at most 0.864425. After the third it reached 0.865770. The range high was 0.867400 | **No longer-term break** |
| **Return and taking** | Price went below the lows at 14:09 | **After** the entry (13:03) and the stop (13:34) |
| **Setup** | Leg 1 began at the third low itself, 07:00 | Did not follow a taking of these lows |

**Conclusion**

1. **These equal lows did not start the setup.** They were not taken first.
2. **They were probably not an established level yet.** The 20-candle swing, the 50-candle swing, the 4-hour swing and the previous day high all give the same range high, 0.867400. Price stayed 16.3 pips below it.
3. **Only a local break happened:** the small high at 0.864485, closed above in the 07:15 candle. You said a local break is not enough.
4. **So the triple rule does not refuse this trade by itself.** If you see a longer-term range that did break at 07:15, the answer changes: then the lows were established but not taken, and question 4 decides.
5. **The setup stands or falls with another start:** the previous day low, 0.864210. Price closed below it three times, from 01:45 to 02:15. The first candle just passes the source's own test for a strong candle (body 1.04 ATR, 72% of the candle). Whether that is "significant" or "multiple" for you is question 5.
6. **The loss proves nothing** about the rule, in either direction.

**What is reconstructed:** the test log does not name the starting level. The previous day low is the newest important low taken before leg 1. The original PineScript would not accept this start, because it needs a wick that closes back.

**What changed since version 2:** version 2 called it a normal setup under the confirmed rules. That is now conditional, as in point 5. It also said price had moved away from the lows. By your definition it had not, on any longer-term structure in the source.

## 2. Source compared with your intent

| Topic | Your intent | Source today | Status |
|---|---|---|---|
| Not liquidity at once | Must form first | Waits three candles after the second high | Partly there |
| Moving away | Breaks a longer-term range | Three later candles that make no higher high. No break is asked for | **Missing** |
| The parts for that rule | – | Bigger swings and larger-chart structure exist, but are not linked to equal levels | Parts exist |
| Number of visits | At least two with a move away, then the return | Two turning points are enough. Visits are not counted | **Missing** |
| Move away between visits | See question 2 | Not checked | **Missing** |
| Several visits before taking | Allowed, no limit | The level stays open, but passing the average price by any amount uses it up | **Contradiction** |
| Line or zone | Zone | One line at the average price | Open, question 3 |
| Taken by a wick | Yes | Yes | There |
| Taken by a significant close | Yes | Uses the level up, starts nothing | **Contradiction** |
| Taken by multiple closes | Yes | Uses the level up at the first close, starts nothing | **Contradiction** |
| Double high can start a setup | Yes | Not by default. A setting can allow it | **Contradiction** in the default |
| Other levels can start one | Yes | Swings, previous day, week, month, 52 weeks | There |
| Triple levels | Must be taken before the setup that follows | Triples do not exist in the code | **Missing** |
| Taken first, then the setup | Strict | Same for the levels it accepts | There |
| Not an entry place | Yes | Yes | There |
| Nearness does not refuse a trade | Yes | No such filter | There |
| Not a dependable barrier | Yes | Never treats a level as a barrier | There |
| Triple as target | Possible | Can be a target only as an ordinary equal level | **Missing** |
| Choice of target | Distance and probability | Always the nearest between 10R and 20R | **Contradiction** |
| Highs and lows | Both | Mirrored | There |

**About the research copy:** it accepts all three ways of taking a level, but only for the levels that could already start a setup. Its numbers for "significant" and "multiple" were my assumptions. In everything else in this table it has the same gaps as the source.

**Faults that remain from before**

- 52-week levels were missing from every test.
- Each test part had only 30 days of higher-timeframe history.
- The level memory of 150 records forgot open levels: 680 of the 801 signals without a target had one that was forgotten.
- Session opens are used up on their first candle.

**Points inside your answers that needed a reading**

| Point | How I handled it |
|---|---|
| "One valid start, not the only one" and "a triple must be taken" | Both kept. Where they meet is question 4 |
| "Counts when price returns" and "can be a target" | A target must be known earlier. My reading is at the end of the decision document |
| "Triple levels must be taken first" and "nearness does not refuse a trade" | No distance limit was added. If your answer to question 4 is B, you need to say which triples count |

## 3. What earlier results still mean

| Result | Status now |
|---|---|
| 27% and 61% of orders with an equal level nearby | Correct counts under the **source's** definition. Under yours, fewer pairs would be established. How many is unknown, so do not use them for your strategy |
| Whether equal levels attract price | Same limit. It did not test established double or triple levels |
| Target experiments | Valid only for the old signals. They always took the **nearest** level, which is not your rule |
| Entry-refusal results | Withdrawn since version 2 |
| Finished 817-part test: 400 trades at −0.39R, 823 at −0.26R | Valid for the rules it ran. Not a test of your clarified strategy |

**NO-GO for the EA stays.** The clarified strategy has no test result, good or bad.

## 4. Revised test plan, nothing started

**No threshold will be chosen by looking at results.** Each step waits for the one before it.

| Step | What | Market prices? |
|---|---|---|
| 1 | You answer questions 1 to 6. The rules are written out exactly | No |
| 2 | Example drawings for each rule, accepted and refused, for highs and lows. **You approve them** | No |
| 3 | A new research copy with the approved rules and the four old faults repaired. **Needs your separate approval** | No |
| 4 | Rule tests on invented candles, listed below | No |
| 5 | Real chart examples for you to check by eye, chosen without showing results | Yes, no profit figures |
| 6 | Count how often each stage happens | Yes, no profit figures |
| 7 | Write down fixed success limits, then one full run | Yes, already seen |
| 8 | The same rules on prices never used before | Yes, new |

Steps 5 to 8 each need your approval. Only step 8 is a fair test.

**Rule tests for step 4** (each for highs and for lows)

| No. | Situation | Expected |
|---|---|---|
| 1 | Two equal highs, only a local low broken | Not established |
| 2 | Two equal highs, longer-term range broken | Established, if question 2 is answered with A |
| 3 | Price returns and leaves without taking the level | Zone stays open |
| 4 | Several returns, then taken | Counts as taken |
| 5 | Taken by wick, by significant close, by multiple closes | Each counts |
| 6 | One small close beyond, nothing more | As you decide in question 5 |
| 7 | Level taken, no two legs | No setup, no entry |
| 8 | Two legs before the level was taken | Setup does not count from this level |
| 9 | Setup following a triple that was not taken | Does not qualify |
| 10 | Setup from another start, with an untaken triple nearby | As you decide in question 4 |
| 11 | Setup from another valid start, no triple | May qualify |
| 12 | Open equal level just behind the stop, not a triple | Changes nothing |
| 13 | Triple far away, closer valid level | As you decide in question 6. **Must not simply take the nearest** |
| 14 | Range not yet known when the highs form | Must not be used early |

## 5. Evidence

| Topic | Where |
|---|---|
| Your rules | Your two latest messages |
| Turning points and small structure | `pine/liquidity_structure_engine.pine` 84, 874–945, 947–1019 |
| Bigger swings, 20 and 50 candles | 1119, 1121, 1331–1334 |
| Larger-chart structure and its breaks | 210–310, 1203 |
| Equal levels, average price, repeated touch | 1132–1138, 2227–2261 |
| Record memory | 655–683, 1132 |
| Taking a level; what may start a setup | 2664–2773, 3336–3415 |
| Target choice | 1934–1960 |
| Written decisions | `docs/DECISIONS.md` ADR-021, ADR-022, ADR-035, ADR-036 |
| Written tests | `docs/TEST_PLAN.md` L-06 to L-08, L-12 to L-22 |
| Existing setup, entry and target rules | Evidence package, `1_STRATEGY_SPECIFICATION.md`, S3 to S11, E1 to E5, O4 |
| Three ways of taking a level, numbers used | Same file, S3; research copy lines 1255, 1612, 2884–2896 |
| Earlier charts on taking a level | Evidence package, 03A, 03B, R01 |
| R15A in the finished test | Frozen output `USDCHF.15_1.p.1793145600000.1798156800000.json`, setup 50 |
| R15A structure and candles | `research/r15a_struct.py`, `research/r15a_more.py`, `research/r15a_seq.py` |
| Statistics | Version 2 package, `tables/` |

**Earlier versions:** 1 and 2 are unchanged in their own packages. Copies of their documents and charts are in `previous_versions/`.
