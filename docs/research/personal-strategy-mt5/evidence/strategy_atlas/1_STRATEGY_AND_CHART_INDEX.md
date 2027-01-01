# The strategy, start to finish

Source: `pine/liquidity_structure_engine.pine` (3,977 lines, commit 601bf8b), read together with the docs, the tests and your messages of 31 December 2026. This describes the rules. It does not claim they are profitable.

## The idea in one paragraph

Price takes liquidity at a strong level, then moves away in two legs and breaks structure. The candle that started the strong leg leaves an order block. You wait for price to come back to it, drop to a lower timeframe, wait for the same story again on a small scale, and enter with a tight stop and a distant target.

## Step by step (long; a short is the exact mirror)

1. **Pick the timeframe pair.** 4h setup with 15m or 30m entry, or 1h / 30m / 15m setup with 1m to 5m entry. [01C](charts/01C_which_timeframes_go_together.png)
2. **Check the trend filter.** A strong higher-timeframe trend against you rejects the setup, unless that timeframe already showed sweep, then break, then displacement. [01A](charts/01A_how_the_three_timeframes_work_together.png), [01B](charts/01B_same_15_minute_setup_rejected_by_a_strong_4_hour_downtrend.png)
3. **Sweep.** One closed candle trades below a strong low and closes back above it. Strong means a 20- or 50-candle swing, the previous day, week or month, or the 52-week extreme. [02A](charts/02A_liquidity_references_on_the_chart.png), [03A](charts/03A_what_counts_as_a_liquidity_sweep.png), [06](charts/06_the_liquidity_anchor_the_reason_a_setup_may_exist.png)
4. **Two legs.** Low, high, higher low, higher high. If the second leg does not break the first high, there is no setup. [15A](charts/15A_your_example_1_the_zone_was_null_because_the_high_never_brok.png)
5. **Momentum and BOS.** Option A: momentum in leg 1 and a BOS in either leg. Option B: a quiet leg 1, then momentum and BOS in leg 2. [04](charts/04_momentum_a_displacement_candle_or_a_3_candle_gap.png), [05A](charts/05A_break_of_structure_which_candles_count.png), [07B](charts/07B_option_b_slow_first_leg_strong_second_leg.png)
6. **Order block.** The last opposing candle before the impulse, wick to wick. It is known only three candles after the final pivot. [07A](charts/07A_entry_order_block_option_a_leg_1.png)
7. **Return.** Price comes back to the block. What counts as the first return is still open. [09A](charts/09A_what_counts_as_the_retest_three_readings_of_the_same_chart.png)
8. **Lower-timeframe confirmation.** Sweep, momentum, a close-based BOS and a second two-leg pattern. [11B](charts/11B_the_1_minute_part_of_the_long_confirmation_entry_and_stop.png)
9. **Plan.** Entry at the edge of an untouched small gap, otherwise at the block edge. Stop at the far side of the block. First target 3R. Final target: the nearest untouched opposing level between 10R and 20R. [10A](charts/10A_entry_stop_and_targets_long.png)
10. **End.** The indicator prints a plan. Order type, order lifetime, partial closes and trade management are not defined.

**Current state:** the shipped code never reaches step 8, because of one comparison on line 1623. Charts of steps 8 to 10 use a test-only fix to that line.

## Chart index

| Chart | Title | Type |
|---|---|---|
| [01A](charts/01A_how_the_three_timeframes_work_together.png) | How the three timeframes work together | Synthetic candles |
| [01B](charts/01B_same_15_minute_setup_rejected_by_a_strong_4_hour_downtrend.png) | Same 15-minute setup, rejected by a strong 4-hour downtrend | Synthetic candles |
| [01C](charts/01C_which_timeframes_go_together.png) | Which timeframes go together | Diagram |
| [02A](charts/02A_liquidity_references_on_the_chart.png) | Liquidity references on the chart | Synthetic candles |
| [02B](charts/02B_equal_lows_higher_timeframe_levels_and_what_each_level_may_d.png) | Equal lows, higher-timeframe levels and what each level may do | Synthetic candles |
| [03A](charts/03A_what_counts_as_a_liquidity_sweep.png) | What counts as a liquidity sweep | Synthetic candles |
| [03B](charts/03B_the_bearish_mirror_and_what_happens_to_a_sweep_zone_afterwar.png) | The bearish mirror, and what happens to a sweep zone afterwards | Synthetic candles |
| [04](charts/04_momentum_a_displacement_candle_or_a_3_candle_gap.png) | Momentum: a displacement candle or a 3-candle gap | Synthetic candles |
| [05A](charts/05A_break_of_structure_which_candles_count.png) | Break of structure: which candles count | Synthetic candles |
| [05B](charts/05B_where_and_when_the_break_must_happen.png) | Where and when the break must happen | Synthetic candles |
| [06](charts/06_the_liquidity_anchor_the_reason_a_setup_may_exist.png) | The liquidity anchor: the reason a setup may exist | Synthetic candles |
| [07A](charts/07A_entry_order_block_option_a_leg_1.png) | Entry order block, Option A (leg 1) | Synthetic candles |
| [07B](charts/07B_option_b_slow_first_leg_strong_second_leg.png) | Option B: slow first leg, strong second leg | Synthetic candles |
| [08A](charts/08A_breaker_block_lifecycle_main_path.png) | Breaker block lifecycle, main path | Synthetic candles |
| [08B](charts/08B_breaker_block_the_other_endings.png) | Breaker block: the other endings | Synthetic candles |
| [09A](charts/09A_what_counts_as_the_retest_three_readings_of_the_same_chart.png) | What counts as the retest? Three readings of the same chart | Synthetic candles |
| [09B](charts/09B_blocks_that_never_become_an_entry.png) | Blocks that never become an entry | Synthetic candles |
| [10A](charts/10A_entry_stop_and_targets_long.png) | Entry, stop and targets: long | Synthetic candles |
| [10B](charts/10B_entry_stop_and_targets_short.png) | Entry, stop and targets: short | Synthetic candles |
| [10C](charts/10C_invalid_orders.png) | Invalid orders | Synthetic candles |
| [10D](charts/10D_countertrend_scalp_a_different_stop_with_a_side_effect.png) | Countertrend scalp: a different stop, with a side effect | Synthetic candles |
| [11A](charts/11A_complete_long_setup_step_by_step_15_minute_chart.png) | Complete long setup, step by step (15-minute chart) | Synthetic candles |
| [11B](charts/11B_the_1_minute_part_of_the_long_confirmation_entry_and_stop.png) | The 1-minute part of the long: confirmation, entry and stop | Synthetic candles |
| [12A](charts/12A_complete_short_setup_step_by_step_15_minute_chart.png) | Complete short setup, step by step (15-minute chart) | Synthetic candles |
| [12B](charts/12B_the_1_minute_part_of_the_short_confirmation_entry_and_stop.png) | The 1-minute part of the short: confirmation, entry and stop | Synthetic candles |
| [13A](charts/13A_rejected_the_ingredients_are_missing.png) | Rejected: the ingredients are missing | Synthetic candles |
| [13B](charts/13B_rejected_the_setup_breaks_or_is_blocked.png) | Rejected: the setup breaks or is blocked | Synthetic candles |
| [13C](charts/13C_rejected_the_entry_stage.png) | Rejected: the entry stage | Synthetic candles |
| [13D](charts/13D_rejected_the_order_itself.png) | Rejected: the order itself | Synthetic candles |
| [14A](charts/14A_strategy_states_over_one_long_setup.png) | Strategy states over one long setup | Synthetic candles |
| [14B](charts/14B_state_diagram.png) | State diagram | Diagram |
| [15A](charts/15A_your_example_1_the_zone_was_null_because_the_high_never_brok.png) | Your example 1: the zone was null because the high never broke | Your screenshot |
| [15B](charts/15B_your_example_2_a_two_leg_move_on_the_lower_timeframe.png) | Your example 2: a two-leg move on the lower timeframe | Your screenshot |
| [15C](charts/15C_your_examples_3_and_4_two_legs_on_15m_entry_on_1m.png) | Your examples 3 and 4: two legs on 15m, entry on 1m | Your screenshot |
| [15D](charts/15D_your_example_5_liquidity_grab_down_then_two_legs_up.png) | Your example 5: liquidity grab down, then two legs up | Your screenshot |
| [15E](charts/15E_your_last_example_extra_legs_do_not_cancel_the_idea.png) | Your last example: extra legs do not cancel the idea | Your screenshot |
| [15F](charts/15F_your_real_trades_against_the_code_s_order_rules.png) | Your real trades against the code's order rules | Table |

## How to read the labels

- **Implemented**: the current source does this.
- **Documented**: written in the docs, or stated by you.
- **Inferred**: my reading, not a written rule.
- **Defect**: the source does something its own docs, or your rules, contradict.
- **Unresolved**: needs your decision.

Synthetic charts are invented candles labelled "EURUSD-like". The source was run on them and its printed labels were compared with the chart. None is a real trade.
