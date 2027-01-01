# Strategy specification

The strategy as the user described it, with the status of every rule. Long side; a short is the mirror. This is a specification, not code. **It is not complete:** items marked OPEN are in the [decision register](03_DECISIONS_AND_OPEN_QUESTIONS.md).

Layers, newest wins: liquidity rules from [version 4](evidence/liquidity_investigation_v4/1_LIQUIDITY_SPECIFICATION.md); everything else from the [evidence package](evidence/strategy_evidence_package/1_STRATEGY_SPECIFICATION.md) (rules S1 to O7, with charts and test names).

## 1. In eight steps

1. An important old low exists and is established as liquidity.
2. Price takes it.
3. Leg 1 goes up, a higher low forms, leg 2 goes up.
4. Leg 2 **closes** clearly beyond leg 1, and one leg breaks a significant high.
5. The leg that qualifies supplies the entry zone: an order block or an imbalance.
6. Price leaves the zone and comes back for the first time.
7. The entry timeframe shows the same story in small.
8. Entry, stop behind the structure plus a buffer, partial at 3R, final target at liquidity.

## 2. Words that must not be mixed up

| Word | Meaning |
|---|---|
| **Level formed** | Price turned at a position. Not yet liquidity |
| **Level established** | Repeated visits with a move away, and a longer-term structure was broken. OPEN: which structure (R1) |
| **Level revisited** | Price comes back to the position. Not a sweep |
| **Level swept / taken** | The complete zone was cleared |
| **Setup qualifies** | The two-leg rules hold after a valid taking |
| **Entry trigger** | First return to the entry zone **and** confirmation on the entry timeframe |
| **Target** | Untaken liquidity on the other side, chosen after the entry. Never an entry place |

## 3. Timeframes

| Setup timeframe | Entry timeframe | Status |
|---|---|---|
| 4h | 15m or 30m | USER-CONFIRMED |
| 1h, 30m, 15m | 1m to 5m | USER-CONFIRMED |

- Confirmation on the entry timeframe **is part of the strategy**. Older examples without it are an older version (USER-CONFIRMED).
- Trend filter: a setup against a strong higher-timeframe trend needs that timeframe to show sweep, break, then displacement, and is then a countertrend scalp (source rule, ADR-020, 021, 035).
- For a 4h setup the source's default 4h filter rejects everything. Whether a daily filter should be used is OPEN.

## 4. Liquidity

### Which levels

| Level | Source: may start a setup | Source: may be the final target | User |
|---|---|---|---|
| 20- and 50-candle swings; previous day, week, month; 52 weeks | Yes (ADR-021) | Yes | Accepted |
| Equal highs, equal lows | Off by default (ADR-022) | Yes | **One valid start, not the only one** |
| Triple highs, triple lows | Do not exist in the code | Only as ordinary equal levels | Especially important. Must be taken first. Possible target |
| Session highs and lows | No, context only | Yes | Liquidity. Whether they may start a setup is OPEN |
| Session opens | No; used up on their own first candle | Never | Liquidity. Use is OPEN |
| 4h, daily, weekly swings | No by default | Yes | – |

### How equal levels become liquidity and are taken (version 4)

| Rule | Status |
|---|---|
| Price retests and moves away from the same position at least twice. The number before the sweep is not fixed | USER-CONFIRMED |
| The user's count in D2: "2, 3, 3, while 5 is the sweep". Not four separate sweeps | USER-CONFIRMED, exact words. The reading is OPEN (R2) |
| A break of only the local high or low is not enough. A longer-term structure on the same timeframe must break. No higher-timeframe swing and no day, week or month level may stand in | USER-CONFIRMED |
| Is that structure the 20-candle or the 50-candle swing? Wick or close? | **OPEN (R1). Do not choose** |
| The complete zone must be cleared. A partial penetration is not enough | USER-CONFIRMED |
| Where the outer edge lies; 0.10 ATR as "same position" | OPEN (R3) |
| A wick, a significant close, or multiple closes can take a level | USER-CONFIRMED |
| How strong, and how many closes | OPEN (R5) |
| One little candle beyond is not enough | USER-CONFIRMED |
| A double level should be taken first; then the proper setup develops. Taking it is not an entry signal | USER-CONFIRMED |
| While the **relevant** triple is untaken, a later setup is invalidated, even with its own trigger | USER-CONFIRMED. "Relevant" is OPEN (R4) |
| Being near a level does not refuse a trade. No distance filter, no 1R limit | USER-CONFIRMED. The old rule E6 is SUPERSEDED |

## 5. The grab that starts a setup

An important low is taken in one of these ways (USER-CONFIRMED): a wick beyond it that closes back; one significant close beyond it; several closes beyond it. A retest is allowed, not required. A deeper low later does not cancel it. **A wick is enough at this stage.**

| Test value | Kind |
|---|---|
| Significant = body ≥ 1 × ATR(14) and ≥ 65% of the candle | ASSUMPTION (the source's own strong-candle test) |
| Several = 3 closes in a row | ASSUMPTION |
| One small close that recovers on the next candle: not a grab | ASSUMPTION. OPEN. It was 7% of 30,322 taken levels |

The canonical script accepts **only** the wick form as a start.

## 6. The two-leg setup

| Rule | Status |
|---|---|
| Leg 1, a higher low that holds, leg 2 | USER-CONFIRMED |
| **A wick alone does not satisfy the break in the two-leg setup. A candle must close beyond the high (long) or low (short). No close, no setup.** Symmetric | USER-CONFIRMED |
| The break must be obvious, "probably about 15/25% or more" of the first leg's range | USER-CONFIRMED. 15% used in tests, 25% reported beside it |
| One leg must break a significant high: a documented break of structure, or a close beyond the last high of the down-move before the grab | USER-CONFIRMED |
| The supplying leg shows momentum: a displacement candle or a three-candle gap | Source rule |
| A pullback of 75% or more of the whole first leg, wick to wick, ends leg 1's zone | USER-CONFIRMED |
| Extra legs do not cancel the idea while "price has not gone far" | USER-CONFIRMED. **No numeric limit exists. Do not invent one** |

### Which leg supplies the entry

| Case | Entry from |
|---|---|
| Leg 1 has an imbalance | **Leg 1**, always. Also when the pullback is above 70% and only leg 2 broke the old high |
| Leg 1 has no imbalance, **and** the pullback took more than 70% of leg 1 **or** only leg 2 broke the old high | **Leg 2** |
| Leg 1 has no imbalance and neither of the two holds | Leg 1, if it has a strong candle |
| Pullback of 75% or more and the leg-2 conditions do not hold | No entry |

Status: USER-CONFIRMED ("The first is very very important! Also at least 2 of 3 must be aligned"; only leg 1's zone ends at 75%; leg 1 stays the source when it has an imbalance). The last row follows from two confirmed rules; the user has not separately checked it. Charts: [R16](evidence/strategy_evidence_package/charts/R16_when_leg_2_supplies_the_entry.png), [R17](evidence/strategy_evidence_package/charts/R17_a_pullback_of_75_or_more_ends_leg_1.png), [R18](evidence/strategy_evidence_package/charts/R18_leg_1_has_an_imbalance_only_leg_2_breaks_the_old_high.png), [R19](evidence/strategy_evidence_package/charts/R19_the_same_limits_for_shorts_and_all_16_runs.png).

"Parent order block" and "entry order block" are the same object in the source: the last opposite candle before the supplying leg's first impulse. The **liquidity anchor** is the sweep that came before leg 1. Without one there is no setup; it is mandatory in the source.

## 7. Two lifecycles that must stay separate

| | Entry zone | Breaker block |
|---|---|---|
| Starts | When the supplying leg forms it | At a structural break |
| Boundary break | **Ends** it | **Starts** the wait for a retest; direction flips |
| Return | First return uses it up and starts the entry scan | A retest is labelled. It is not a BOS |
| Afterwards | Plan, or closed with a reason | Continuation BOS, or invalidation or expiry |
| Effect on entries | The only route to an entry | **None.** Labels and alerts only |

The user's breaker lifecycle: boundary break → awaiting retest → retested → continuation BOS, or invalidation or expiry. Invalidation has priority. A retest alone must not be shown as a new BOS.

### Life of the entry zone

| Rule | Status |
|---|---|
| The first return after price left the zone uses it up, **even before the setup is fully confirmed** | USER-CONFIRMED |
| A used zone cannot be revived by a later confirmation | USER-CONFIRMED |
| What exactly counts as "left" | **OPEN. Do not invent a definition.** The test used one closed setup candle fully clear of the zone (ASSUMPTION) |
| A wick through the far side ends it; it expires after 300 candles | Source rule (ADR-041) |
| For a leg-2 entry, the higher low before leg 2 must hold | Source rule (D-30) |
| One setup gives at most one plan | USER-CONFIRMED |

## 8. Entry

| Rule | Status |
|---|---|
| A valid order block **or** an imbalance can give the entry. The order block is preferred | USER-CONFIRMED |
| An imbalance without an order block can qualify | USER-CONFIRMED |
| An imbalance that contains a strong order block is a separate, stronger confluence | USER-CONFIRMED |
| Do not prefer the **beginning** of the imbalance. Prefer its **end** | USER-CONFIRMED |
| A narrow imbalance may be entered at its midpoint | USER-CONFIRMED. "Narrow" ≤ 0.5 × ATR(14) is an ASSUMPTION |
| Entry at the near edge of the block | Used in tests; to confirm |
| The entry timeframe shows a level taken, two legs, momentum and a close beyond its leg 1 | USER-CONFIRMED |

The five tested entry modes: **A** block only, **B** imbalance end only, **C** midpoint of narrow imbalances only, **D** block first, else imbalance (the user's rule), **E** imbalance with a strong block. Their separate results are in [document 7, section 4](07_EXPERIMENT_RESULTS.md).

## 9. Stop

Document two numbers for every trade: the **reference high or low**, and the **buffer**.

| Rule | Status |
|---|---|
| Stop = structural level plus a buffer beyond it | USER-CONFIRMED |
| Forex buffers to examine: 0.5, 1, 1.5, 2, 2.5 and 3 pips, pair by pair | USER-CONFIRMED as a range. **No size is a universal rule** |
| Gold buffers to examine: 1, 5 and 10 pips, after tick size, quote precision and the meaning of a gold pip are settled | USER-CONFIRMED as a range. "1 pip = $0.10" was the test's ASSUMPTION; the feed quoted to $0.001 |
| No hidden maximum stop | USER-CONFIRMED |
| Reference: far edge of the block; the protected low for a leg-2 entry; the extreme of the gap's first candle without a block | Used in tests; to confirm |
| No plan after the stop level has already traded | USER-CONFIRMED |
| Fixed, by eye, or a describable rule | OPEN (topic 10) |

The canonical script uses no buffer and refuses stops above 8 pips (8 ticks outside Forex) or 2 × ATR.

## 10. Target and trade management

| Rule | Status |
|---|---|
| Take partial profit when price reaches 1:3 (3R) | USER-CONFIRMED in words. Its letter in chart D6 does not match; see [D6](03_DECISIONS_AND_OPEN_QUESTIONS.md#r6-targets) |
| How much to close at 3R | OPEN (R6). **No document or source gives a size. "Half" was only a test ASSUMPTION** |
| Final target is liquidity, chosen by how strong it is. Not automatically the nearest. Equal highs are a target, not always the final one | USER-CONFIRMED |
| What makes liquidity strong; one target or stages; a target below 10R; choosing among several | OPEN (R6) |
| Source: nearest untaken opposite level from 10R to 20R, else no plan (ADR-036). Scalps: any level beyond 3R (ADR-035) | VERIFIED IN CANONICAL SOURCE. Conflicts with the user's rule |
| Order type, order life, break-even, trailing, position size, daily limits, weekend holding | Not defined. OPEN |

## 11. Where the codes differ from this specification

| Rule | Canonical script | Research copy of the 817-part test |
|---|---|---|
| Any entry at all | None: defects at 1623 and 3558–3575 | Repaired |
| Grab by significant close or several closes | No: the level is used up, 2677–2690, 2756–2761 | Yes, with assumed numbers (lines 2884–2896 of the copy) |
| Close needed for the two-leg break | No: a wick is accepted by default | Yes, 15% |
| 75% and leg-2 conditions | No | Yes |
| Zone used up by first return after leaving | Wrongly used up at once, 3562 | Yes, with the assumed definition of leaving |
| Entry from an imbalance | Only as a gap on the entry timeframe | Yes |
| Stop buffer | None | Yes |
| **Structural break before equal levels count** | No: three later candles are enough, 2227–2261. The swings exist at 1119, 1121, 1331–1334 but are not linked | **No** |
| **Visit counting** | No: two turning points | **No** |
| **Whole-zone clearance** | No: one average line, 2246; any amount beyond uses it up, 2664–2773 | **No** |
| **Triple levels and the untaken-triple rule** | No | **No** |
| **Target by strength, below 10R, partial size** | No: nearest from 10R to 20R, 1934–1960; 3R mark only | **No**. Half at 3R was assumed |
| Double level may start a setup | Off by default, 2514–2558, 2696–2726 | Off |
| Session opens usable | No, 2572–2648 | No |

**So no version 4 liquidity rule has ever been run on prices.**
