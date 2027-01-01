# Open questions and defects

## Settled by your messages

| Topic | Your answer | Chart |
|---|---|---|
| Timeframes | 4h → 15m/30m; 1h/30m/15m → 1m to 5m | [01C](charts/01C_which_timeframes_go_together.png) |
| Second leg fails to break the high | The zone is null | [15A](charts/15A_your_example_1_the_zone_was_null_because_the_high_never_brok.png) |
| Entry without lower-timeframe confirmation | Older version; confirmation is now part of the strategy | [15C](charts/15C_your_examples_3_and_4_two_legs_on_15m_entry_on_1m.png) |
| Extra legs in the same direction | Do not cancel the idea while price has not gone far | [15E](charts/15E_your_last_example_extra_legs_do_not_cancel_the_idea.png) |

## Decisions still needed

The first five change results the most.

1. **First return.** Does a touch before the setup is confirmed use up the block? [09A](charts/09A_what_counts_as_the_retest_three_readings_of_the_same_chart.png)
2. **What is a "break"?** A close beyond the high, or is a wick enough? On your gold chart a wick seems to go about $1.6 higher, yet you call it unbroken. The code accepts a wick. [15A](charts/15A_your_example_1_the_zone_was_null_because_the_high_never_brok.png)
3. **Maximum stop.** The default is 8 pips, or 8 ticks on gold and crypto. All four of your position-tool trades have larger stops. [15F](charts/15F_your_real_trades_against_the_code_s_order_rules.png)
4. **Where does price return to?** You named the imbalance. The code uses the order block. [15E](charts/15E_your_last_example_extra_legs_do_not_cancel_the_idea.png)
5. **Stop position.** On the zone edge (code) or a little beyond it (three of your four trades)? [15F](charts/15F_your_real_trades_against_the_code_s_order_rules.png)
6. **Trend filter.** Do you want a third timeframe above the setup? For 4h setups that would be daily. [01C](charts/01C_which_timeframes_go_together.png)
7. **"Not gone far".** How far is too far? In R, ATR or candles? [15E](charts/15E_your_last_example_extra_legs_do_not_cancel_the_idea.png)
8. **Liquidity grab.** Must it be one candle that closes back, or may several candles do it? [15D](charts/15D_your_example_5_liquidity_grab_down_then_two_legs_up.png)
9. **Breaker reaction.** Required for the pullback, or context only? [15A](charts/15A_your_example_1_the_zone_was_null_because_the_high_never_brok.png)
10. **Orders.** Limit or market, how long an order lives, partial close at 3R, break-even, trailing, position size. [10A](charts/10A_entry_stop_and_targets_long.png)
11. **Same level, CHoCH then BOS.** Should that satisfy the BOS rule? [05B](charts/05B_where_and_when_the_break_must_happen.png)
12. **One sweep, several setups.** Allowed? [13C](charts/13C_rejected_the_entry_stage.png)
13. **Expiry against invalidation on one candle.** Your recorded decision puts invalidation first. The code and ADR-041 put expiry first. [08B](charts/08B_breaker_block_the_other_endings.png)
14. **Extra breaker ending** "failed retest". Keep it? [08B](charts/08B_breaker_block_the_other_endings.png)
15. **Scalp stop.** Risk is always under about 1.5 pips, which gives targets like 49R. Intended? [10D](charts/10D_countertrend_scalp_a_different_stop_with_a_side_effect.png)
16. **Gap-led block.** Should candle 1 of the gap be allowed as the block? [07A](charts/07A_entry_order_block_option_a_leg_1.png)
17. **Close exactly on the level.** Sweep or not? [03A](charts/03A_what_counts_as_a_liquidity_sweep.png)
18. **Custom Open levels.** May they anchor a setup? [02B](charts/02B_equal_lows_higher_timeframe_levels_and_what_each_level_may_d.png)

## Defects

| # | Defect | Effect | Chart | Fix |
|---|---|---|---|---|
| 1 | Line 1623 compares with an empty value | No entry plan is ever produced | [11B](charts/11B_the_1_minute_part_of_the_long_confirmation_entry_and_stop.png) | In the patch |
| 2 | A touched block can no longer be invalidated | A plan is issued after its stop was already hit | [10C](charts/10C_invalid_orders.png) | In the patch |
| 3 | Scan timeout is silent (docs say it is reported) | You cannot see why nothing happened | [13D](charts/13D_rejected_the_order_itself.png) | In the patch |
| 4 | The candle right after the block counts as a retest | Nearly every block is dead before it is confirmed | [09A](charts/09A_what_counts_as_the_retest_three_readings_of_the_same_chart.png) | Needs decision 1 |
| 5 | Default trend filter rejects everything on a 4h chart | Your 4h pair gives no setups | [01C](charts/01C_which_timeframes_go_together.png) | Change the setting; needs decision 6 |
| 6 | Sweep reuse is recorded but never checked | One sweep can start two setups | [13C](charts/13C_rejected_the_entry_stage.png) | Needs decision 12 |
| 7 | A touch during another scan is lost | Some valid returns are missed | [09B](charts/09B_blocks_that_never_become_an_entry.png) | Not fixed |
| 8 | Block age is counted from two different candles | Expiry differs before and after confirmation | [09B](charts/09B_blocks_that_never_become_an_entry.png) | Not fixed |
| 9 | Long scalp stop is one tick wider than the short | 1.0 against 0.9 pip | [10D](charts/10D_countertrend_scalp_a_different_stop_with_a_side_effect.png) | Not fixed |
| 10 | Docs quote a 200-entry limit that no longer exists (T-27, A-09) | Wrong documentation | – | In the patch |
| 11 | TradingView compile error CE10117, reported on GitHub PR 10 | The script may not load at all | – | Not checked here |

Defects 1, 2, 4, 5, 6 and 9 were reproduced in runs. Defect 3 was reproduced with the limit lowered to 100. Defects 7, 8 and 10 come from reading the source.

## The patch

`proposal/proposed_changes.patch` is **not applied**. It contains fixes 1, 2, 3 and 10, your timeframe rule and clarifications in the docs, four new tests and the regenerated TradingView and Vela copies. In 16 comparison runs only the two stop-breach cases changed. All repository tests pass on the patched copy. TradingView compilation is not verified.

Fix 1 alone will not produce many entries: defect 4 still removes most blocks.
