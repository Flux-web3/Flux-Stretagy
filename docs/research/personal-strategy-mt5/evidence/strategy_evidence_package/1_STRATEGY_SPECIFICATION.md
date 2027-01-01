# Strategy specification

This is the strategy as you described it. Every rule has the same ten lines. The canonical Pine Script has **not** been changed; the rules run in a separate research copy. The decision not to build an EA stands.

**The strategy in seven steps (long; a short is the mirror)**

1. Price takes an important old low: a wick, one significant close below, or several closes below.
2. Leg 1 goes up. A higher low forms. Leg 2 goes up.
3. Leg 2 closes clearly above leg 1, and one of the legs closes above the last high of the down-move.
4. The entry zone comes from leg 1, or from leg 2 when leg 1 has no imbalance and, in addition, the pullback was over 70% of leg 1 or only leg 2 broke the old high.
5. Price comes back to the zone for the first time.
6. The entry timeframe shows the same story in small.
7. Entry at the block edge or the end of the imbalance. Stop behind the structure plus a small buffer.

Test names refer to `research/tests.py` and `research/acheck.py`. Every test also runs as a mirrored short, except the older ones in `acheck.py`.

## Part 1: the setup

### S1 · Timeframe pairs

| | |
|---|---|
| **Rule** | The two-leg move is read on the setup timeframe. The entry timeframe only confirms and times the entry. |
| **Long** | 4h with 15m or 30m. 1h, 30m or 15m with 1m to 5m. |
| **Short** | Same. |
| **Where it comes from** | "4h higher time frame to take entries at 15/30m … 1h/30m/15m higher tf to take trades at 1-5m" |
| **Valid example** | A 15m setup confirmed on 1m. |
| **Refused example** | An entry timeframe equal to or above the setup timeframe is refused. |
| **Charts** | [01A](charts/01A_how_the_three_timeframes_work_together.png) [01C](charts/01C_which_timeframes_go_together.png) |
| **Tests that must pass** | ok on 15/1, 30/1, 30/5, 1h/5m, 4h/15m, 4h/30m |
| **Tests that must refuse** | – |
| **Status** | Confirmed by you |

### S2 · Which lows and highs matter

| | |
|---|---|
| **Rule** | A setup needs an important level: 20- or 50-candle swing, previous day, week or month, 52-week extreme. Whether taking equal lows or a session level alone may also start a setup is UNRESOLVED; the tests say no. |
| **Long** | The low side of these levels. |
| **Short** | The high side. |
| **Where it comes from** | Source documents (ADR-021), unchanged |
| **Valid example** | Previous day low taken. |
| **Refused example** | Only a session low taken. |
| **Charts** | [02A](charts/02A_liquidity_references_on_the_chart.png) [02B](charts/02B_equal_lows_higher_timeframe_levels_and_what_each_level_may_d.png) [06](charts/06_the_liquidity_anchor_the_reason_a_setup_may_exist.png) |
| **Tests that must pass** | n_context, long, ok |
| **Tests that must refuse** | – |
| **Status** | Source rule. You named equal lows, session opens and daily highs and lows as liquidity; whether each may start a setup is open |

### S3 · Taking the low (high)

| | |
|---|---|
| **Rule** | The level can be taken in three ways: a wick beyond that closes back; one significant candle that closes beyond; several candles in a row that close beyond. A retest afterwards is allowed, not required. A deeper low later does not cancel it. |
| **Long** | Price goes below the old low. |
| **Short** | Price goes above the old high. |
| **Where it comes from** | "It can be a significant liquidity grab, it can be a break of that actual low, it can be a break of the low then a retest to reversal … a little candle break below is not enough." |
| **Valid example** | Wick of any size. One candle with a big body closing below. Three small closes below. |
| **Refused example** | One or two small closes below. A low that stops above the level. |
| **Charts** | [R01](charts/R01_taking_the_low_four_valid_ways_and_what_is_not_enough.png) [03A](charts/03A_what_counts_as_a_liquidity_grab.png) [03B](charts/03B_the_bearish_mirror_and_what_happens_to_a_sweep_zone_afterwar.png) |
| **Tests that must pass** | ok, closebreak, three, retestlow, deeper |
| **Tests that must refuse** | little, two, nosweep |
| **Status** | Confirmed by you. "Significant" = body at least 1 × ATR(14) and 65% of the candle, and "several" = 3 closes, are my numbers. UNRESOLVED: one small close that recovers on the next candle; its refusal in the tests is a research assumption |

### S4 · Two legs

| | |
|---|---|
| **Rule** | After the low is taken: leg 1 up, a higher low, leg 2 up. The setup is known three candles after the end of leg 2. |
| **Long** | Low, high, higher low, higher high. |
| **Short** | High, low, lower high, lower low. |
| **Where it comes from** | "as long as the two leg setup plays out" |
| **Valid example** | Higher low holds. |
| **Refused example** | The pullback goes below the first low. |
| **Charts** | [05B](charts/05B_where_and_when_the_break_must_happen.png) [11A](charts/11A_complete_long_setup_step_by_step_15_minute_chart.png) [12A](charts/12A_complete_short_setup_step_by_step_15_minute_chart.png) [13B](charts/13B_rejected_the_setup_breaks_or_is_blocked.png) |
| **Tests that must pass** | ok, long |
| **Tests that must refuse** | p2low |
| **Status** | Confirmed by you |

### S5 · Leg 2 must break clearly

| | |
|---|---|
| **Rule** | Leg 2 needs a candle close beyond the end of leg 1. The best close must be beyond it by at least 15% of the height of leg 1. A wick does not count. |
| **Long** | Close above the leg 1 high. |
| **Short** | Close below the leg 1 low. |
| **Where it comes from** | "It needs to be verily obvious like probably about 15/25% or more of the price range of the first leg" |
| **Valid example** | 15.1% beyond. |
| **Refused example** | 14.9% beyond. A wick that closes back. A close exactly on the level. |
| **Charts** | [R02](charts/R02_second_leg_a_wick_alone_is_not_a_break.png) [R03](charts/R03_second_leg_the_break_must_be_clear.png) |
| **Tests that must pass** | share151, share249 |
| **Tests that must refuse** | share149, wickonly, closeeq, closejust |
| **Status** | Confirmed by you. 15% is the lower end of your range; 25% is reported beside it |

### S6 · Break of a significant high (low)

| | |
|---|---|
| **Rule** | One of the legs must break structure: a documented break of structure, or a close beyond the last high (low) of the move before the grab. |
| **Long** | Close above the last high of the down-move. |
| **Short** | Close below the last low of the up-move. |
| **Where it comes from** | "breaks a significant high/low afterwards then the setup is very very valid"; "Last high of the down-move" |
| **Valid example** | Leg 2 closes above that high. |
| **Refused example** | Neither leg closes above it. |
| **Charts** | [05A](charts/05A_break_of_structure_which_candles_count.png) [05B](charts/05B_where_and_when_the_break_must_happen.png) [13A](charts/13A_rejected_the_ingredients_are_missing.png) [R16](charts/R16_when_leg_2_supplies_the_entry.png) |
| **Tests that must pass** | ok, downA, optB2 |
| **Tests that must refuse** | bflat |
| **Status** | Confirmed by you. Replaces D-23, which refused this break when it was a change of character |

### S7 · Momentum

| | |
|---|---|
| **Rule** | The leg that supplies the entry shows strength: a displacement candle or a three-candle imbalance. |
| **Long** | Bullish candle or gap. |
| **Short** | Bearish candle or gap. |
| **Where it comes from** | Source rule, unchanged |
| **Valid example** | A large candle, or a gap. |
| **Refused example** | Small overlapping candles in both legs. |
| **Charts** | [04](charts/04_momentum_a_displacement_candle_or_a_3_candle_gap.png) |
| **Tests that must pass** | long, fvgonly |
| **Tests that must refuse** | n_nomom, optB2weak |
| **Status** | Source rule, not disputed |

### S8 · Option A: entry from leg 1

| | |
|---|---|
| **Rule** | When leg 1 has momentum, its order block and imbalance supply the entry. |
| **Long** | Leg 1 up. |
| **Short** | Leg 1 down. |
| **Where it comes from** | Source rule; "null" examples |
| **Valid example** | Leg 1 has the impulse. |
| **Refused example** | Leg 1 pulled back 75% or more (S9). |
| **Charts** | [07A](charts/07A_entry_order_block_option_a_leg_1.png) [11A](charts/11A_complete_long_setup_step_by_step_15_minute_chart.png) [12A](charts/12A_complete_short_setup_step_by_step_15_minute_chart.png) |
| **Tests that must pass** | ok, long, optAleg2 |
| **Tests that must refuse** | r76 |
| **Status** | Confirmed |

### S9 · A 75% pullback ends leg 1

| | |
|---|---|
| **Rule** | Measured on the whole first leg, from its lowest to its highest point: if the pullback takes back 75% or more, the order block and imbalance of leg 1 may not be used. Leg 2 may still be used under S10. |
| **Long** | Measured from the leg 1 high down. |
| **Short** | Measured from the leg 1 low up. |
| **Where it comes from** | "75% retest is an invalidation for me for the first leg"; "I meant the entire move from the low to the high"; "Only leg 1's zone" |
| **Valid example** | 73.8% pullback: valid. |
| **Refused example** | 75.4% pullback: refused. 83% with S10 met: leg 2 used. |
| **Charts** | [R17](charts/R17_a_pullback_of_75_or_more_ends_leg_1.png) [R18](charts/R18_leg_1_has_an_imbalance_only_leg_2_breaks_the_old_high.png) [R19](charts/R19_the_same_limits_for_shorts_and_all_16_runs.png) |
| **Tests that must pass** | r74, b83 |
| **Tests that must refuse** | r76 |
| **Status** | Confirmed by you. Wicks count: my reading |

### S10 · When leg 2 supplies the entry

| | |
|---|---|
| **Rule** | Three conditions: (1) leg 1 has no imbalance; (2) the pullback takes more than 70% of the whole first leg; (3) only leg 2 closes beyond the last high (low) of the move before the grab. Condition 1 is always needed, together with at least one of the other two. One of the legs must have closed beyond that high (low) in every case. |
| **Long** | Old high; pullback measured from the leg 1 high down. |
| **Short** | Old low; pullback measured from the leg 1 low up. |
| **Where it comes from** | "There is no imbalance in leg 1 … The retest … is over 70% … Second leg is the one that breaks the previous high/low"; "The first is very very important! Also at least 2 of 3 must be aligned" |
| **Valid example** | 1+2+3. 1+3 with a 44% pullback. 1+2 with a 72% pullback. |
| **Refused example** | Only condition 1 (69% pullback). Nobody broke the old high. Leg 1 has an imbalance: leg 1 stays the source, even when 2 and 3 both hold. |
| **Charts** | [R16](charts/R16_when_leg_2_supplies_the_entry.png) [07B](charts/07B_option_b_slow_first_leg_strong_second_leg.png) |
| **Tests that must pass** | b72, b83, optB2, optB2disp, downB, b12, b77 |
| **Tests that must refuse** | b69, optB2bos1, bflat, bflat72, optB2weak, d72, d78, e72 |
| **Status** | Confirmed by you, including the case 2+3 with an imbalance in leg 1. From 75% that case gives no entry at all, because S9 has ended leg 1: this follows from two confirmed rules, please check it |

### S11 · Protected low (high) for Option B

| | |
|---|---|
| **Rule** | The higher low before leg 2 must hold until entry. |
| **Long** | No trade below it. |
| **Short** | No trade above it. |
| **Where it comes from** | Source rule (D-30) |
| **Valid example** | It holds. |
| **Refused example** | A wick through it ends the setup. |
| **Charts** | [07B](charts/07B_option_b_slow_first_leg_strong_second_leg.png) [13B](charts/13B_rejected_the_setup_breaks_or_is_blocked.png) |
| **Tests that must pass** | optB2 |
| **Tests that must refuse** | optB2prot, n_optBprot |
| **Status** | Source rule, not disputed |

### S12 · Trend filter

| | |
|---|---|
| **Rule** | A setup against a strong higher-timeframe trend needs that timeframe to show sweep, break, then displacement. It is then a countertrend scalp. |
| **Long** | Long against a strong downtrend. |
| **Short** | Short against a strong uptrend. |
| **Where it comes from** | "Do not silently disable the trend filter" |
| **Valid example** | Neutral trend. Aligned trend. Full reversal evidence. |
| **Refused example** | Strong opposite trend without evidence. |
| **Charts** | [01B](charts/01B_same_15_minute_setup_rejected_by_a_strong_4_hour_downtrend.png) [10D](charts/10D_countertrend_scalp_stop_behind_the_zone.png) |
| **Tests that must pass** | long, htf_up, scalp |
| **Tests that must refuse** | htf_down |
| **Status** | Source rule. For 4h setups a daily filter is needed: your decision |

## Part 2: the entry

### E1 · A zone is used once

| | |
|---|---|
| **Rule** | Price must first leave the zone: one closed setup candle fully clear of it. The first later candle that touches it uses it up, even before the setup is confirmed. Later confirmation does not bring it back. |
| **Long** | Return from above. |
| **Short** | Return from below. |
| **Where it comes from** | Your answer 1 |
| **Valid example** | First return after confirmation. |
| **Refused example** | First return before confirmation. A second visit. |
| **Charts** | [R04](charts/R04_the_zone_is_used_up_by_the_first_return_even_before_confirma.png) [R05](charts/R05_a_later_confirmation_cannot_bring_the_zone_back.png) [09A](charts/09A_what_counts_as_the_first_return.png) [09B](charts/09B_blocks_that_never_become_an_entry.png) |
| **Tests that must pass** | ok, pregap |
| **Tests that must refuse** | prereturn2, repeat, edgetouch, samehost |
| **Status** | Confirmed by you. "One closed candle fully clear" is my definition of leaving |

### E2 · Broken zone

| | |
|---|---|
| **Rule** | A wick through the far side ends the block, before or after confirmation. After 300 candles without a return the zone expires. |
| **Long** | Below the block. |
| **Short** | Above the block. |
| **Where it comes from** | Source rule (ADR-041) |
| **Valid example** | The block holds. |
| **Refused example** | Traded through. Too old. |
| **Charts** | [09B](charts/09B_blocks_that_never_become_an_entry.png) [13B](charts/13B_rejected_the_setup_breaks_or_is_blocked.png) |
| **Tests that must pass** | ok |
| **Tests that must refuse** | preinvalid, liveinvalid, expired, breach |
| **Status** | Source rule, not disputed |

### E3 · Which zone gives the entry

| | |
|---|---|
| **Rule** | A valid order block first. Without one, the imbalance. Never the beginning of the imbalance. |
| **Long** | Block top; gap bottom. |
| **Short** | Block bottom; gap top. |
| **Where it comes from** | Your answer 4 |
| **Valid example** | Block edge. Imbalance end when no block is usable. |
| **Refused example** | The beginning of the imbalance. |
| **Charts** | [R06](charts/R06_entry_at_a_valid_order_block.png) [R07](charts/R07_entry_at_the_end_of_the_imbalance.png) [R09](charts/R09_a_strong_order_block_inside_the_imbalance.png) [R10](charts/R10_preferred_entry_against_the_beginning_of_the_imbalance.png) |
| **Tests that must pass** | ok, noblock, apart, overlap, pregap |
| **Tests that must refuse** | x_begin copy |
| **Status** | Confirmed by you. Block edge instead of deeper inside: to confirm |

### E4 · Narrow imbalance

| | |
|---|---|
| **Rule** | If the imbalance is narrow, its midpoint may be used. |
| **Long** | Half-way down the gap. |
| **Short** | Half-way up the gap. |
| **Where it comes from** | Your answer 4 |
| **Valid example** | 2.8 pips high. |
| **Refused example** | 15.7 pips high. |
| **Charts** | [R08](charts/R08_entry_at_the_midpoint_of_a_narrow_imbalance.png) |
| **Tests that must pass** | narrow |
| **Tests that must refuse** | ok in midpoint mode |
| **Status** | Confirmed by you. "Narrow" = up to half of ATR(14) is my number |

### E5 · Confirmation on the entry timeframe

| | |
|---|---|
| **Rule** | Inside the return, the entry timeframe shows the same story: a level taken as in S3, two legs, momentum, and a close clearly beyond leg 1. |
| **Long** | 1-minute low taken, two legs up. |
| **Short** | 1-minute high taken, two legs down. |
| **Where it comes from** | "LTF confirmation part of the strategy" |
| **Valid example** | Complete 1-minute pattern. |
| **Refused example** | No level taken. No momentum. Wick only. Break too small. |
| **Charts** | [11B](charts/11B_the_1_minute_part_of_the_long_confirmation_entry_and_stop.png) [12B](charts/12B_the_1_minute_part_of_the_short_confirmation_entry_and_stop.png) [13C](charts/13C_rejected_the_entry_stage.png) |
| **Tests that must pass** | ok, afterpivot |
| **Tests that must refuse** | ltfnosweep, ltfnomom, ltfwick, ltfsmall, ltfnever |
| **Status** | Confirmed by you. The 75% limit is not applied here |

### E6 · No entry against untouched liquidity

| | |
|---|---|
| **Rule** | Untouched equal lows (highs) attract price. Do not enter against them. Use them as targets. Other liquidity: session opens, daily highs and lows, and so on. |
| **Long** | No long just above untouched equal lows. |
| **Short** | No short just below untouched equal highs. |
| **Where it comes from** | "Whenever there is equal lows, those equal lows are liquidity zones that price will always take out most times so trades should not be entered against those places but instead they should be targets. Other liquidity zones are session opens, daily highs and lows, and so on." |
| **Valid example** | Long after the equal lows were taken. |
| **Refused example** | R15A: long with three equal lows 2.9 pips below the stop. |
| **Charts** | [R15A](charts/R15A_a_long_that_your_liquidity_rule_refuses.png) [02B](charts/02B_equal_lows_higher_timeframe_levels_and_what_each_level_may_d.png) |
| **Tests that must pass** | None yet |
| **Tests that must refuse** | – |
| **Status** | Confirmed by you. **Not in the research code or in any result.** How near and how equal are UNRESOLVED |

## Part 3: the order

### O1 · Stop

| | |
|---|---|
| **Rule** | Structural level plus a buffer. Structural level: far edge of the block; for Option B the protected low (high); without a block, the extreme of the gap's first candle. |
| **Long** | Below, rounded down. |
| **Short** | Above, rounded up. |
| **Where it comes from** | Your answer 3 |
| **Valid example** | Entry 1.10063, level 1.10020, buffer 1 pip, stop 1.10010. |
| **Refused example** | Stop on the wrong side of the entry. Stop level already traded. |
| **Charts** | [R11](charts/R11_stop_with_a_buffer_long.png) [R12](charts/R12_stop_with_a_buffer_short.png) [R13](charts/R13_forex_buffer_sizes_on_the_same_entry.png) [R14](charts/R14_gold_buffer_sizes_on_a_real_setup.png) [10A](charts/10A_entry_stop_and_targets_long.png) [10B](charts/10B_entry_stop_and_targets_short.png) [10C](charts/10C_refused_orders.png) |
| **Tests that must pass** | ok, optB2, noblock |
| **Tests that must refuse** | breach, n_stopbreach |
| **Status** | Confirmed by you. Which low is "the relevant low" is my reading of your own trades |

### O2 · Buffer size

| | |
|---|---|
| **Rule** | Forex 0.5 to 3 pips. Gold about 1, 5 or 10 pips. The buffer is added to the structural distance. It is not the stop distance. |
| **Long** | Same. |
| **Short** | Same. |
| **Where it comes from** | Your answer 3 |
| **Valid example** | Every size tested on the same signals. |
| **Refused example** | Choosing a size because it earned most in a test. |
| **Charts** | [R13](charts/R13_forex_buffer_sizes_on_the_same_entry.png) [R14](charts/R14_gold_buffer_sizes_on_a_real_setup.png) |
| **Tests that must pass** | ok with buffers 0.5 to 3, gold 1, 5, 10 |
| **Tests that must refuse** | – |
| **Status** | Confirmed by you. One gold pip = $0.10: to confirm |

### O3 · No hidden maximum stop

| | |
|---|---|
| **Rule** | Large stops are reported, not silently refused. |
| **Long** | Same. |
| **Short** | Same. |
| **Where it comes from** | "Do not silently impose a universal maximum stop distance" |
| **Valid example** | 10-pip stop is planned if a target exists. |
| **Refused example** | – |
| **Charts** | [10C](charts/10C_refused_orders.png) [15F](charts/15F_your_real_trades_against_the_order_rules.png) |
| **Tests that must pass** | n_wide |
| **Tests that must refuse** | – |
| **Status** | Confirmed by you. The source refused stops over 8 pips |

### O4 · Targets

| | |
|---|---|
| **Rule** | First target at 3R. Final target: the nearest untouched opposite level between 10R and 20R. No such level, no plan. |
| **Long** | High above. |
| **Short** | Low below. |
| **Where it comes from** | Source rule (ADR-036) |
| **Valid example** | Level at 16.4R. |
| **Refused example** | Nearest level only 4.6R away. |
| **Charts** | [10A](charts/10A_entry_stop_and_targets_long.png) [10B](charts/10B_entry_stop_and_targets_short.png) [13D](charts/13D_rejected_the_order_itself.png) [02B](charts/02B_equal_lows_higher_timeframe_levels_and_what_each_level_may_d.png) |
| **Tests that must pass** | ok, long, optAleg2 |
| **Tests that must refuse** | n_wide, n_notarget |
| **Status** | You confirmed that liquidity is the target: equal highs and lows, session opens, daily highs and lows. **Gap:** the code never uses a session open as a target. UNRESOLVED: may a pool nearer than 10R be the target? |

### O5 · Countertrend scalp

| | |
|---|---|
| **Rule** | The documented stop is the second 1-minute low (high) plus the buffer. If that is on the wrong side of the entry, the stop of O1 is used. Final target: next opposite level beyond 3R. |
| **Long** | Long against the trend. |
| **Short** | Short against the trend. |
| **Where it comes from** | Source rule; your answer 3 |
| **Valid example** | Entry 1.09815, stop 1.09780. |
| **Refused example** | Countertrend trades switched off. |
| **Charts** | [10D](charts/10D_countertrend_scalp_stop_behind_the_zone.png) |
| **Tests that must pass** | scalp, scalp_S |
| **Tests that must refuse** | – |
| **Status** | My reading, to confirm |

### O6 · One plan per setup

| | |
|---|---|
| **Rule** | Two zones of one setup never give two plans. |
| **Long** | Same. |
| **Short** | Same. |
| **Where it comes from** | Your answer 1: "no repeated entries" |
| **Valid example** | First valid plan. |
| **Refused example** | Second visit, second zone, same candle. |
| **Charts** | [R05](charts/R05_a_later_confirmation_cannot_bring_the_zone_back.png) [13C](charts/13C_rejected_the_entry_stage.png) |
| **Tests that must pass** | ok |
| **Tests that must refuse** | repeat, samehost, n_dup |
| **Status** | Confirmed by you |

### O7 · Extra legs

| | |
|---|---|
| **Rule** | More legs do not cancel the idea while price has not gone too far. |
| **Long** | Same. |
| **Short** | Same. |
| **Where it comes from** | "price has not gone far" |
| **Valid example** | – |
| **Refused example** | – |
| **Charts** | [15E](charts/15E_your_last_example_extra_legs_do_not_cancel_the_idea.png) |
| **Tests that must pass** | Not tested as a rule: no number exists |
| **Tests that must refuse** | – |
| **Status** | UNRESOLVED. The 300-candle life is the only limit in use |

## Not part of the strategy

- **Breaker blocks** ([08A](charts/08A_breaker_block_lifecycle_main_path.png), [08B](charts/08B_breaker_block_the_other_endings.png)) and mitigation source blocks are drawn for context. They never create, cancel or price an entry. Their life is separate from the entry zone's life.
- **Not defined yet:** order type, how long an order waits, how much to close at 3R, break-even, trailing, position size. The study uses stated assumptions for these; they are not rules.
