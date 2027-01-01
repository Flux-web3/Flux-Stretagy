# Decisions and open questions

Part A: what the user confirmed. Part B: the six chart decisions and R15A. Part C: the register of everything still open.

**All six chart questions have an answer. That does not make every operational rule final.** For each, Part B says what is settled and what is not. Do not ask the answered questions again; ask only what stands under "Decision needed".

# Part A. Confirmed by the user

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

# Part B. The six chart decisions (version 4)

The charts are the originals, unchanged. Text and letters are as the user saw them.

## D1. Structural break

![D1](evidence/liquidity_investigation_v4/charts/D1_which_range_must_break.png)

**The user's answer:** "I select point A on the chart. Use the 50-candle swing structure on the same timeframe as the reference for the longer-term structural break. Do not substitute a higher-timeframe swing or previous-day/week/month level…"

**The two halves do not match.** In the printed chart, point a is the **20-candle** low.

| USDCHF 15m, equal highs of 19 Nov 2026 (0.84441 and 0.844425) | Price | First wick | First close |
|---|---|---|---|
| Small 3-candle swing (ruled out) | 0.843655 | Broken 20 Nov 00:30 | – |
| **Point a: 20-candle low** | 0.841745 | 20 Nov 05:00 | 20 Nov 06:30 |
| **Points c and d: 50-candle low** | 0.837695 | 20 Nov 13:15 (c) | 24 Nov 12:15 (d) |
| Previous day's low (ruled out as a stand-in) | 0.84002 | Broken 20 Nov 13:00 | – |

| If the reference is … | Consequence |
|---|---|
| 20-candle swing | Levels are established sooner. D2 **is** established, as the user treats it |
| 50-candle swing | Later and fewer levels. D2 is **not** established before its sweep |

**Settled:** same timeframe; not the local swing; no higher-timeframe or calendar level.
**Decision needed (R1):** 20-candle low at point a, or 50-candle low? If 50: wick (c) or close (d), and should D2 still count? **Nobody may choose this for the user.** Version 4's text follows "50"; that is a reading, not a settled rule.

## D2. Visit counting

![D2](evidence/liquidity_investigation_v4/charts/D2_how_are_the_visits_counted.png)

**The user's answer:** "My answer is: **2, 3, 3, while 5 is the sweep**. … Do not reinterpret these as four independent completed sweeps."

| Event | USDCHF | Price | Number given | Reading, **not confirmed** |
|---|---|---|---|---|
| 1 | 27 Oct 2026 07:45 | 0.827575 | – | First occurrence |
| 2 | 28 Oct 18:45 | 0.82763 | 2 | Double low |
| 3 | 28 Oct 20:45 | 0.82757 | 3 | Triple low |
| 4 | 28 Oct 22:00 | 0.82761 | 3 | Still the same triple |
| 5 | 28 Oct 23:30 | low 0.82743, close 0.82761 | sweep | The level is taken |

| Structure | In D2 | Established before the sweep? |
|---|---|---|
| 20 candles | High 0.8284 broken 27 Oct 09:00, after the first visit | **Yes** |
| 50 candles | High 0.8256 was already broken on 26 Oct 07:30, the day **before** the first visit. The next one, 0.831325, broke only on 11 Nov 13:45 | **No** |

**Settled:** one sweep, event 5. The number of visits is not fixed.
**Decision needed (R2):** is the reading in the last column right, yes or no?

## D3. Clearing the zone

![D3](evidence/liquidity_investigation_v4/charts/D3_line_zone_or_average.png)

**The user's answer:** "**Everything must be cleared.** A partial penetration … is not sufficient."

The 20:45 candle went 0.05 pips beyond the furthest earlier wick, yet the user counts it as a visit. So "beyond by any amount" does not describe the user's view.

| Way to draw the edge | 20:45 candle | 23:30 candle | Agrees with the user's count? |
|---|---|---|---|
| Average line, 0.8276025 (source) | Taken | Taken | No |
| Furthest wick, any amount beyond | Taken by 0.05 pips | Taken | No |
| Furthest wick, and prices within 0.10 ATR (0.55 to 0.75 pips here) are the same position | Visit | Taken | Yes. **Candidate only, not confirmed** |

**Settled:** the whole zone, not a line; partial is not enough.
**Decision needed (R3):** may prices within 0.10 ATR count as the same position, so that only a move beyond that clears the zone? If not, how does the user tell them apart?

## D4. Untaken triple

![D4](evidence/liquidity_investigation_v4/charts/D4_which_setups_must_wait_for_a_triple.png)

**The user's answer:** "**No, a subsequent setup should not proceed while the relevant triple liquidity remains untaken.** The setup should be considered invalidated because the remaining triple liquidity creates excessive risk."

**Settled:** a relevant, established, untaken triple invalidates a later setup, even one with its own valid trigger. This is about order and risk. It is not the withdrawn distance filter.
**Decision needed (R4):** what is "relevant"? Every triple on the side of the stop, however old or far? Does age or distance matter? Other evidence? And what if a triple becomes established after the setup but before the entry? **Do not bring back the 1R limit or any distance filter as a default.**

D4 is drawn by hand. It is not a recorded market.

## D5. When the level is taken

![D5](evidence/liquidity_investigation_v4/charts/D5_when_has_the_level_been_taken.png)

**The user's answer:** "My answer is **A, B and C**."

| Panel | USDCHF | Accepted? | Still open |
|---|---|---|---|
| A. Wick that closes back | 28 Oct 2026 | Yes | – |
| B. Strong close, then two more: 0.86414, 0.863915, 0.863895 below 0.86421 | 24 Dec 2026 | Yes | Would candle 1 alone be enough? |
| C. Four small closes: 0.85314, 0.85333, 0.85331, 0.85309 above 0.853045 | 4 Dec 2026 | Yes | Would candle 2 or 3 be enough? |

**Decision needed (R5):** those two questions. For equal levels "beyond" means beyond the whole zone (D3). No numbers for "significant" or "multiple" exist yet.

## D6. Target

![D6](evidence/liquidity_investigation_v4/charts/D6_which_target_would_you_choose.png)

**The user's answer:** "A is for partial profit-taking when price reaches 1:3 risk/reward (3R). B represents equal highs as a liquidity target. The remaining levels are potential targets along the way, depending on how strong the liquidity is. Do not automatically select the nearest target. Do not assume B must always be the final target."

**The words and the printed letters do not match.**

| Mark in the chart (USDCHF long, 24 Dec 2026, entry 0.864575, stop 0.86391) | Price | R |
|---|---|---|
| A (the pair the source calls equal highs) | 0.865882 | **2.0R, not 3R** |
| Green line, **no letter** | 0.866570 | **3R** |
| B (source: previous day's high and swing high) | 0.867400 | 4.2R |
| C | 0.869425 | 7.3R |
| D | 0.870305 | 8.6R |
| E (what the source would choose) | 0.871893 | 11.0R |
| F | 0.873850 | 13.9R |
| G | 0.874240 | 14.5R |

**Settled:** a partial exit belongs to the plan; the final target depends on the strength of the liquidity; neither the nearest level nor B is automatic.
**Decision needed (R6):**
- Is the partial at 3R (the words) or at A (the letter)?
- How much is closed there? **"Half" was only a test assumption. Neither the source nor the user gives a size.**
- What makes liquidity strong?
- One final target, or several stages?
- May the final target lie below 10R?
- How to choose when several targets qualify?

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

# Part C. Open decision register

## From version 4: needed before any test

| ID | Question | Chart | Blocks |
|---|---|---|---|
| **R1** | 20- or 50-candle structure; wick or close; does D2 count? | D1, D2 | Establishment, and with it R4 |
| **R2** | Is event 2 a double, 3 a triple, 4 the same triple? | D2 | What a triple is |
| **R3** | Where is the outer edge; is 0.10 ATR the same position? | D3 | Every sweep of equal levels |
| **R4** | Which untaken triple is relevant? | D4 | Which setups survive |
| **R5** | After which candle are B and C complete? | D5 | Every close-based sweep |
| **R6** | Partial at 3R or at A; size; strength; stages; below 10R; several targets | D6 | Exits and every result |
| 7 | Session highs, lows and opens: may they start a setup? How long is an open valid? | [L3](evidence/liquidity_investigation_v2/charts/L3_session_opens_and_forgotten_levels.png) | Starts, targets |
| 8 | How old may a level be? Do levels from other charts count? | – | R4 |
| 9 | Remember every untaken level instead of the newest 150 records? | [L3](evidence/liquidity_investigation_v2/charts/L3_session_opens_and_forgotten_levels.png) | A forgotten triple cannot invalidate anything |
| 10 | Stop buffer: fixed, by eye, or a rule? | [R13](evidence/strategy_evidence_package/charts/R13_forex_buffer_sizes_on_the_same_entry.png) | Every R value |
| 11 | When does the day start, and when do sessions run? | – | Previous-day levels |

## Assumed in the finished test, still to be confirmed

| Question | Used in the test |
|---|---|
| What exactly is "price left the zone"? | One closed setup candle fully clear of it |
| Significant candle; several closes | 1 × ATR(14) and 65%; 3 in a row |
| One small close beyond, then recovery: a grab? | No |
| Clear break: 15% or 25%? | 15% |
| Narrow imbalance; strong block | 0.5 × ATR(14); a displacement candle within three candles |
| Pullback reaches 75% while leg 1 has an imbalance: no entry? | No entry |
| How far is "too far" for extra legs? | No limit. Only the 300-candle life |
| Entry at the block's edge, or deeper? | Edge |
| One gold pip = $0.10? | Yes |
| Trend filter for 4h setups | Daily |
| May one taken level start several setups? | Yes, as in the source |
| Asia session: the source says 00:00–09:00 **Tokyo**, which is 15:00–24:00 UTC. Was UTC meant? | Left unchanged, reported as a suspected mistake |
| Countertrend scalp stop | The zone's level when the 1-minute stop is on the wrong side |

Full list with charts: [3_OPEN_QUESTIONS](evidence/strategy_evidence_package/3_OPEN_QUESTIONS.md). Questions 17 and 19 there are SUPERSEDED.

## Needed only if an EA is ever authorised

Order type and life; partial size and what happens to the rest; risk per trade; limits per day, pair and currency; weekend holding; spread on short stops; server time zone. See [MT5 preparation](evidence/strategy_evidence_package/7_MT5_EA_PREPARATION.md), a specification only.

## How to settle these

Show the chart, quote the user's own words, give the readings and their consequences, and ask **one** short question. Never pick the reading that gives better results.
