# Liquidity investigation, corrected

**Second version, after your clarification.** Research only. No new price test was run. All figures come from the earlier calculation; only their meaning was reviewed.

**Labels used here**

| Label | Meaning |
|---|---|
| **CONFIRMED** | A rule you had confirmed before |
| **CLARIFIED** | Your new clarification |
| **SOURCE** | What the PineScript does |
| **MISSING** | Absent or wrong in the source or in the test |
| **OBSERVED** | A measurement. Not a rule |
| **OPEN** | Needs your decision, numbered as in [1_DECISIONS.md](1_DECISIONS.md) |

## Main corrections

1. **The entry-refusal idea is withdrawn.** I turned "trades should not be entered against those places" into an automatic filter. You have now said that nearness does not make a valid setup invalid.
2. **R15A was not invalid because of the equal lows.** Under the confirmed rules it was a normal setup, started by the previous day low. It did not follow your preferred order, where the equal lows are taken first.
3. **The 27% and 61% only describe where levels lie.** They do not count wrong trades.
4. **The finished test never tested your preferred sequence.** In it, taking equal highs or lows alone could not start a setup.
5. **The code has no triple highs or lows at all.** It can even treat a third touch as taking the level.

## 1. Liquidity in your strategy

![S1](charts/S1_from_double_high_to_entry_separate_events.png)

Five separate things:

| Stage | Rule | Label |
|---|---|---|
| **Level formation** | Two highs at about the same price, **and** price has moved away. Before that it is not liquidity | CLARIFIED; "moved away" and "equal" are OPEN 1, 2 |
| **Taking the level** | Price later goes beyond it. By itself this is no entry signal and does not make a setup valid | CLARIFIED; how it is taken is OPEN 5 |
| **Setup** | Two legs with a clear break, a break of the last significant high or low, and momentum | CONFIRMED, rules S4 to S7 |
| **Entry** | First return to the order block or imbalance, confirmed on the entry timeframe. Never "at the equal high" | CONFIRMED, rules S8 to S11, E1 to E5 |
| **Target** | Half at 3R, the rest at untouched liquidity 10R to 20R away. Triple highs and lows are especially important candidates | CONFIRMED and CLARIFIED; ranking is OPEN 6 |

**What follows after the level is taken (short; a long is the mirror)**

1. Leg 1 goes down. A lower high forms. Leg 2 goes down (S4).
2. Leg 2 closes clearly below leg 1, by at least 15% of leg 1 in the tests (S5).
3. One of the legs closes below the last low before the grab (S6).
4. The leg that gives the entry shows momentum (S7).
5. Price returns to the zone for the first time, and the entry timeframe shows the same story in small (E1, E5).

If any of these is missing, a taken double high leads to nothing.

## 2. How the source handles equal highs and lows

| Question | Answer from the source | Lines |
|---|---|---|
| What forms one? | Two turning points of the same side. A turning high is a candle higher than the three before it and not beaten by the three after it. The two prices may differ by 0.10 ATR and lie at most 500 candles apart | 874–875, 2227–2243 |
| What shows that price moved away? | Only those three later candles. **No distance, no break, and no turn between the two highs is required** | same |
| When does it exist? | When the third candle after the second high has closed. Never earlier | 2227–2261 |
| What price? | The average of the two | 2246 |
| How is it kept? | As one record, "Context only", until price trades beyond it or 150 newer records push it out | 1132–1134, 655–683 |
| A third touch? | Ignored while the level is still open. The code does not count touches | 2250–2258 |
| Same for highs and lows? | **Yes.** Same code, mirrored | 2227–2261, 2664–2773 |
| What if price takes it? | A wick that closes back: the level is used up and a sweep zone is drawn. A close or hold beyond: used up, no sweep zone | 2664–2773 |
| Can that start a setup? | Not by default. Only if you switch equal levels to "Intermediate" or "Long-term". Then equal highs lead to shorts and equal lows to longs | 1134, 2698; ADR-022; L-15, L-18 |
| Can the level return? | Yes, as a new record after new turning points | L-14 |

**Compared with your clarification**

| Your clarification | Source | Label |
|---|---|---|
| Not liquidity before it has formed | Fits. It waits three candles | SOURCE |
| Price must have moved away | Only weakly covered. In R15A the code saw no turning high between the lows at 06:00 and 07:00 | OPEN 1 |
| Not an entry place | Fits. No entry is taken at an equal level | SOURCE |
| Double high taken first, then the setup | **Does not fit by default.** It only works when the same move also takes an important level | MISSING; OPEN 4 |
| Triple highs and lows matter most as targets | **Not there** | MISSING; OPEN 3, 6 |

**A weak point:** the average price lies between the two highs. A third high at the same price as the higher of the two already counts as taking the level. So what you may see as a triple high, the source can read as a sweep.

## 3. The other levels

Unchanged from the first version, except that nothing here refuses an entry.

| Level | Can start a setup | Can be the target | Note |
|---|---|---|---|
| Swings of 20 and 50 candles | Yes | Yes | ADR-021 |
| Previous day, week, month | Yes | Yes | ADR-021 |
| 52-week high, low | Yes | Yes | MISSING from every test |
| Equal highs, lows | Not by default | Yes | OPEN 4 |
| Session highs, lows | No | Yes | OPEN 4 |
| Session opens | No | Never | MISSING: used up on their own first candle. OPEN 7 |
| 4h, daily, weekly swings | No by default | Yes | ADR-023 |

## 4. R15A again

![L1](charts/L1_r15a_in_the_right_order.png)

USDCHF long, 24 December 2026, times UTC.

| Time | Event |
|---|---|
| 01:45 to 02:15 | Price closes three times below the previous day low, 0.864210, which is also a 20-candle low |
| 04:30, 06:00 | Two equal lows: 0.863615 and 0.863625. Known to the code at 06:45 |
| **07:00** | Third low at 0.863625. **Leg 1 starts exactly here** |
| 07:30 | End of leg 1, 0.865005 |
| 08:00 | Higher low, 0.864015. The stop goes 1 pip below it |
| 09:30 | End of leg 2, 0.865770 |
| 13:03 | Entry filled at 0.864575 |
| 13:34 | Stopped at 0.863910, −1.14R |
| 14:09 | Price goes below the equal lows for the first time |

**What was wrong before:** I presented the lows as a separate obstacle behind the stop that should have blocked the trade.

**Corrected reading**

- **The equal lows are the base of this setup.** The two legs grew out of them.
- **The setup had its own starting event:** the previous day low, taken by several closes. That is a CONFIRMED way to take a low (S3).
- **The lows below the stop do not make the entry invalid.** Nor does the loss.
- **It did not follow your preferred order.** The equal lows were taken only after the trade. Whether a setup needs that is OPEN 4.
- **Was it a triple low?** You would probably see three equal lows. The code knew one pair and ignored the third. OPEN 3.
- **The final target** was a pair of equal highs at 11.0R, chosen because it was the nearest level in the 10R to 20R range.

The distances stay correct as OBSERVED: the lows were 1.43R to 1.44R below the entry and 0.43R to 0.44R below the stop.

**How sure is this?** The four turning points match the pullback of 71.7% in the test log. The log does not name the starting level. The previous day low is the newest important low taken before 07:00, so the link is my reconstruction. The original PineScript would not have accepted it, because it needs a wick that closes back. The research copy follows your later answer.

**The short example** (NZDUSD, [L2](charts/L2_equal_highs_behind_a_short.png)) also stays only as an observation: equal highs 0.17R beyond a stop. It is not an example of an invalid short.

## 5. Which numbers remain valid?

### The 27% and the 61%

They say: in this share of the 1,239 Forex 15m/1m orders, at least one untaken equal level lay behind the entry, no further than 1R beyond the stop.

| | 27%, both swings intact | 61%, as the source stores them |
|---|---|---|
| Two confirmed turning points | Yes | Yes |
| Three candles passed after the second one | Yes | Yes |
| Not yet taken when the order was placed | Yes | Yes, measured from the average price |
| First swing still intact when the second formed | Yes | **Not required** |
| Price clearly moved away, as you mean it | **Not checked** | **Not checked** |
| Triple counted separately | No | No |

- **Neither is the "true" share.** The 27% is closer to your description. The right figure depends on OPEN 1, 2 and 3.
- **They contain cases like R15A,** where the lows are the setup's own base. How many is unknown.
- **They do not measure bad entries**, missed sweeps or lost trades.
- **1R is only one measuring distance.** It has no meaning in your strategy.

### All results of the first version

| Result | Status | How to read it |
|---|---|---|
| Distances of all levels ([L4](charts/L4_how_close_is_the_nearest_untouched_level_behind_the_entry.png), `tables/distance_bands.csv`, `tables/levels_per_signal.csv`) | **Valid, descriptive** | Where levels lie. Equal levels use the source's formation, not yet yours |
| 99, 223 of 400 trades with an equal level nearby | **Valid as counts** | Not "trades that broke a rule" |
| Do levels attract price? ([L5](charts/L5_does_price_go_to_these_levels_more_often_than_elsewhere.png)) | **Valid, narrow** | Levels were reached about as often as a price equally far away on the other side. Measured only while a setup pointed the other way. It says nothing about your sequence |
| Target experiments ([L6](charts/L6_target_experiments_on_the_recorded_signals.png)) | **Valid as experiments** | Old signals only. Equal highs were not separated into double and triple |
| Entry-refusal tables | **Withdrawn as strategy evidence** | The sums are right, but they test a rule that is not yours. They stay only in `previous_version/` and in marked rows of `tables/outcomes_all_readings.csv` |
| "NO-GO holds under refusal readings" | **Withdrawn** | Relied on the same wrong idea |
| 65,650 moments when only context levels were taken, 25,071 with an important level | **Valid, descriptive** | Now more relevant: the test ignored the first group as a start. In 8,462 of them an intact equal level was among those taken. These are not setups |
| 680 of 801 signals had a forgotten target | **Valid** | A fault in level memory |
| Frozen experiment: 400 trades at −0.39R, 823 at −0.26R | **Valid for the rules it ran** | Not a test of your full strategy |

## 6. The finished test, corrected claim

**The research copy did not implement your complete strategy.** My statement that it followed every confirmed rule was wrong.

| Fault | Where | Label |
|---|---|---|
| 52-week levels never existed | Test setup | MISSING |
| Only 30 days of higher-timeframe history before each part, so weekly swings were mostly absent early on | Test setup | MISSING |
| Memory of 150 levels, used ones included | Source and test | MISSING; OPEN 9 |
| Taken equal highs and lows cannot start a setup | Source and test | MISSING against your clarified order; OPEN 4 |
| No triple highs or lows | Source and test | MISSING; OPEN 3, 6 |
| Session opens never usable | Source and test | MISSING; OPEN 7 |

**The memory limit in numbers:** when these levels were taken, the test had already lost 17% of the 20-candle swings, 26% of the 50-candle swings, 21% of the previous-day, 45% of the previous-week and 64% of the previous-month levels.

**No longer on this list:** the missing "no entry against liquidity" filter. It is not a fault, because it is not a rule.

**What can be concluded**

- The tested version lost money on Forex 15m/1m. That stands.
- **Whether your clarified strategy makes or loses money is unknown.** Its first event was never tested on its own, so filtering the old trades cannot answer it.
- **NO-GO for the EA stays**, for a simple reason: there is no evidence for it yet. It is not proof against your strategy.
- Gold and 4h setups stay inconclusive: too few trades.

### Statements in the earlier package that are replaced

That package is unchanged. Read these parts with this correction:

| File | Replaced statement |
|---|---|
| `1_STRATEGY_SPECIFICATION.md` | Rule E6 "No entry against untouched liquidity", marked as confirmed |
| `2_COVERAGE_MATRIX.md`, `9_TRACEABILITY_MATRIX.md` | The E6 rows, "missing" |
| `3_OPEN_QUESTIONS.md` | Questions 17 and 19, and the 1R suggestion |
| `4_TEST_EVIDENCE.md` | "Rule E6 has no test" |
| `5_RESULTS_AND_RECOMMENDATION.md`, section 12 | "How many trades broke it", and "pool as in the source" |
| `11_READINESS_AND_DECISIONS.md` | "Follows every rule you had confirmed"; decision 0 |
| `README.md` | The correction note at the top |
| Charts R15A and 02B | "Refuses" and "no long here" |

## 7. Proposed test plan, for your review

**Nothing here has started.** No entry-refusal filter appears anywhere in it.

| Step | What | Prices used |
|---|---|---|
| 1 | Write your answers as exact definitions: forming, moved away, double, triple, taken | None |
| 2 | Draw accept and refuse examples for highs and lows. **You approve them** | None |
| 3 | Repair the test setup: 52-week levels, longer history, and the memory you choose | Short pieces |
| 4 | Rule tests for the full sequence, for example: taken without a setup gives no entry; setup before the level was taken; third touch; not yet moved away | Synthetic |
| 5 | Count how often each event occurs. No profit figures | Seen before |
| 6 | Full run of the old rules with only the repairs | Seen before |
| 7 | Full run of your one approved definition | Seen before |
| 8 | The same definition on prices never used so far | New |

Each step needs the one before it. Steps 5 to 8 need your approval of the definitions first. Success limits are fixed before step 6. Only step 8 is a fair test.

## 8. Evidence

| Topic | Where |
|---|---|
| Turning points, equal levels | `pine/liquidity_structure_engine.pine` lines 84, 874–875, 1132–1138, 2227–2261 |
| Record store and memory | Lines 655–683 |
| Taking a level, starting events | Lines 2664–2773, 3336–3415 |
| Target choice | Lines 1934–1960 |
| Rules in your documents | `docs/DECISIONS.md` ADR-021, ADR-022, ADR-035, ADR-036; `docs/TEST_PLAN.md` L-12 to L-22; `docs/PRODUCT_SPEC.md`, section Liquidity |
| Your confirmed setup rules | Earlier package: `1_STRATEGY_SPECIFICATION.md` S1 to S11, E1 to E5, O1 to O7 |
| Taking a level, charts | Earlier package: 03A, 03B, 06, R01; your example 5 in 15D |
| R15A | Frozen output `USDCHF.15_1.p.1793145600000.1798156800000.json`, setup 50, zone 97; rebuilt with `research/r15a_seq.py` |
| Level counts and distances | `tables/`, calculated for the first version from the frozen signals |
| First version of this investigation | `previous_version/`, kept unchanged for comparison |

**Checked for this version:** the source lines above were read again. No search result in the source or its documents mentions double or triple highs or lows under those names. The R15A sequence was rebuilt from raw candles. The figures were not recalculated.
