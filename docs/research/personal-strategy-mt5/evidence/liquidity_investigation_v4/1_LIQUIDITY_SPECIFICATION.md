# Liquidity specification, version 4

With your six answers from the decision guide. A description of your intended strategy. Not code, and not tested on prices.

**RULE** = confirmed by you. **FOLLOWS** = follows from your rules. **OPEN** = not settled, see [2_DECISION_REGISTER.md](2_DECISION_REGISTER.md), items R1 to R6.

## 1. The order of events

| Step | Stage | Must be true | If not |
|---|---|---|---|
| 1 | Initial occurrence | Price turns at a position | Nothing |
| 2 | Further visits | Price comes back to the same position and leaves again | Still one turning point |
| 3 | Establishment | The 50-candle swing structure on the same chart is broken | Not yet liquidity |
| 4 | Taking (sweep) | The **complete** zone is cleared | A visit, not a sweep |
| 5 | Setup | Two legs, clear break and the other setup rules, **after** the taking | No setup |
| 6 | Triple check | No **relevant** triple is still untaken | **Setup invalidated** |
| 7 | Entry | First return to the entry zone, confirmed on the entry timeframe | No entry |
| 8 | Partial exit | Price reaches 3R | – |
| 9 | Final target | Chosen by strength of liquidity, not automatically the nearest | – |

Step 6 must hold when the setup qualifies. Whether it is checked again at the entry is OPEN R4.

## 2. Formation and visits

![D2](charts/D2_how_are_the_visits_counted.png)

| No. | Rule | Status |
|---|---|---|
| F1 | Equal highs or lows form when price has retested and moved away from the same position at least twice | RULE |
| F2 | Your count for D2: **"2, 3, 3, while 5 is the sweep"** | RULE, in your words |
| F3 | The visits are **not** four separate sweeps. There is one sweep, event 5 | RULE |
| F4 | The number of visits before the sweep is not fixed | RULE |

**How I read F2, please check (R2)**

| Event in D2 | Term | Your number | My reading |
|---|---|---|---|
| 1 | Initial occurrence | – | One turning point |
| 2 | First retest | 2 | Double low |
| 3 | Second retest | 3 | Triple low |
| 4 | Third retest | 3 | Still the triple low, no new kind of level |
| 5 | **Sweep** | sweep | The level is taken |

Between two visits there is a **departure**: price leaves the position. A departure is not the same as establishment, which also needs the structural break in part 3.

## 3. Establishment

![D1](charts/D1_which_range_must_break.png)

| No. | Rule | Status |
|---|---|---|
| B1 | The reference is the **50-candle swing structure on the same timeframe** | RULE |
| B2 | For equal highs the 50-candle low must break. For equal lows, the 50-candle high | FOLLOWS |
| B3 | No higher-timeframe swing and no previous day, week or month level may stand in for it | RULE |
| B4 | A break of only the local high or low is not enough | RULE |
| B5 | You also chose "point A". In D1, point a is the **20-candle** low. I follow your written rule, 50 candles | OPEN R1 |
| B6 | Wick or close through the structure | OPEN R1 |

A 50-candle swing is known only 50 candles later. A level may not use one that is not known yet.

## 4. The zone and clearing it

![D3](charts/D3_line_zone_or_average.png)

| No. | Rule | Status |
|---|---|---|
| Z1 | The **whole** equal-high or equal-low zone must be cleared | RULE |
| Z2 | Going only part of the way into the zone does not take it | RULE |
| Z3 | Highs are cleared above the upper edge, lows below the lower edge | FOLLOWS |
| Z4 | The average line in the source cannot be the test, because it lies inside the zone | FOLLOWS |
| Z5 | Where exactly the outer edge lies | OPEN R3 |

**How the edge could be drawn, using D3 and your count in D2**

You count the 20:45 candle as a visit, not a sweep. That tests each way of drawing the edge:

| Way to draw the outer edge | 20:45 candle | 23:00 candle | 23:30 candle | Fits your count? |
|---|---|---|---|---|
| Average line (source) | Taken | Taken | Taken | **No** |
| Furthest candle body | Taken | Taken | Taken | **No** |
| Furthest wick so far, passed by any amount | Taken, by 0.05 pips | Visit | Taken | **No**, by a hair |
| Furthest wick, and prices still count as "the same position" within the source's own equal-price limit | Visit | Visit | **Taken** | **Yes** |

The last way needs no new number. It uses the limit the source already has for calling two prices equal: 0.10 ATR, here 0.55 to 0.75 pips. **It is a candidate, not your rule.** You have not confirmed 0.10 ATR.

## 5. Ways of taking the level

![D5](charts/D5_when_has_the_level_been_taken.png)

| No. | Rule | Status |
|---|---|---|
| T1 | A wick beyond the level that returns can qualify | RULE |
| T2 | A significant close beyond can qualify | RULE |
| T3 | Multiple closes beyond can qualify | RULE |
| T4 | Panels A, B and C of D5 all qualify | RULE |
| T5 | For an equal-level zone, "beyond" means beyond the **whole** zone, for all three ways | FOLLOWS from Z1 |
| T6 | After which candle B and C are complete | OPEN R5 |

**What D5 settles:** a strong close followed by two more closes is enough. Four small closes in a row are enough. **What it does not settle:** whether fewer would do.

## 6. Setup, and the untaken triple

![D4](charts/D4_which_setups_must_wait_for_a_triple.png)

| No. | Rule | Status |
|---|---|---|
| Q1 | The starting liquidity must be taken before the setup | RULE |
| Q2 | A double level is one valid start, not the only one | RULE |
| Q3 | While a **relevant** triple is untaken, the setup is **invalidated**. The reason is excessive risk | RULE |
| Q4 | Q3 also applies when the setup started from another valid level, as in D4 panel B | RULE |
| Q5 | An untaken triple is not an entry signal. A taken triple is not one either | RULE |
| Q6 | After the triple is taken, a **new** setup must develop. The earlier one does not come back | FOLLOWS from Q1 |
| Q7 | Being near any **other** level does not refuse a setup. The old refusal rule E6 stays withdrawn | RULE |
| Q8 | A triple on the target side is a possible target. It does not invalidate the setup | FOLLOWS |
| Q9 | A triple must be established before it can invalidate anything | FOLLOWS from B1 |
| Q10 | What makes a triple "relevant" | OPEN R4 |

**Four separate things**

| | Question | Result |
|---|---|---|
| **Triple taken** | Was the whole zone cleared? | Liquidity is gone. No signal by itself |
| **Setup qualified** | Did the setup rules follow a valid start? | A setup exists |
| **Entry confirmed** | Did price return and confirm? | A trade may start |
| **Invalidated** | Is a relevant triple still untaken? | No trade, even if the rest is perfect |

**With an independent trigger**

| Start of the setup | Relevant triple on the same side | Result |
|---|---|---|
| The triple itself, taken | – | May qualify |
| Another level, such as a previous day low | None, or already taken before the setup | May qualify |
| Another level | Untaken | **Invalidated** |
| Another level | Three visits, but not established | The triple rule does not apply |
| Another level | Only a double, untaken | Not invalidated by this rule |

## 7. Entry

Unchanged. Equal and triple levels are not entry places. Rules S11 and E1 to E5 apply.

## 8. Partial exit and target

![D6](charts/D6_which_target_would_you_choose.png)

| No. | Rule | Status |
|---|---|---|
| G1 | Take **partial profit when price reaches 3R** | RULE |
| G2 | Equal highs are a liquidity target | RULE |
| G3 | The other levels on the way are possible targets, depending on **how strong the liquidity is** | RULE |
| G4 | The nearest level is not chosen automatically | RULE |
| G5 | B is not always the final target | RULE |
| G6 | The partial exit and the final target are two separate decisions | RULE |
| G7 | Size of the partial, what "strong" means, the 10R lower limit, one or several exits | OPEN R6 |

**Letters in D6:** you wrote A for the partial at 3R and B for equal highs. In the printed chart, 3R is the green line **without** a letter at 0.866570. A is at 2.0R and is the pair the source calls equal highs. B, 0.867400, is at 4.2R and is called previous day high and swing high. By eye there are similar highs near B: 0.867330 on 22 December and 0.867490 on 21 December. I follow your **words**, not the letters, so the rules above do not depend on this.

## 9. Highs and lows

Every rule applies to both sides. Taking highs prepares a short, taking lows a long. The direction comes from the source.
