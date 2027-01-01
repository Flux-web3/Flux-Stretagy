# Decision register with charts

Every open question stands directly above the chart you need to answer it. **Look at the chart, then answer one question.**

| | Count |
|---|---|
| Open questions | 51: 19 partially answered, 32 unanswered |
| With a chart that shows the case | 41 |
| That still need a new picture | 10. The nearest chart is shown and the gap is stated |
| Confirmed decisions | [Part A](#part-a-confirmed-decisions) |

**How to read an entry.** PARTIALLY ANSWERED: the user said something, but a detail is missing. UNANSWERED: the user was never asked, or gave no answer. “The finished test used this” names an assumption of the frozen experiment. **It is not a recommendation.**

**For the next Claude:** follow the [visual decision session](HANDOFF_FOR_NEXT_CLAUDE.md#visual-decision-session). One question at a time, always with its chart. Never pick an answer for the user.

## Order of the questions

Start at the top. R1 to R6 come first, because the rest builds on them.

| ID | Question | Charts | Status | New picture needed |
|---|---|---|---|---|
| [R1a](#r1a--20-or-50-candles) | 20 or 50 candles | D1, D2 | Partially answered | – |
| [R1b](#r1b--wick-or-close) | Wick or close | D1 | Unanswered | – |
| [R1c](#r1c--does-d2-still-count) | Does D2 still count | D2, D1 | Unanswered | – |
| [R2a](#r2a--what-2-3-3-means) | What “2, 3, 3” means | D2 | Partially answered | – |
| [R3a](#r3a--the-outer-edge) | The outer edge | D3 | Partially answered | – |
| [R3b](#r3b--how-far-past-the-edge) | How far past the edge | D3, D2 | Partially answered | – |
| [R3c](#r3c--how-equal-is-equal) | How equal is equal | D2, 02B | Unanswered | – |
| [R4a](#r4a--which-triple-is-relevant) | Which triple is relevant | D4 | Partially answered | – |
| [R4b](#r4b--triple-becomes-ready-later) | Triple becomes ready later | D4 | Unanswered | **Yes** |
| [R5a](#r5a--one-strong-close) | One strong close | D5 | Partially answered | – |
| [R5b](#r5b--how-many-small-closes) | How many small closes | D5, V3-S2 | Partially answered | – |
| [R5c](#r5c--what-is-significant) | What is “significant” | R01, D5, V3-S2 | Partially answered | – |
| [R5d](#r5d--one-small-close-then-back) | One small close, then back | R01 | Unanswered | – |
| [R5e](#r5e--count-interrupted) | Count interrupted | R01 | Unanswered | **Yes** |
| [R5f](#r5f--small-break-retest-reversal) | Small break, retest, reversal | R01 | Unanswered | **Yes** |
| [R6a](#r6a--where-is-the-partial) | Where is the partial | D6 | Partially answered | – |
| [R6b](#r6b--size-of-the-partial) | Size of the partial | D6 | Unanswered | – |
| [R6c](#r6c--strong-liquidity) | Strong liquidity | D6 | Unanswered | – |
| [R6d](#r6d--one-target-or-steps) | One target or steps | D6 | Partially answered | – |
| [R6e](#r6e--below-10r) | Below 10R | D6 | Unanswered | – |
| [R6f](#r6f--several-good-targets) | Several good targets | D6 | Partially answered | – |
| [Q7a](#q7a--session-high-or-low-as-a-start) | Session high or low as a start | 06, 02A | Unanswered | – |
| [Q7b](#q7b--session-open-as-a-start-or-target) | Session open as a start or target | V2-L3, 02A | Partially answered | – |
| [Q7c](#q7c--how-long-is-an-open-valid) | How long is an open valid | V2-L3 | Unanswered | – |
| [Q8a](#q8a--how-old-may-a-level-be) | How old may a level be | V2-L2, V2-L3 | Unanswered | – |
| [Q8b](#q8b--levels-from-another-timeframe) | Levels from another timeframe | 02B | Unanswered | – |
| [Q8c](#q8c--time-between-taking-the-low-and-leg-1) | Time between taking the low and leg 1 | R01, 06 | Unanswered | **Yes** |
| [Q9](#q9--remember-every-level) | Remember every level | V2-L3 | Unanswered | – |
| [Q10a](#q10a--how-is-the-buffer-chosen) | How is the buffer chosen | R13, 15F | Partially answered | – |
| [Q10b](#q10b--which-low-carries-the-stop) | Which low carries the stop | R11, 15F | Partially answered | – |
| [Q10c](#q10c--one-gold-pip) | One gold pip | R14, 15F | Unanswered | – |
| [Q11a](#q11a--start-of-the-day) | Start of the day | GOLD1M, D5 | Unanswered | **Yes** |
| [Q11b](#q11b--hours-of-each-session) | Hours of each session | GOLD1M | Unanswered | **Yes** |
| [Q11c](#q11c--hours-you-trade) | Hours you trade | GOLD1M | Unanswered | – |
| [Q12a](#q12a--when-has-price-left-the-zone) | When has price left the zone | R04, 09A | Unanswered | – |
| [Q12b](#q12b--what-counts-as-the-return) | What counts as the return | R04, 09A | Partially answered | – |
| [Q13a](#q13a--15-or-25) | 15% or 25% | R03 | Partially answered | – |
| [Q13b](#q13b--close-exactly-on-the-level) | Close exactly on the level | R02 | Unanswered | – |
| [Q13c](#q13c--old-high-never-broken) | Old high never broken | R16, 05A | Partially answered | **Yes** |
| [Q13d](#q13d--clear-break-on-the-1-minute-chart) | Clear break on the 1-minute chart | R03 | Unanswered | **Yes** |
| [Q13e](#q13e--too-far) | Too far | 15E | Partially answered | – |
| [Q14a](#q14a--75-and-leg-1-has-an-imbalance) | 75% and leg 1 has an imbalance | R17, R18 | Partially answered | – |
| [Q14b](#q14b--wick-or-close-for-70-and-75) | Wick or close for 70% and 75% | R17 | Unanswered | – |
| [Q14c](#q14c--75-on-the-entry-timeframe) | 75% on the entry timeframe | R17 | Unanswered | **Yes** |
| [Q14d](#q14d--very-small-imbalance-in-leg-1) | Very small imbalance in leg 1 | R16 | Unanswered | **Yes** |
| [Q15a](#q15a--edge-or-deeper) | Edge or deeper | R06, 15C, 15F | Unanswered | – |
| [Q15b](#q15b--narrow-imbalance) | Narrow imbalance | R08 | Unanswered | – |
| [Q15c](#q15c--strong-block) | Strong block | R09 | Unanswered | – |
| [Q16a](#q16a--trend-filter-for-4h-setups) | Trend filter for 4h setups | 01C, 01B | Unanswered | – |
| [Q16b](#q16b--one-level-several-setups) | One level, several setups | 13C, 06 | Unanswered | – |
| [Q16c](#q16c--countertrend-scalp-stop) | Countertrend scalp stop | 10D | Unanswered | – |

# Part A. Confirmed decisions

Status of every row: **CONFIRMED**. Do not ask these again. Reopen one only if new evidence truly contradicts it, and show that evidence.

| Topic | Decision | Shown in |
|---|---|---|
| Timeframes | 4h → 15m/30m. 1h, 30m, 15m → 1m to 5m. Entry-timeframe confirmation is required | [01C](evidence/strategy_evidence_package/charts/01C_which_timeframes_go_together.png) |
| Grab | Wick, significant break, or several closes. One little candle is not enough. A retest is optional | [R01](evidence/strategy_evidence_package/charts/R01_taking_the_low_four_valid_ways_and_what_is_not_enough.png) |
| Two-leg break | Needs a close, both directions. A wick alone is no setup | [R02](evidence/strategy_evidence_package/charts/R02_second_leg_a_wick_alone_is_not_a_break.png) |
| Size of the break | Obvious: about 15 to 25% of leg 1 or more | [R03](evidence/strategy_evidence_package/charts/R03_second_leg_the_break_must_be_clear.png) |
| Entry zone | Used up by the first return, even before confirmation. Never revived | [R04](evidence/strategy_evidence_package/charts/R04_the_zone_is_used_up_by_the_first_return_even_before_confirma.png), [R05](evidence/strategy_evidence_package/charts/R05_a_later_confirmation_cannot_bring_the_zone_back.png) |
| 75% pullback | Ends leg 1's zone only | [R17](evidence/strategy_evidence_package/charts/R17_a_pullback_of_75_or_more_ends_leg_1.png) |
| Leg 2 as source | No imbalance in leg 1, plus at least one of: pullback above 70%; only leg 2 broke the old high | [R16](evidence/strategy_evidence_package/charts/R16_when_leg_2_supplies_the_entry.png) |
| Entry choice | Block preferred. Else the end of the imbalance, or its midpoint when narrow. Never its beginning | [R06](evidence/strategy_evidence_package/charts/R06_entry_at_a_valid_order_block.png) to [R10](evidence/strategy_evidence_package/charts/R10_preferred_entry_against_the_beginning_of_the_imbalance.png) |
| Stop | Structure plus buffer. No hidden maximum | [R11](evidence/strategy_evidence_package/charts/R11_stop_with_a_buffer_long.png), [R12](evidence/strategy_evidence_package/charts/R12_stop_with_a_buffer_short.png) |
| Breaker | Separate lifecycle. Boundary break → awaiting retest → retested → continuation BOS, or invalidation or expiry. A retest is not a BOS | [08A](evidence/strategy_evidence_package/charts/08A_breaker_block_lifecycle_main_path.png) |
| Equal levels | Liquidity zones and targets, not entry places. Nearness does not refuse a trade | [V2](evidence/liquidity_investigation_v2/1_DECISIONS.md) |
| Double level | One valid start, not a requirement | [V3](evidence/liquidity_investigation_v3/2_DECISIONS.md) |
| Order | Liquidity taken first, then the setup. Strict | [S1](evidence/liquidity_investigation_v3/charts/S1_from_liquidity_to_target_seven_separate_stages.png) |
| EA | No EA coding without a new, separate authorisation | – |

# Part B. Open questions from your six chart decisions

D1 to D6 have an answer. Only the details below are open. The charts are the unchanged originals.

## R1. Structural break

**Your earlier answer:** “I select point A on the chart. Use the 50-candle swing structure on the same timeframe as the reference for the longer-term structural break. Do not substitute a higher-timeframe swing or previous-day/week/month level for this rule without separate evidence.”

**Already settled:** Same timeframe. Not the small local swing. No higher-timeframe, daily, weekly or monthly level.

### R1a — 20 or 50 candles

**Question:** Which low must break: the 20-candle low at point a, or the 50-candle low at points c and d?

![D1 — Structural break comparison](evidence/liquidity_investigation_v4/charts/D1_which_range_must_break.png)

*D1 — Structural break comparison. Recorded USDCHF prices. [Full size](evidence/liquidity_investigation_v4/charts/D1_which_range_must_break.png)*

![D2 — Visits and sweep](evidence/liquidity_investigation_v4/charts/D2_how_are_the_visits_counted.png)

*D2 — Visits and sweep. Recorded USDCHF prices. [Full size](evidence/liquidity_investigation_v4/charts/D2_how_are_the_visits_counted.png)*

**Where to look:** D1: point **a** is the 20-candle low, 0.841745, broken on 20 Nov at 05:00. Points **c** and **d** are the 50-candle low, 0.837695. The picture uses 1-hour candles; the swings come from the 15-minute chart. D2: the high that broke after visit 1 is a 20-candle high. No 50-candle high broke between visit 1 and sweep 5.

**Possible readings:**

- **20 candles** (the letter you chose). Levels are ready sooner. The D2 level is ready before its sweep.
- **50 candles** (the words you wrote). Fewer and later levels. The D2 level is **not** ready before its sweep.

**Exact conflict:** “point A” is the 20-candle low, but you wrote “50-candle swing”.

| Status | Why it matters | What depends on it |
|---|---|---|
| **PARTIALLY ANSWERED** | Your letter and your words point to two different lows. | When an equal level counts at all; R4; the R1c question; the meaning of D2 |

### R1b — Wick or close

**Question:** Is the low broken as soon as a wick passes it, or only when a candle closes beyond it?

![D1 — Structural break comparison](evidence/liquidity_investigation_v4/charts/D1_which_range_must_break.png)

*D1 — Structural break comparison. Recorded USDCHF prices. [Full size](evidence/liquidity_investigation_v4/charts/D1_which_range_must_break.png)*

**Where to look:** D1. At the 50-candle low: **c** is the first wick (20 Nov 13:15) and **d** the first close (24 Nov 12:15). At point a the two are 90 minutes apart: 05:00 and 06:30.

**Possible readings:**

- **Wick:** the level is ready at c.
- **Close:** the level is ready at d, four days later.

Your “close only” rule was given for the two-leg break. It was never stated for this break.

| Status | Why it matters | What depends on it |
|---|---|---|
| **UNANSWERED** | The choice can move readiness by days. | When an equal level counts; R4 |

### R1c — Does D2 still count

**Question:** Only if R1a is “50”: should the level in D2 still count as liquidity that was swept?

![D2 — Visits and sweep](evidence/liquidity_investigation_v4/charts/D2_how_are_the_visits_counted.png)

*D2 — Visits and sweep. Recorded USDCHF prices. [Full size](evidence/liquidity_investigation_v4/charts/D2_how_are_the_visits_counted.png)*

![D1 — Structural break comparison](evidence/liquidity_investigation_v4/charts/D1_which_range_must_break.png)

*D1 — Structural break comparison. Recorded USDCHF prices. [Full size](evidence/liquidity_investigation_v4/charts/D1_which_range_must_break.png)*

**Where to look:** D2: visits **1 to 4** and sweep **5**. The 50-candle high 0.8256 had already broken on 26 Oct, before visit 1. The next one, 0.831325, broke on 11 Nov, long after 5.

**Possible readings:**

- **Yes, it counts.** Then “50 candles” needs an exception or another wording.
- **No, it does not count.** Then your answer “5 is the sweep” describes a sweep of a level that was not ready.

Skip this question if R1a is “20”.

| Status | Why it matters | What depends on it |
|---|---|---|
| **UNANSWERED** | It tests the 50-candle rule on your own example. | R1a, R2a |

## R2. Visit counting

**Your earlier answer:** “My answer is: 2, 3, 3, while 5 is the sweep. Preserve the exact sequence and numbering shown in D2. Do not reinterpret these as four independent completed sweeps.”

**Already settled:** There is one sweep: 5. The number of visits is not fixed.

### R2a — What “2, 3, 3” means

**Question:** Is visit 2 a double low, visit 3 a triple low, and visit 4 still the same triple?

![D2 — Visits and sweep](evidence/liquidity_investigation_v4/charts/D2_how_are_the_visits_counted.png)

*D2 — Visits and sweep. Recorded USDCHF prices. [Full size](evidence/liquidity_investigation_v4/charts/D2_how_are_the_visits_counted.png)*

**Where to look:** D2: **1** 27 Oct 07:45 at 0.827575. **2** 28 Oct 18:45 at 0.827630. **3** 20:45 at 0.827570. **4** 22:00 at 0.827610. **5** 23:30, low 0.827430, close 0.827610.

**Possible readings:**

- **Yes.** 2 = double, 3 = triple, 4 = same triple, 5 = sweep.
- **No.** The numbers mean something else, for example labels of the visits. Then please say what.

If yes, a new range break is not needed after every visit: only the move after visit 1 broke a 20-candle high.

| Status | Why it matters | What depends on it |
|---|---|---|
| **PARTIALLY ANSWERED** | It decides what a triple is, and so which setups an untaken triple stops. | R4; treatment of triples |

## R3. Clearing the zone

**Your earlier answer:** “Everything must be cleared. A partial penetration of the equal-high/low zone is not sufficient to establish that the liquidity has been taken. The complete zone must be cleared. … Do not invent numerical tolerances.”

**Already settled:** It is a zone, not a line. Partly through is not enough.

### R3a — The outer edge

**Question:** Is the outer edge of the zone the furthest wick of the earlier visits?

![D3 — Line, zone or average](evidence/liquidity_investigation_v4/charts/D3_line_zone_or_average.png)

*D3 — Line, zone or average. Recorded USDCHF prices. [Full size](evidence/liquidity_investigation_v4/charts/D3_line_zone_or_average.png)*

**Where to look:** D3: the dashed average line is 0.8276025. The furthest wick before candle **A** is 0.827575. **2** and **4** are visits 2 and 4 from D2.

**Possible readings:**

- **Furthest wick.** All earlier wicks must be passed.
- **Another edge**, for example where the candle bodies end.
- The **average line** is what the script uses. It does not fit your answer, because A passed it and you counted A as a visit.

| Status | Why it matters | What depends on it |
|---|---|---|
| **PARTIALLY ANSWERED** | “Everything” needs an edge that can be drawn. | Every sweep of equal highs or lows; R3b; R5 |

### R3b — How far past the edge

**Question:** Candle A went slightly past the earlier wicks, yet you count it as a visit. What makes candle C a sweep and candle A only a visit?

![D3 — Line, zone or average](evidence/liquidity_investigation_v4/charts/D3_line_zone_or_average.png)

*D3 — Line, zone or average. Recorded USDCHF prices. [Full size](evidence/liquidity_investigation_v4/charts/D3_line_zone_or_average.png)*

![D2 — Visits and sweep](evidence/liquidity_investigation_v4/charts/D2_how_are_the_visits_counted.png)

*D2 — Visits and sweep. Recorded USDCHF prices. [Full size](evidence/liquidity_investigation_v4/charts/D2_how_are_the_visits_counted.png)*

**Where to look:** D3, letters are candles: **A** 20:45, low 0.827570, only 0.05 pips past the edge. **B** 23:00, low 0.827580, inside. **C** 23:30, low 0.827430, 1.4 pips past. A is visit 3 in D2; C is sweep 5.

**Possible readings:**

- A tiny overshoot is still the **same position**. Then some limit is needed. The script’s equal-price limit, 0.10 ATR (0.55 to 0.75 pips here), would fit this example, but you have not confirmed it.
- The **reaction afterwards** makes the difference, not the distance.
- Something else you see in the chart.

**Exact conflict:** under “any amount past the edge” A would already be the sweep, but you said 3 is a visit.

| Status | Why it matters | What depends on it |
|---|---|---|
| **PARTIALLY ANSWERED** | Without it, “past by any amount” would make A the sweep. That contradicts your count. | Every sweep of equal highs or lows; R5 |

### R3c — How equal is equal

**Question:** How close together must the lows be to count as the same price position?

![D2 — Visits and sweep](evidence/liquidity_investigation_v4/charts/D2_how_are_the_visits_counted.png)

*D2 — Visits and sweep. Recorded USDCHF prices. [Full size](evidence/liquidity_investigation_v4/charts/D2_how_are_the_visits_counted.png)*

![02B — Equal lows and higher-timeframe levels](evidence/strategy_evidence_package/charts/02B_equal_lows_higher_timeframe_levels_and_what_each_level_may_d.png)

*02B — Equal lows and higher-timeframe levels. Drawn illustration. [Full size](evidence/strategy_evidence_package/charts/02B_equal_lows_higher_timeframe_levels_and_what_each_level_may_d.png)*

**Where to look:** D2: visits **1 to 4** lie between 0.827570 and 0.827630, which is 0.6 pips. 02B, upper panel: **1** at 1.09800 and **2** at 1.09796.

**Possible readings:**

- **A limit linked to volatility.** The script uses 0.10 × ATR.
- **A fixed distance in pips.**
- **By eye**, with the zone drawn around all of them.

02B also says “No entry against it, rule E6”. You withdrew that reading. Ignore that line.

| Status | Why it matters | What depends on it |
|---|---|---|
| **UNANSWERED** | It decides which lows form one level at all. | Every double and triple; R2; R3b |

## R4. Untaken triple

**Your earlier answer:** “No, a subsequent setup should not proceed while the relevant triple liquidity remains untaken. The setup should be considered invalidated because the remaining triple liquidity creates excessive risk.”

**Already settled:** A relevant, ready, untaken triple cancels a later setup, even one with its own valid start. This is not a distance filter.

### R4a — Which triple is relevant

**Question:** In panel B, what makes the untaken triple low relevant to this long, and what would make one irrelevant?

![D4 — Setup with an untaken triple](evidence/liquidity_investigation_v4/charts/D4_which_setups_must_wait_for_a_triple.png)

*D4 — Setup with an untaken triple. Drawn illustration, not a recorded market. [Full size](evidence/liquidity_investigation_v4/charts/D4_which_setups_must_wait_for_a_triple.png)*

**Where to look:** D4, panel **B**: the triple low at 1.1000 is not taken. The long starts from the previous-day low at **1**, then **2** and **3**. Panel **A** shows a setup that starts after the triple was taken. Distances in this drawing have no meaning.

**Possible readings:**

- **Every** ready, untaken triple on the stop side is relevant, however old or far.
- **Only some**, for example by age, distance, timeframe or visibility. Then please say which.

The word “Open” printed in panel B is out of date. You have answered it: the setup is invalid. Only “relevant” is open. Do not bring back the withdrawn 1R limit.

| Status | Why it matters | What depends on it |
|---|---|---|
| **PARTIALLY ANSWERED** | Some untaken triple may lie below almost every long. This decides how many setups survive. | Which setups count; Q8a; Q9 |

### R4b — Triple becomes ready later

**Question:** If a triple becomes ready after the setup but before the entry, is the waiting entry cancelled?

> ⚠️ **REQUIRES A NEW VISUAL EXAMPLE.** No chart in the archive shows a triple becoming ready between setup and entry. D4 is the nearest one.

![D4 — Setup with an untaken triple](evidence/liquidity_investigation_v4/charts/D4_which_setups_must_wait_for_a_triple.png)

*D4 — Setup with an untaken triple. Drawn illustration, not a recorded market. [Full size](evidence/liquidity_investigation_v4/charts/D4_which_setups_must_wait_for_a_triple.png)*

**Where to look:** D4, panel **B**, only as background: imagine the triple becoming ready after **2** and before **3**. The chart does **not** show this.

**Possible readings:**

- **Cancel.** The risk now exists.
- **Keep.** The triple was not ready when the setup formed.

| Status | Why it matters | What depends on it |
|---|---|---|
| **UNANSWERED** | An EA would have to know whether to remove a waiting order. | Order handling; R1 |

## R5. When the level is taken

**Your earlier answer:** “My answer is A, B and C. All three illustrated candle behaviours qualify under my rules. … Do not invent numerical definitions for significant closes or the number of multiple closes.”

**Already settled:** A wick, a significant close, or several closes can take the level. The full sequences in panels A, B and C are accepted.

### R5a — One strong close

**Question:** In panel B, was the level already taken when candle 1 closed?

![D5 — When is the level taken](evidence/liquidity_investigation_v4/charts/D5_when_has_the_level_been_taken.png)

*D5 — When is the level taken. Recorded USDCHF prices. [Full size](evidence/liquidity_investigation_v4/charts/D5_when_has_the_level_been_taken.png)*

**Where to look:** D5, panel **B**, 24 Dec: previous-day low 0.864210. Candle **1** closes at 0.864140 with a strong body. **2** closes at 0.863915 and **3** at 0.863895.

**Possible readings:**

- **Yes.** One significant close is enough.
- **No.** It also needs candle 2, or 2 and 3.

| Status | Why it matters | What depends on it |
|---|---|---|
| **PARTIALLY ANSWERED** | It sets the moment from which a setup may begin. | Every close-based sweep; example R15A |

### R5b — How many small closes

**Question:** In panel C, was the level taken after candle 2, after candle 3, or only after candle 4?

![D5 — When is the level taken](evidence/liquidity_investigation_v4/charts/D5_when_has_the_level_been_taken.png)

*D5 — When is the level taken. Recorded USDCHF prices. [Full size](evidence/liquidity_investigation_v4/charts/D5_when_has_the_level_been_taken.png)*

![V3 S2 — Three ways to take a level](evidence/liquidity_investigation_v3/charts/S2_three_ways_to_take_equal_high_or_triple_high_liquidity.png)

*V3 S2 — Three ways to take a level. Drawn illustration. [Full size](evidence/liquidity_investigation_v3/charts/S2_three_ways_to_take_equal_high_or_triple_high_liquidity.png)*

**Where to look:** D5, panel **C**, 4 Dec: previous-day high 0.853045. Closes: **1** 0.853140, **2** 0.853330, **3** 0.853310, **4** 0.853090. V3 S2, panel **C**, shows three small closes in a drawing.

**Possible readings:**

- After **2** closes.
- After **3** closes. The finished test assumed this.
- Only after **4**, or another number.

| Status | Why it matters | What depends on it |
|---|---|---|
| **PARTIALLY ANSWERED** | “Multiple” needs a moment at which it is complete. | Every close-based sweep; R5e |

### R5c — What is “significant”

**Question:** What do you see in a candle that makes its close significant?

![R01 — Taking the low](evidence/strategy_evidence_package/charts/R01_taking_the_low_four_valid_ways_and_what_is_not_enough.png)

*R01 — Taking the low. Drawn illustration. [Full size](evidence/strategy_evidence_package/charts/R01_taking_the_low_four_valid_ways_and_what_is_not_enough.png)*

![D5 — When is the level taken](evidence/liquidity_investigation_v4/charts/D5_when_has_the_level_been_taken.png)

*D5 — When is the level taken. Recorded USDCHF prices. [Full size](evidence/liquidity_investigation_v4/charts/D5_when_has_the_level_been_taken.png)*

![V3 S2 — Three ways to take a level](evidence/liquidity_investigation_v3/charts/S2_three_ways_to_take_equal_high_or_triple_high_liquidity.png)

*V3 S2 — Three ways to take a level. Drawn illustration. [Full size](evidence/liquidity_investigation_v3/charts/S2_three_ways_to_take_equal_high_or_triple_high_liquidity.png)*

**Where to look:** R01: panel **B**, candle **2**, is accepted; panel **E**, candle **5**, is a little close. D5: candle **1** in panel **B** against the four smaller candles in panel **C**. V3 S2: panel **B**.

**Possible readings:**

- **Body size** against recent candles.
- **Distance** of the close beyond the level.
- **Shape:** mostly body, little wick.
- A combination. The script uses body ≥ 1 × ATR(14) and 65% of the candle.

**Your words on this:** “a little candle break below is not enough”

| Status | Why it matters | What depends on it |
|---|---|---|
| **PARTIALLY ANSWERED** | Without it a program cannot tell B from a little break. | S3; every close-based sweep |

### R5d — One small close, then back

**Question:** One small candle closes below the low and the next one closes back above. Is the low taken?

![R01 — Taking the low](evidence/strategy_evidence_package/charts/R01_taking_the_low_four_valid_ways_and_what_is_not_enough.png)

*R01 — Taking the low. Drawn illustration. [Full size](evidence/strategy_evidence_package/charts/R01_taking_the_low_four_valid_ways_and_what_is_not_enough.png)*

**Where to look:** R01, panel **E**: candle **5** closes just below the old low. The next candle closes far above it.

**Possible readings:**

- **Yes.** It is a grab spread over two candles.
- **No.** It is only a little break. The finished test refused it, as an assumption.

**Your words on this:** “a little candle break below is not enough”

| Status | Why it matters | What depends on it |
|---|---|---|
| **UNANSWERED** | Both readings fit your earlier words. | S3 |

### R5e — Count interrupted

**Question:** Price closes below, then once above, then below again. Does the count go on or start again?

> ⚠️ **REQUIRES A NEW VISUAL EXAMPLE.** No chart shows closes interrupted by one close back.

![R01 — Taking the low](evidence/strategy_evidence_package/charts/R01_taking_the_low_four_valid_ways_and_what_is_not_enough.png)

*R01 — Taking the low. Drawn illustration. [Full size](evidence/strategy_evidence_package/charts/R01_taking_the_low_four_valid_ways_and_what_is_not_enough.png)*

**Where to look:** R01, panel **C**, only as background: three closes below **without** a break in between, ending at **3**. The interrupted case is not drawn.

**Possible readings:**

- **Goes on:** the closes are added up.
- **Starts again.** The finished test assumed this.

| Status | Why it matters | What depends on it |
|---|---|---|
| **UNANSWERED** | It matters as soon as “several closes” is used. | S3, R5b |

### R5f — Small break, retest, reversal

**Question:** A small break, then a retest from below, then a reversal. Is that enough without a strong close?

> ⚠️ **REQUIRES A NEW VISUAL EXAMPLE.** Panel D shows the strong version only.

![R01 — Taking the low](evidence/strategy_evidence_package/charts/R01_taking_the_low_four_valid_ways_and_what_is_not_enough.png)

*R01 — Taking the low. Drawn illustration. [Full size](evidence/strategy_evidence_package/charts/R01_taking_the_low_four_valid_ways_and_what_is_not_enough.png)*

**Where to look:** R01, panel **D**: break **2** is a strong candle, then the retest **4**, then the reversal. Now imagine break 2 being small.

**Possible readings:**

- **Yes.** The retest makes up for the small break.
- **No.** It still needs a wick, a significant close or several closes. The finished test assumed this.

**Your words on this:** “it can be a break of the low then a retest to reversal”

| Status | Why it matters | What depends on it |
|---|---|---|
| **UNANSWERED** | You named break plus retest as its own way of taking the low. | S3 |

## R6. Targets

**Your earlier answer:** “A is for partial profit-taking when price reaches 1:3 risk/reward (3R). B represents equal highs as a liquidity target. The remaining levels are potential targets along the way, depending on how strong the liquidity is. Do not automatically select the nearest target. Do not assume B must always be the final target.”

**Already settled:** There is a partial exit. The final target depends on the strength of the liquidity. Neither the nearest level nor B is automatic.

### R6a — Where is the partial

**Question:** Is the partial taken at 3R, or at level A?

![D6 — Targets](evidence/liquidity_investigation_v4/charts/D6_which_target_would_you_choose.png)

*D6 — Targets. Recorded USDCHF prices. [Full size](evidence/liquidity_investigation_v4/charts/D6_which_target_would_you_choose.png)*

**Where to look:** D6: **A** is at 0.865882, which is **2.0R**. The green line **without a letter** is **3R**, at 0.866570.

**Possible readings:**

- **3R** (your words): the green line.
- **Level A** (your letter): the equal highs, here 2.0R.

**Exact conflict:** you wrote “A … 3R”, but A is printed at 2.0R. You also wrote “B represents equal highs”; the script calls **A** the equal highs and **B** the previous day’s high.

| Status | Why it matters | What depends on it |
|---|---|---|
| **PARTIALLY ANSWERED** | The two are different prices. | Every result; R6b |

### R6b — Size of the partial

**Question:** How much of the position is closed at the partial?

![D6 — Targets](evidence/liquidity_investigation_v4/charts/D6_which_target_would_you_choose.png)

*D6 — Targets. Recorded USDCHF prices. [Full size](evidence/liquidity_investigation_v4/charts/D6_which_target_would_you_choose.png)*

**Where to look:** D6: the partial point (see R6a). The table in the chart says “First half closes here”. **“Half” was only a test assumption**, not your rule.

**Possible readings:**

- A fixed share. Please name it.
- It depends on the situation. Please say on what.

**Your words on this:** “partial profit-taking”

| Status | Why it matters | What depends on it |
|---|---|---|
| **UNANSWERED** | Nobody has set a size: not the script, not you. | Every result; order handling |

### R6c — Strong liquidity

**Question:** Which of the levels B to G looks strongest to you, and why?

![D6 — Targets](evidence/liquidity_investigation_v4/charts/D6_which_target_would_you_choose.png)

*D6 — Targets. Recorded USDCHF prices. [Full size](evidence/liquidity_investigation_v4/charts/D6_which_target_would_you_choose.png)*

**Where to look:** D6: **B** 0.867400 (4.2R), **C** 0.869425 (7.3R), **D** 0.870305 (8.6R), **E** 0.871893 (11.0R), **F** 0.873850 (13.9R), **G** 0.874240 (14.5R).

**Possible readings:**

- More **visits** at the level.
- A **larger timeframe**.
- **Age**, or how clearly it stands out.
- **Several** levels at one price.
- Something else.

**Your words on this:** “depending on how strong the liquidity is”

| Status | Why it matters | What depends on it |
|---|---|---|
| **UNANSWERED** | “How strong” decides the final target. | Final target; R6f |

### R6d — One target or steps

**Question:** Is the rest closed at one final target, or in steps along the way?

![D6 — Targets](evidence/liquidity_investigation_v4/charts/D6_which_target_would_you_choose.png)

*D6 — Targets. Recorded USDCHF prices. [Full size](evidence/liquidity_investigation_v4/charts/D6_which_target_would_you_choose.png)*

**Where to look:** D6: after the partial, price could pass **B, C, D, E, F, G** one after another.

**Possible readings:**

- **One** final target.
- **Steps:** a part at several levels.

**Your words on this:** “potential targets along the way”

| Status | Why it matters | What depends on it |
|---|---|---|
| **PARTIALLY ANSWERED** | “Potential targets along the way” can mean both. | Every result; order handling |

### R6e — Below 10R

**Question:** May the final target lie below 10R?

![D6 — Targets](evidence/liquidity_investigation_v4/charts/D6_which_target_would_you_choose.png)

*D6 — Targets. Recorded USDCHF prices. [Full size](evidence/liquidity_investigation_v4/charts/D6_which_target_would_you_choose.png)*

**Where to look:** D6: **B** 4.2R, **C** 7.3R and **D** 8.6R are below 10R. **E** 11.0R is the one the script would choose, because it only allows 10R to 20R.

**Possible readings:**

- **Yes**, if the liquidity is strong.
- **No**, 10R stays the minimum.

**Conflict with the script:** B is at 4.2R, outside its 10R to 20R range.

| Status | Why it matters | What depends on it |
|---|---|---|
| **UNANSWERED** | You named B as a target, but the script can never use it. | O4; number of trades |

### R6f — Several good targets

**Question:** If two levels are equally strong, how do you choose between them?

![D6 — Targets](evidence/liquidity_investigation_v4/charts/D6_which_target_would_you_choose.png)

*D6 — Targets. Recorded USDCHF prices. [Full size](evidence/liquidity_investigation_v4/charts/D6_which_target_would_you_choose.png)*

**Where to look:** D6: compare two levels you find equally good, for example **B** (near) and **E** (far).

**Possible readings:**

- The one **more likely** to be reached.
- The one with **more reward**.
- Take part at each (see R6d).

**Your words on this:** “The nearest target does not automatically take precedence.”

| Status | Why it matters | What depends on it |
|---|---|---|
| **PARTIALLY ANSWERED** | You said the choice depends on distance and probability, without a formula. | Final target |

# Part C. The other open topics

Session levels, level age, level memory, stop buffer, session clock, the entry zone, and everything the finished test had to assume.

## Q7. Session levels

**Your earlier answer:** “Other liquidity zones are session opens, daily highs and lows, and so on.”

**Already settled:** Session highs, lows and opens are liquidity.

### Q7a — Session high or low as a start

**Question:** If price takes only a session low, can that start a long setup?

![06 — The level that starts a setup](evidence/strategy_evidence_package/charts/06_the_liquidity_anchor_the_reason_a_setup_may_exist.png)

*06 — The level that starts a setup. Drawn illustration. [Full size](evidence/strategy_evidence_package/charts/06_the_liquidity_anchor_the_reason_a_setup_may_exist.png)*

![02A — Liquidity levels on one chart](evidence/strategy_evidence_package/charts/02A_liquidity_references_on_the_chart.png)

*02A — Liquidity levels on one chart. Drawn illustration. [Full size](evidence/strategy_evidence_package/charts/02A_liquidity_references_on_the_chart.png)*

**Where to look:** 06, panel **B**: the London low is taken at **3**, the previous-day low is untouched, and the two legs follow. The script refuses it. 02A: **3** is the Asia low beside the daily levels.

**Possible readings:**

- **Yes**, a session low is enough.
- **No**, it is only a target or context. This is the script today.

| Status | Why it matters | What depends on it |
|---|---|---|
| **UNANSWERED** | It changes how many setups exist. | S2; number of setups |

### Q7b — Session open as a start or target

**Question:** What may a session open be used for: starting a setup, a target, both, or neither?

![V2 L3 — Session open (A) and forgotten level (B)](evidence/liquidity_investigation_v2/charts/L3_session_opens_and_forgotten_levels.png)

*V2 L3 — Session open (A) and forgotten level (B). Recorded GBPJPY prices. [Full size](evidence/liquidity_investigation_v2/charts/L3_session_opens_and_forgotten_levels.png)*

![02A — Liquidity levels on one chart](evidence/strategy_evidence_package/charts/02A_liquidity_references_on_the_chart.png)

*02A — Liquidity levels on one chart. Drawn illustration. [Full size](evidence/strategy_evidence_package/charts/02A_liquidity_references_on_the_chart.png)*

**Where to look:** V2 L3, panel **A**: New York open 206.888 on 24 Dec. Price left upwards and did not come back that day. 02A: **4** is the London open.

**Possible readings:**

- **Target only.**
- **Start only.**
- **Both.**
- **Context only.** The script today: an open can never be a target.

**Your words on this:** “Other liquidity zones are session opens”

| Status | Why it matters | What depends on it |
|---|---|---|
| **PARTIALLY ANSWERED** | You named opens as liquidity, but the script stores them without a direction. | S2, O4 |

### Q7c — How long is an open valid

**Question:** After price has left a session open, how long does it stay a valid level?

![V2 L3 — Session open (A) and forgotten level (B)](evidence/liquidity_investigation_v2/charts/L3_session_opens_and_forgotten_levels.png)

*V2 L3 — Session open (A) and forgotten level (B). Recorded GBPJPY prices. [Full size](evidence/liquidity_investigation_v2/charts/L3_session_opens_and_forgotten_levels.png)*

**Where to look:** V2 L3, panel **A**: the line starts at the New York open and is still not revisited at the end of the day.

**Possible readings:**

- Until price returns to it.
- Only that session, or that day.
- Another limit.

| Status | Why it matters | What depends on it |
|---|---|---|
| **UNANSWERED** | The script treats an open as used on its own first candle. | Q7b, Q8a |

## Q8. Level age

**Your earlier answer:** none yet.

### Q8a — How old may a level be

**Question:** Do old untaken levels count the same as levels from this morning?

![V2 L2 — Equal highs four days old](evidence/liquidity_investigation_v2/charts/L2_equal_highs_behind_a_short.png)

*V2 L2 — Equal highs four days old. Recorded NZDUSD prices, simulated trade. [Full size](evidence/liquidity_investigation_v2/charts/L2_equal_highs_behind_a_short.png)*

![V2 L3 — Session open (A) and forgotten level (B)](evidence/liquidity_investigation_v2/charts/L3_session_opens_and_forgotten_levels.png)

*V2 L3 — Session open (A) and forgotten level (B). Recorded GBPJPY prices. [Full size](evidence/liquidity_investigation_v2/charts/L3_session_opens_and_forgotten_levels.png)*

**Where to look:** V2 L2, panel **A**: the equal highs of 3 Dec are still untaken on 8 Dec. V2 L3, panel **B**: the daily high of 16 Dec is still untaken on 24 Dec.

**Possible readings:**

- **Yes**, until they are taken.
- **No**, there is an age after which you ignore them.
- Old levels are even stronger.

| Status | Why it matters | What depends on it |
|---|---|---|
| **UNANSWERED** | It decides which triples and targets are still on the chart. | R4a, R6c, Q9 |

### Q8b — Levels from another timeframe

**Question:** Does a level that you only see on the 4-hour chart count for a 15-minute setup?

![02B — Equal lows and higher-timeframe levels](evidence/strategy_evidence_package/charts/02B_equal_lows_higher_timeframe_levels_and_what_each_level_may_d.png)

*02B — Equal lows and higher-timeframe levels. Drawn illustration. [Full size](evidence/strategy_evidence_package/charts/02B_equal_lows_higher_timeframe_levels_and_what_each_level_may_d.png)*

**Where to look:** 02B, lower panel: **3** is a 4-hour swing high and **4** the previous week’s high. The script lets 4 start a setup, but not 3.

**Possible readings:**

- **Yes**, like a level of the setup’s own chart.
- Only as a **target**.
- **No.**

This is about which levels count. For the structural break (R1) you already ruled out higher timeframes.

| Status | Why it matters | What depends on it |
|---|---|---|
| **UNANSWERED** | It changes the list of levels. | S2, R4a, R6c |

### Q8c — Time between taking the low and leg 1

**Question:** After the low is taken, how long may price wait before leg 1 starts?

> ⚠️ **REQUIRES A NEW VISUAL EXAMPLE.** Both charts show a short wait only.

![R01 — Taking the low](evidence/strategy_evidence_package/charts/R01_taking_the_low_four_valid_ways_and_what_is_not_enough.png)

*R01 — Taking the low. Drawn illustration. [Full size](evidence/strategy_evidence_package/charts/R01_taking_the_low_four_valid_ways_and_what_is_not_enough.png)*

![06 — The level that starts a setup](evidence/strategy_evidence_package/charts/06_the_liquidity_anchor_the_reason_a_setup_may_exist.png)

*06 — The level that starts a setup. Drawn illustration. [Full size](evidence/strategy_evidence_package/charts/06_the_liquidity_anchor_the_reason_a_setup_may_exist.png)*

**Where to look:** R01, panel **A**: the low is taken at **1** and the strong move up comes two candles later. 06, panel **A**: taken at **1**, leg 1 starts at **2**. Long waits are not drawn.

**Possible readings:**

- No limit.
- A limit. The script uses 500 candles, about five trading days on a 15-minute chart.

| Status | Why it matters | What depends on it |
|---|---|---|
| **UNANSWERED** | An old grab could otherwise start a setup much later. | S3, S4 |

## Q9. Level memory

**Your earlier answer:** none yet.

### Q9 — Remember every level

**Question:** Must every untaken level be remembered until it is taken?

![V2 L3 — Session open (A) and forgotten level (B)](evidence/liquidity_investigation_v2/charts/L3_session_opens_and_forgotten_levels.png)

*V2 L3 — Session open (A) and forgotten level (B). Recorded GBPJPY prices. [Full size](evidence/liquidity_investigation_v2/charts/L3_session_opens_and_forgotten_levels.png)*

**Where to look:** V2 L3, panel **B**: the daily high of 16 Dec is untaken and lies 10.4R above the entry. The script had forgotten it, because it keeps only the newest 150 levels.

**Possible readings:**

- **Yes**, until taken, or until the age limit in Q8a.
- **No**, a limited list is fine.

| Status | Why it matters | What depends on it |
|---|---|---|
| **UNANSWERED** | A forgotten triple cannot stop a setup, and a forgotten target cannot be used. | R4a, O4 |

## Q10. Stop buffer

**Your earlier answer:** “Use a pair-sensitive buffer of approximately 0.5–3 pips maximum beyond the relevant entry high/low. … For Gold, investigate approximately: 1 pip. 5 pips. 10 pips. … Do not assume that a Gold pip is equivalent to an FX pip.”

**Already settled:** Structure plus a small extra distance, different for each pair. No hidden maximum stop.

### Q10a — How is the buffer chosen

**Question:** For one pair, how do you pick the distance between 0.5 and 3 pips?

![R13 — Six Forex buffers](evidence/strategy_evidence_package/charts/R13_forex_buffer_sizes_on_the_same_entry.png)

*R13 — Six Forex buffers. Drawn illustration. [Full size](evidence/strategy_evidence_package/charts/R13_forex_buffer_sizes_on_the_same_entry.png)*

![15F — Your trades in numbers](evidence/strategy_evidence_package/charts/15F_your_real_trades_against_the_order_rules.png)

*15F — Your trades in numbers. Numbers read from your screenshots. [Full size](evidence/strategy_evidence_package/charts/15F_your_real_trades_against_the_order_rules.png)*

**Where to look:** R13: the structure is at 1.10020. The red lines show stops with **0.5, 1, 1.5, 2, 2.5 and 3** pips. 15F, column “Stop vs zone”: your own stops lay 5.5 pips beyond, or at the edge, on the two Forex trades.

**Possible readings:**

- One **fixed** value for each pair.
- A **rule** from spread or volatility.
- **By eye**, trade by trade.

**To clarify:** your GBPNZD stop was 5.5 pips beyond the zone. That is more than your 3-pip maximum.

| Status | Why it matters | What depends on it |
|---|---|---|
| **PARTIALLY ANSWERED** | It changes every R value. | O1, O2; every result |

### Q10b — Which low carries the stop

**Question:** Is the “relevant entry low” the far edge of the entry zone?

![R11 — Stop behind the zone](evidence/strategy_evidence_package/charts/R11_stop_with_a_buffer_long.png)

*R11 — Stop behind the zone. Drawn illustration. [Full size](evidence/strategy_evidence_package/charts/R11_stop_with_a_buffer_long.png)*

![15F — Your trades in numbers](evidence/strategy_evidence_package/charts/15F_your_real_trades_against_the_order_rules.png)

*15F — Your trades in numbers. Numbers read from your screenshots. [Full size](evidence/strategy_evidence_package/charts/15F_your_real_trades_against_the_order_rules.png)*

**Where to look:** R11: **2** is the far edge of the zone, 1.10020. **1** is the lower-timeframe low inside the zone. The stop is **3**, below the far edge. 15F: all four of your stops lie at or beyond the zone.

**Possible readings:**

- **Far edge of the zone.** The finished test used this.
- **The lower-timeframe low** at 1.
- Another low. Please point to it.

**Your words on this:** “place the stop below the relevant entry low with the chosen buffer”

| Status | Why it matters | What depends on it |
|---|---|---|
| **PARTIALLY ANSWERED** | It sets the size of the risk. | O1; every R value |

### Q10c — One gold pip

**Question:** Is one gold pip $0.10 for you?

![R14 — Gold buffers](evidence/strategy_evidence_package/charts/R14_gold_buffer_sizes_on_a_real_setup.png)

*R14 — Gold buffers. Recorded gold prices. [Full size](evidence/strategy_evidence_package/charts/R14_gold_buffer_sizes_on_a_real_setup.png)*

![15F — Your trades in numbers](evidence/strategy_evidence_package/charts/15F_your_real_trades_against_the_order_rules.png)

*15F — Your trades in numbers. Numbers read from your screenshots. [Full size](evidence/strategy_evidence_package/charts/15F_your_real_trades_against_the_order_rules.png)*

**Where to look:** R14: stops for 1, 5 and 10 pips, drawn with $0.10 per pip: $0.10, $0.50 and $1.00 beyond the structure. 15F: your gold stop was about $1 beyond the zone.

**Possible readings:**

- **$0.10.** 10 pips = $1. The finished test used this.
- **$0.01** or **$1.00.**

| Status | Why it matters | What depends on it |
|---|---|---|
| **UNANSWERED** | It changes the gold buffer tenfold. | O2 for gold |

## Q11. Session clock and time zone

**Your earlier answer:** none yet.

### Q11a — Start of the day

**Question:** When does your trading day start?

> ⚠️ **REQUIRES A NEW VISUAL EXAMPLE.** No chart compares the same day under these clocks. The two charts show one clock each.

![Your own 1-minute gold chart, 9 June 2026, with your session boxes](question_images/USER_GOLD_1M_2026-06-09_session_boxes_crop.png)

*Your own 1-minute gold chart, 9 June 2026, with your session boxes. The user's screenshot, cropped only to remove the account name. [Full size](question_images/USER_GOLD_1M_2026-06-09_session_boxes_crop.png)*

![D5 — When is the level taken](evidence/liquidity_investigation_v4/charts/D5_when_has_the_level_been_taken.png)

*D5 — When is the level taken. Recorded USDCHF prices. [Full size](evidence/liquidity_investigation_v4/charts/D5_when_has_the_level_been_taken.png)*

**Where to look:** Your chart: times are UTC+1. The dashed vertical line is at 05:00, which is midnight in New York in June. D5, panel **B**: the previous-day low 0.864210 was built with days starting at 00:00 UTC.

**Possible readings:**

- **00:00 UTC.** The finished test used this.
- **Midnight New York**, like the line on your chart.
- **17:00 New York**, the usual Forex day change.
- Your **broker’s** midnight.

What the dashed line means is a reading of your picture, not your statement.

| Status | Why it matters | What depends on it |
|---|---|---|
| **UNANSWERED** | It changes the previous-day high and low on many days. | S2; D5 B; example R15A |

### Q11b — Hours of each session

**Question:** Which hours are your Asia, London and New York sessions?

> ⚠️ **REQUIRES A NEW VISUAL EXAMPLE.** Your picture shows two sessions of one morning. No chart shows New York or the script’s hours beside it.

![Your own 1-minute gold chart, 9 June 2026, with your session boxes](question_images/USER_GOLD_1M_2026-06-09_session_boxes_crop.png)

*Your own 1-minute gold chart, 9 June 2026, with your session boxes. The user's screenshot, cropped only to remove the account name. [Full size](question_images/USER_GOLD_1M_2026-06-09_session_boxes_crop.png)*

**Where to look:** Your chart, times in UTC+1: the **blue** boxes run from 01:00 to 07:00, which is 09:00 to 15:00 in Tokyo. The **orange** box starts at 08:30, which is 08:30 in London.

**Possible readings:**

- The hours of **your boxes**.
- The **script:** London and New York 08:00 to 17:00 local time; Asia 00:00 to 09:00 **Tokyo**, which is 15:00 to 24:00 UTC.
- The **usual** hours: Asia 09:00 to 18:00 Tokyo. The session study used this.

**Conflict:** the script’s Asia hours do not overlap your blue boxes at all. It looks like a typing mistake in the script. It was left unchanged.

| Status | Why it matters | What depends on it |
|---|---|---|
| **UNANSWERED** | Session highs, lows and opens depend on it. | Q7; session tables |

### Q11c — Hours you trade

**Question:** Are there hours or sessions in which you never take an entry?

![Your own 1-minute gold chart, 9 June 2026, with your session boxes](question_images/USER_GOLD_1M_2026-06-09_session_boxes_crop.png)

*Your own 1-minute gold chart, 9 June 2026, with your session boxes. The user's screenshot, cropped only to remove the account name. [Full size](question_images/USER_GOLD_1M_2026-06-09_session_boxes_crop.png)*

**Where to look:** Your chart: point to the boxes, or the gaps between them, in which you would not enter.

**Possible readings:**

- **No limit.** The finished test used this.
- **Only certain sessions.** Please name them.

| Status | Why it matters | What depends on it |
|---|---|---|
| **UNANSWERED** | It would remove setups. | Entry rules; session tables |

## Q12. Entry zone: leaving and returning

**Your earlier answer:** “Price must first leave the relevant zone. The first subsequent return to that zone consumes it. … Explain precisely how a zone is classified as having been left, and how the first subsequent return is detected.”

**Already settled:** The first return uses the zone up, even before confirmation.

### Q12a — When has price left the zone

**Question:** When has price left the zone: after one whole candle clear of it, or later?

![R04 — Zone used by the first return](evidence/strategy_evidence_package/charts/R04_the_zone_is_used_up_by_the_first_return_even_before_confirma.png)

*R04 — Zone used by the first return. Drawn illustration. [Full size](evidence/strategy_evidence_package/charts/R04_the_zone_is_used_up_by_the_first_return_even_before_confirma.png)*

![09A — What is the first return](evidence/strategy_evidence_package/charts/09A_what_counts_as_the_first_return.png)

*09A — What is the first return. Drawn illustration. [Full size](evidence/strategy_evidence_package/charts/09A_what_counts_as_the_first_return.png)*

**Where to look:** R04, panel **A**: **1** is the block. **2** is the first candle completely above it. 09A, panel **C**: the candle at **5** still overlaps the block.

**Possible readings:**

- **One closed candle** completely clear of the zone. The finished test used this.
- A **close** outside is enough, even if the wick still overlaps.
- It needs a **certain distance** or a strong move away.

The word “Left” in R04 is the test’s definition, not yours.

| Status | Why it matters | What depends on it |
|---|---|---|
| **UNANSWERED** | Too early, and the zone is used up at once. Too late, and a real return is missed. | E1; every entry |

### Q12b — What counts as the return

**Question:** Does a single wick touching the edge of the zone already use it up?

![R04 — Zone used by the first return](evidence/strategy_evidence_package/charts/R04_the_zone_is_used_up_by_the_first_return_even_before_confirma.png)

*R04 — Zone used by the first return. Drawn illustration. [Full size](evidence/strategy_evidence_package/charts/R04_the_zone_is_used_up_by_the_first_return_even_before_confirma.png)*

![09A — What is the first return](evidence/strategy_evidence_package/charts/09A_what_counts_as_the_first_return.png)

*09A — What is the first return. Drawn illustration. [Full size](evidence/strategy_evidence_package/charts/09A_what_counts_as_the_first_return.png)*

**Where to look:** R04, panel **A**: **3** is the first candle that touches the near edge again. 09A, panel **A**: **2** is the first return and **3** the later one.

**Possible readings:**

- **Yes**, any touch. The finished test used this.
- **No**, price must go deeper, or close inside.

**Your words on this:** “The zone is consumed if price touches it before the setup is confirmed”

| Status | Why it matters | What depends on it |
|---|---|---|
| **PARTIALLY ANSWERED** | It decides whether the zone is still usable later. | E1; every entry |

## Q13. Leg 2 and its break

**Your earlier answer:** “It needs to be verily obvious like probably about 15/25% or more of the price range of the first leg or so.”

**Already settled:** Leg 2 must close clearly beyond leg 1.

### Q13a — 15% or 25%

**Question:** What is the smallest break you accept: 15% of leg 1, 25%, or judged by eye?

![R03 — How clear must the break be](evidence/strategy_evidence_package/charts/R03_second_leg_the_break_must_be_clear.png)

*R03 — How clear must the break be. Drawn illustration. [Full size](evidence/strategy_evidence_package/charts/R03_second_leg_the_break_must_be_clear.png)*

**Where to look:** R03: panel **A** breaks by 34%. Panel **C** is just over 15%. The lines mark 15% and 25% of leg 1.

**Possible readings:**

- **15%.** The finished test used this.
- **25%.**
- **By eye.** Then more examples are needed.

| Status | Why it matters | What depends on it |
|---|---|---|
| **PARTIALLY ANSWERED** | Breaks between 15% and 25% are in or out. | S5; number of setups |

### Q13b — Close exactly on the level

**Question:** A candle closes exactly on the leg 1 high. Is that a break?

![R02 — Wick break and close on the level](evidence/strategy_evidence_package/charts/R02_second_leg_a_wick_alone_is_not_a_break.png)

*R02 — Wick break and close on the level. Drawn illustration. [Full size](evidence/strategy_evidence_package/charts/R02_second_leg_a_wick_alone_is_not_a_break.png)*

**Where to look:** R02, panel **C**: candle **5** closes at 48.0, and the level is 48.0.

**Possible readings:**

- **No.** Equal is not beyond. The finished test used this.
- **Yes.**

If Q13a asks for 15% or 25%, this case fails anyway for leg 2. It then matters only for other levels.

| Status | Why it matters | What depends on it |
|---|---|---|
| **UNANSWERED** | A small point, but a program needs it. | S5 |

### Q13c — Old high never broken

**Question:** Can leg 1 supply the entry when the last high of the down-move was never broken?

> ⚠️ **REQUIRES A NEW VISUAL EXAMPLE.** In R16 F no structure breaks at all. A case with only a small inside break is not drawn.

![R16 — When leg 2 supplies the entry](evidence/strategy_evidence_package/charts/R16_when_leg_2_supplies_the_entry.png)

*R16 — When leg 2 supplies the entry. Drawn illustration. [Full size](evidence/strategy_evidence_package/charts/R16_when_leg_2_supplies_the_entry.png)*

![05A — Which candles break structure](evidence/strategy_evidence_package/charts/05A_break_of_structure_which_candles_count.png)

*05A — Which candles break structure. Drawn illustration. [Full size](evidence/strategy_evidence_package/charts/05A_break_of_structure_which_candles_count.png)*

**Where to look:** R16, panel **F**: leg 2 passes leg 1, but not the dashed “last high of the down-move” (**6**). The chart says rejected. 05A, panel **D**: breaking that last high is what counts.

**Possible readings:**

- **No.** That high must break.
- **Yes**, a smaller inside break is enough. The script’s documents allow this.

**Your words on this:** “breaks a significant high/low afterwards then the setup is very very valid”

| Status | Why it matters | What depends on it |
|---|---|---|
| **PARTIALLY ANSWERED** | It decides whether such setups exist. | S6, S8 |

### Q13d — Clear break on the 1-minute chart

**Question:** Must the small pattern on the entry timeframe also break by 15% or 25%?

> ⚠️ **REQUIRES A NEW VISUAL EXAMPLE.** No chart shows the limit on the 1-minute pattern.

![R03 — How clear must the break be](evidence/strategy_evidence_package/charts/R03_second_leg_the_break_must_be_clear.png)

*R03 — How clear must the break be. Drawn illustration. [Full size](evidence/strategy_evidence_package/charts/R03_second_leg_the_break_must_be_clear.png)*

**Where to look:** R03 shows the limit on the 15-minute chart. Its note “Entry timeframe” says the finished test used the same limit on the 1-minute chart.

**Possible readings:**

- **Yes**, the same limit. The finished test used this.
- **No**, any close beyond is enough there.

| Status | Why it matters | What depends on it |
|---|---|---|
| **UNANSWERED** | It decides how many entries are confirmed. | E5, S5 |

### Q13e — Too far

**Question:** How far may price travel with extra legs before you drop the idea?

![15E — Your USDCAD example](evidence/strategy_evidence_package/charts/15E_your_last_example_extra_legs_do_not_cancel_the_idea.png)

*15E — Your USDCAD example. The user's own screenshot, with markings added. [Full size](evidence/strategy_evidence_package/charts/15E_your_last_example_extra_legs_do_not_cancel_the_idea.png)*

**Where to look:** 15E, your USDCAD chart: **1** and **2** are the extra lows, **3** is the return up, **4** the move down.

**Possible readings:**

- No limit. The finished test used only the 300-candle life of a setup.
- A limit in **distance**, for example against leg 1.
- A limit in **time**.

**Your words on this:** “Extra legs do not automatically cancel the setup while price has not moved too far.”

| Status | Why it matters | What depends on it |
|---|---|---|
| **PARTIALLY ANSWERED** | You said extra legs are fine while price has not gone far. “Far” has no measure. | O7 |

## Q14. Pullback and source of the entry

**Your earlier answer:** “75% retest is an invalidation for me for the first leg. … I meant the entire move from the low to the high.”

**Already settled:** 75% ends leg 1’s zone only. Leg 2 supplies the entry when leg 1 has no imbalance and one more condition holds.

### Q14a — 75% and leg 1 has an imbalance

**Question:** The pullback reaches 75% and leg 1 has an imbalance. Is there no entry at all?

![R17 — The 75% limit](evidence/strategy_evidence_package/charts/R17_a_pullback_of_75_or_more_ends_leg_1.png)

*R17 — The 75% limit. Drawn illustration. [Full size](evidence/strategy_evidence_package/charts/R17_a_pullback_of_75_or_more_ends_leg_1.png)*

![R18 — Exactly 70%, 70.3% and 75%](evidence/strategy_evidence_package/charts/R18_leg_1_has_an_imbalance_only_leg_2_breaks_the_old_high.png)

*R18 — Exactly 70%, 70.3% and 75%. Drawn illustration. [Full size](evidence/strategy_evidence_package/charts/R18_leg_1_has_an_imbalance_only_leg_2_breaks_the_old_high.png)*

**Where to look:** R17, panel **B**: the pullback passes 75% at **2**. R18, panel **C**: exactly 75%, and the block was never touched.

**Possible readings:**

- **No entry.** Leg 1 is finished and leg 2 is not allowed. The finished test used this.
- **Leg 2** may supply the entry after all.

**Your words on this:** “Only leg 1’s zone”

| Status | Why it matters | What depends on it |
|---|---|---|
| **PARTIALLY ANSWERED** | It is what your two rules give together, but you never said it directly. | S9, S10 |

### Q14b — Wick or close for 70% and 75%

**Question:** Does a wick that reaches 70% or 75% count, or only a close?

![R17 — The 75% limit](evidence/strategy_evidence_package/charts/R17_a_pullback_of_75_or_more_ends_leg_1.png)

*R17 — The 75% limit. Drawn illustration. [Full size](evidence/strategy_evidence_package/charts/R17_a_pullback_of_75_or_more_ends_leg_1.png)*

**Where to look:** R17: the lines at 0%, 75% and 100%. In panel **B** the lowest point of the pullback is marked **2**.

**Possible readings:**

- **Wick counts.** The finished test used this.
- **Only a close** counts.

| Status | Why it matters | What depends on it |
|---|---|---|
| **UNANSWERED** | A single wick can end leg 1. | S9, S10 |

### Q14c — 75% on the entry timeframe

**Question:** Does the 75% rule also apply to the small pattern on the 1-minute chart?

> ⚠️ **REQUIRES A NEW VISUAL EXAMPLE.** No chart shows a 75% pullback inside the 1-minute pattern.

![R17 — The 75% limit](evidence/strategy_evidence_package/charts/R17_a_pullback_of_75_or_more_ends_leg_1.png)

*R17 — The 75% limit. Drawn illustration. [Full size](evidence/strategy_evidence_package/charts/R17_a_pullback_of_75_or_more_ends_leg_1.png)*

**Where to look:** R17 shows the rule on the 15-minute chart only. The note “Entry timeframe” says it was not applied there.

**Possible readings:**

- **No**, only on the setup chart. The finished test used this.
- **Yes**, on both.

| Status | Why it matters | What depends on it |
|---|---|---|
| **UNANSWERED** | It would remove some confirmations. | E5, S9 |

### Q14d — Very small imbalance in leg 1

**Question:** Does a very small imbalance in leg 1 still count as an imbalance?

> ⚠️ **REQUIRES A NEW VISUAL EXAMPLE.** The chart shows a clear imbalance and none, but not a tiny one.

![R16 — When leg 2 supplies the entry](evidence/strategy_evidence_package/charts/R16_when_leg_2_supplies_the_entry.png)

*R16 — When leg 2 supplies the entry. Drawn illustration. [Full size](evidence/strategy_evidence_package/charts/R16_when_leg_2_supplies_the_entry.png)*

**Where to look:** R16, panel **E**: leg 1 has a clear imbalance at **5**, so leg 2 is not used. Panel **A**: no imbalance at **1**. A tiny one is not drawn.

**Possible readings:**

- **Yes**, any size. The finished test used this.
- **No**, tiny ones are ignored.

| Status | Why it matters | What depends on it |
|---|---|---|
| **UNANSWERED** | It switches the entry from leg 1 to leg 2. | S10 |

## Q15. Entry price

**Your earlier answer:** “Prefer a valid order block. … Prefer an imbalance containing a strong order block. … Prefer its end. Its midpoint may be used where the imbalance is relatively narrow. Do not automatically use its beginning.”

**Already settled:** Block first. Otherwise the end of the imbalance, or the middle when it is narrow. Never the beginning.

### Q15a — Edge or deeper

**Question:** Do you enter at the edge of the block, or deeper inside?

![R06 — Entry at the edge of the block](evidence/strategy_evidence_package/charts/R06_entry_at_a_valid_order_block.png)

*R06 — Entry at the edge of the block. Drawn illustration. [Full size](evidence/strategy_evidence_package/charts/R06_entry_at_a_valid_order_block.png)*

![15C — Your gold trade](evidence/strategy_evidence_package/charts/15C_your_examples_3_and_4_two_legs_on_15m_entry_on_1m.png)

*15C — Your gold trade. The user's own screenshot, with markings added. [Full size](evidence/strategy_evidence_package/charts/15C_your_examples_3_and_4_two_legs_on_15m_entry_on_1m.png)*

![15F — Your trades in numbers](evidence/strategy_evidence_package/charts/15F_your_real_trades_against_the_order_rules.png)

*15F — Your trades in numbers. Numbers read from your screenshots. [Full size](evidence/strategy_evidence_package/charts/15F_your_real_trades_against_the_order_rules.png)*

**Where to look:** R06, panel **A**: entry at the top edge. 15C, your gold trade: **5** is your entry at 4,317.86, about 40% inside the zone. 15F: your other trades entered at the edge.

**Possible readings:**

- **Edge.** The finished test used this.
- **Deeper**, for example the middle line you draw.
- It depends. Please say on what.

| Status | Why it matters | What depends on it |
|---|---|---|
| **UNANSWERED** | Deeper gives a smaller risk, but fewer fills. | E3; every R value |

### Q15b — Narrow imbalance

**Question:** When is an imbalance narrow enough to enter at its middle?

![R08 — Narrow and wide imbalance](evidence/strategy_evidence_package/charts/R08_entry_at_the_midpoint_of_a_narrow_imbalance.png)

*R08 — Narrow and wide imbalance. Drawn illustration. [Full size](evidence/strategy_evidence_package/charts/R08_entry_at_the_midpoint_of_a_narrow_imbalance.png)*

**Where to look:** R08: panel **A** is 2.8 pips high and uses the middle. Panel **B** is 15.7 pips high and uses the end.

**Possible readings:**

- A limit from volatility. The finished test used half of ATR(14).
- A limit in pips.
- By eye.

**Your words on this:** “Its midpoint may be used where the imbalance is relatively narrow.”

| Status | Why it matters | What depends on it |
|---|---|---|
| **UNANSWERED** | It decides the entry price. | E4 |

### Q15c — Strong block

**Question:** What makes an order block strong?

![R09 — Strong block and imbalance](evidence/strategy_evidence_package/charts/R09_a_strong_order_block_inside_the_imbalance.png)

*R09 — Strong block and imbalance. Drawn illustration. [Full size](evidence/strategy_evidence_package/charts/R09_a_strong_order_block_inside_the_imbalance.png)*

**Where to look:** R09, panel **A**: **1** is the block and **2** the strong candle after it. Panels **B** and **C** show a block that touches the imbalance, and one that does not.

**Possible readings:**

- A **strong move** right after it. The finished test used a displacement candle within three candles.
- Its **overlap** with the imbalance.
- Something else you look for.

**Your words on this:** “Prefer an imbalance containing a strong order block.”

| Status | Why it matters | What depends on it |
|---|---|---|
| **UNANSWERED** | It is your best case, so it needs a clear meaning. | E3 |

## Q16. Trend filter, repeats and scalps

**Your earlier answer:** “Do not silently disable the trend filter or change its timeframe just to make test setups appear.”

**Already settled:** Timeframe pairs are fixed: 4h → 15m/30m, and 1h/30m/15m → 1m to 5m.

### Q16a — Trend filter for 4h setups

**Question:** Should a 4-hour setup be checked against the daily trend, or against no trend at all?

![01C — Timeframe pairs](evidence/strategy_evidence_package/charts/01C_which_timeframes_go_together.png)

*01C — Timeframe pairs. Diagram. [Full size](evidence/strategy_evidence_package/charts/01C_which_timeframes_go_together.png)*

![01B — 4h trend filter refuses a 15m setup](evidence/strategy_evidence_package/charts/01B_same_15_minute_setup_rejected_by_a_strong_4_hour_downtrend.png)

*01B — 4h trend filter refuses a 15m setup. Drawn illustration. [Full size](evidence/strategy_evidence_package/charts/01B_same_15_minute_setup_rejected_by_a_strong_4_hour_downtrend.png)*

**Where to look:** 01C, first table row: a 4-hour chart cannot use the 4-hour filter. 01B: how the 4-hour filter refuses a complete 15-minute setup at **4**.

**Possible readings:**

- **Daily** filter. The finished test used this.
- **No** filter for 4-hour setups.
- Another timeframe.

| Status | Why it matters | What depends on it |
|---|---|---|
| **UNANSWERED** | With the script’s default every 4-hour setup is refused. | S12; all 4h setups |

### Q16b — One level, several setups

**Question:** May one taken low start more than one setup?

![13C — Refused at the entry stage](evidence/strategy_evidence_package/charts/13C_rejected_the_entry_stage.png)

*13C — Refused at the entry stage. Drawn illustration. [Full size](evidence/strategy_evidence_package/charts/13C_rejected_the_entry_stage.png)*

![06 — The level that starts a setup](evidence/strategy_evidence_package/charts/06_the_liquidity_anchor_the_reason_a_setup_may_exist.png)

*06 — The level that starts a setup. Drawn illustration. [Full size](evidence/strategy_evidence_package/charts/06_the_liquidity_anchor_the_reason_a_setup_may_exist.png)*

**Where to look:** 13C, panel **D**: after the first plan at **3**, a second visit at **4** is ignored. The note “one sweep, two setups” describes the open case. 06 shows the level that starts a setup at **1**.

**Possible readings:**

- **Yes.** The script and the finished test allow it.
- **No**, one setup for each taken level.

| Status | Why it matters | What depends on it |
|---|---|---|
| **UNANSWERED** | It can produce related trades from one event. | S2, O6 |

### Q16c — Countertrend scalp stop

**Question:** When the normal stop lies on the wrong side of the entry, may it go behind the block instead?

![10D — Countertrend scalp stop](evidence/strategy_evidence_package/charts/10D_countertrend_scalp_stop_behind_the_zone.png)

*10D — Countertrend scalp stop. Drawn illustration. [Full size](evidence/strategy_evidence_package/charts/10D_countertrend_scalp_stop_behind_the_zone.png)*

**Where to look:** 10D, panel **A**: **1** is the normal stop level, above the entry. **2** is the stop behind the block. Panel **B**: the script’s own rule gives an impossible stop at **3**.

**Possible readings:**

- **Yes**, behind the block plus the buffer. The finished test used this.
- **No**, skip the trade.

| Status | Why it matters | What depends on it |
|---|---|---|
| **UNANSWERED** | Without it most scalps are impossible. | O5 |

# Part D. Only if an EA is ever authorised

Do not ask these now. No EA work is authorised.

## Order life

**Question:** How long may an unfilled order wait?

![15D — Your GBPNZD trade](evidence/strategy_evidence_package/charts/15D_your_example_5_liquidity_grab_down_then_two_legs_up.png)

*15D — Your GBPNZD trade. The user's own screenshot, with markings added. [Full size](evidence/strategy_evidence_package/charts/15D_your_example_5_liquidity_grab_down_then_two_legs_up.png)*

**Where to look:** 15D, your GBPNZD trade: **7** is an order that price never reached before going to the target.

**Status: UNANSWERED.** No order-life rule exists.

## Other order questions

**REQUIRE A NEW VISUAL EXAMPLE, or are not visual.** No chart in the archive shows them.

- Order type (limit, stop or market)
- What happens to the rest after the partial: stop to break-even, trailing, or unchanged
- Risk for each trade
- Limits for each day, pair and currency
- Holding over the weekend
- Two pairs signalling together
- Spread on short stops
- Time zone of the broker’s server

Details: [MT5 preparation](evidence/strategy_evidence_package/7_MT5_EA_PREPARATION.md), a specification only.

# Part E. Worked example, no question open

## R15A. The worked example

![R15A](evidence/liquidity_investigation_v4/charts/L1_r15a_under_version_4.png)

USDCHF long, 24 December 2026, times UTC. Recorded prices, **simulated** trade. Entry 0.864575, stop 0.86391, filled 13:03, stopped 13:34 (−1.14R). Event log `USDCHF.15_1.p.1793145600000.1798156800000.json`, setup 50, zone 97.

| Question | Current answer (version 4) | Label |
|---|---|---|
| Was the previous day's low (0.86421) taken? | **Yes.** It is panel B of D5, which the user accepted | USER-CONFIRMED |
| Did that low start this setup? | Likely. It is the newest important low taken before leg 1 | **Reconstructed from prices. The log does not name it** |
| Were the equal lows (04:30 at 0.863615; 06:00 and 07:00 at 0.863625) established? | **No**, under 20 and under 50 candles: both use the high 0.8674, which was not broken | VERIFIED on recorded prices |
| Does the untaken-triple rule invalidate the setup? | **No**, because the lows were not established | Follows |
| When were the lows taken? | 14:09, after the stop | VERIFIED on recorded prices |

**SUPERSEDED readings:** "the liquidity rule refuses this trade" (evidence package, V1) and "the start is conditional" (V3). The title inside the older chart R15A still says "refuses". The loss proves nothing about any rule.

# Not to be asked

| Old question | Why not |
|---|---|
| How near may untouched equal lows lie below a long? | SUPERSEDED. You withdrew the distance filter |
| Do session opens and daily lows also forbid an entry? | SUPERSEDED for the same reason |
| May an imbalance without a block give an entry? | Answered: “An imbalance without an order block can still qualify” |

Original list with its numbers: [3_OPEN_QUESTIONS](evidence/strategy_evidence_package/3_OPEN_QUESTIONS.md). Source of every chart and its hash: [image register](05_CHART_INDEX.md).

# Answers log

Write each new answer here, word for word, before the next question is asked.

| Date | ID | Chart shown | The user’s exact words | Meaning agreed with the user | New status |
|---|---|---|---|---|---|
| – | – | – | No new answers yet | – | – |
