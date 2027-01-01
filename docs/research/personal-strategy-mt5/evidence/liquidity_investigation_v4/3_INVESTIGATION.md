# Investigation, version 4: R15A, code comparison, test plan

No price test was run. The rules are in [1_LIQUIDITY_SPECIFICATION.md](1_LIQUIDITY_SPECIFICATION.md), the open points in [2_DECISION_REGISTER.md](2_DECISION_REGISTER.md).

## 1. R15A under your new answers

![L1](charts/L1_r15a_under_version_4.png)

| Point | Version 3 | Version 4 |
|---|---|---|
| **Previous day low as start** | Depended on "significant" and "multiple" | **Counts as taken.** It is panel B of D5, and you accepted it. The first candle was strong and passed the source's test (1.04 ATR, 72%) |
| **Link from that low to the setup** | Reconstructed | **Still reconstructed, not logged** |
| **Equal lows** | Probably not established | **Not established.** The 50-candle high, 0.867400, was not broken |
| **Untaken triple rule** | Open | **Does not apply**, because the level was not established |

**Result:** nothing in the version 4 rules invalidates this setup. The equal lows are not a refusal reason. This holds for the 20-candle and the 50-candle reading, because both give the same high here.

**What could change it:** if you say that a triple counts as relevant even before it is established, R15A would be invalidated. That would be a new rule. It is not assumed.

**Target:** the source chose 11.0R, the nearest level from 10R up. Under your rules the choice depends on strength, so the "right" target is not known (R6). The loss proves nothing about any rule.

## 2. Your rules compared with the two codes

| Rule | Original PineScript | Research copy | Status |
|---|---|---|---|
| Count visits | Two turning points, then no counting | Same | **Missing** |
| 50-candle structure must break | 50-candle swings exist, but only as liquidity levels. No link to equal levels | Same | **Missing**, the part exists |
| Same timeframe only | No such rule needed today | Same | – |
| Whole zone must be cleared | One average line. Any amount beyond uses it up | Same | **Contradiction** |
| Wick can qualify | Yes | Yes | There |
| Significant close can qualify | No. Uses the level up, starts nothing | Yes, for levels that may start a setup. Numbers are mine | Source: **contradiction** |
| Multiple closes can qualify | No | Yes, after three in a row. Number is mine | Source: **contradiction** |
| Double level can start a setup | Off by default | Off | **Contradiction** in the default |
| Triple exists | No | No | **Missing** |
| Untaken relevant triple invalidates | No | No | **Missing** |
| New setup needed after the taking | Yes, the taking must come before leg 1 | Same | There |
| Nearness to other levels does not refuse | No such filter | No such filter | There |
| Partial at 3R | Draws a 3R level. **Gives no size** | The test closed half. **That was a test assumption** | Size open |
| Target by strength | Always the nearest, 10R to 20R | Same | **Contradiction** |
| Targets on the way, below 10R | Not allowed | Not allowed in the main test | **Contradiction**, see R6 |
| Highs and lows | Mirrored | Mirrored | There |

**Faults that remain:** missing 52-week levels, 30 days of higher-timeframe history per test part, memory of 150 records, session opens used up on their first candle.

**Correction to the decision guide:** it said that half closes at 3R "today", as if the source did so. The source only marks 3R (ADR-036). Half was the test's assumption. The guide itself stays unchanged.

## 3. Where your answers meet

| Meeting point | Finding | Handled as |
|---|---|---|
| Answer 1, letter and text | Point a is the 20-candle low. The text says 50 | Text followed, R1 |
| Answer 1 and answer 2 | With 50 candles, D2 is never established. With 20 it is | R1 |
| Answer 2 and answer 3 | The 20:45 candle is a visit, but passes the furthest wick by 0.05 pips | R3 |
| Answer 4 and "nearness does not refuse" | Both stay. The new rule is only for relevant triples and is about order and risk, not distance | Q3, Q7 |
| Answer 4 and triples as targets | A triple on the target side must stay untaken to be a target. So only the stop side can invalidate | Q8 |
| Answer 6, letters and words | A is not 3R in the chart. B is not called equal highs by the source | Words followed |
| Answer 6 and the 10R limit | B lies at 4.2R | R6 |

## 4. What earlier results still mean

- **Finished 817-part test:** valid for the rules it ran. It did not contain your structural break, zone, triple or target rules.
- **27% and 61%, target experiments, attraction check:** descriptions under the source's definitions. Not evidence for version 4.
- **NO-GO for the EA stays.** Version 4 has no test result, good or bad.

## 5. Test plan in order, nothing started

No limit is chosen by looking at results. Each step waits for the one before it.

| Step | What | Uses market prices? | Your approval |
|---|---|---|---|
| 1 | You answer R1 to R6. The five smaller topics that affect a test are fixed too: age, memory, clock, stop buffer, session levels | No | Answers |
| 2 | Exact rules in writing, with accept and refuse drawings for both sides | No | Yes |
| 3 | New research copy with these rules and the four faults repaired. The original stays unchanged | No | Yes, separately |
| 4 | Rule tests on invented candles, list below | No | – |
| 5 | Replay the shown examples D1, D2, D3, D5 and R15A. The code must give your answers | Those examples only | Yes |
| 6 | New chart examples for you to judge by eye, without results | Yes, no profit figures | Yes |
| 7 | Count how often each step happens and how many setups the triple rule removes | Yes, no profit figures | Yes |
| 8 | Fix the success limits in writing. Then one full run | Yes, already seen | Yes |
| 9 | One run on prices never used before | Yes, new | Yes |

**Rule tests for step 4**, each for highs and lows

| No. | Situation | Expected |
|---|---|---|
| 1 | One turning point | No level |
| 2 | Retests, only a local break | Not established |
| 3 | Retests, 50-candle structure broken | Established |
| 4 | Only a 4-hour or previous-day level broken | Not established |
| 5 | 50-candle swing not known yet | Must not be used |
| 6 | Structure was already broken before the first visit, as in D2 | As decided in R1 |
| 7 | Four visits, then one sweep | One level, **one** sweep |
| 8 | Price goes part of the way into the zone | Not taken |
| 9 | Tiny pass beyond the edge | As decided in R3 |
| 10 | Whole zone cleared by a wick, a strong close, or several closes | Taken, all three |
| 11 | Closes beyond the average, but inside the zone | Not taken |
| 12 | Fewer closes than in D5 | As decided in R5 |
| 13 | Zone cleared, no setup follows | No entry |
| 14 | Setup from another level, relevant triple untaken | **Invalidated** |
| 15 | The same, triple taken before the setup | May qualify |
| 16 | Triple taken after an invalidated setup | Old setup stays dead. A new one is needed |
| 17 | Three visits, not established | Triple rule does not apply |
| 18 | Untaken double near the stop | Changes nothing |
| 19 | Untaken triple on the target side | Possible target, does not invalidate |
| 20 | Old or far triple | As decided in R4 |
| 21 | Price reaches 3R | Partial exit. Size as in R6 |
| 22 | Near weak level and farther strong level | Must **not** take the nearest automatically |

## 6. What changed from version 3

| Area | Change |
|---|---|
| Structural break | From five possible ranges to the 50-candle swing on the same chart |
| Counting | Your D2 count recorded. One sweep only |
| Clearing | Whole zone, not a line |
| Triple rule | An untaken relevant triple invalidates **every** setup on that side, also one with its own trigger |
| Taking | D5 panels A, B and C confirmed |
| Target | Partial at 3R confirmed. Final target by strength |
| R15A | Start now confirmed as taken. Not invalidated by the equal lows |
| Corrected | Size of the partial exit is not in the source |
| Test plan | Step 5 added, 22 rule tests instead of 14 |

## 7. Evidence

| Topic | Where |
|---|---|
| 50-candle and 20-candle swings | `pine/liquidity_structure_engine.pine` 1119, 1121, 1331–1334 |
| Small structure and breaks | 84, 874–945 |
| Equal levels, average, equal-price limit | 1133–1138, 2227–2261 (average: 2246) |
| Taking a level | 2664–2773 |
| What may start a setup, and the order | 2696–2726, 3336–3415 |
| Strong-candle settings | 1163–1164 |
| 3R level and target choice | 1199–1200, 1934–1960; `docs/DECISIONS.md` ADR-035, ADR-036 |
| Level memory | 1132, 655–683 |
| Three ways of taking, research copy | Lines 1255, 1612, 2884–2896 |
| Your answers | Charts D1 to D6 and your message |
| D1 and D2 break times, D3 limits, highs near B | `scripts/v4_facts.py`, `scripts/dg_breaks.py`, `scripts/dg_check.py` |
| R15A candles and structure | `scripts/r15a_struct.py`, `scripts/r15a_more.py`; frozen output `USDCHF.15_1.p.1793145600000.1798156800000.json`, setup 50 |

"The source calls it taken" in D3 is a replay of its rule on these candles, not a TradingView recording.
