# Rule-to-chart coverage

"Canonical lines" are the places in `pine/liquidity_structure_engine.pine` that a change would touch. Tests before the slash must pass; tests after it must refuse.

| Rule | Canonical lines | Canonical code today | Charts | Tests | Status |
|---|---|---|---|---|---|
| **S1** Timeframe pairs | 1166–1172, 1254–1259 | Same | [01A](charts/01A_how_the_three_timeframes_work_together.png) [01C](charts/01C_which_timeframes_go_together.png) | ok on 15/1, 30/1, 30/5, 1h/5m, 4h/15m, 4h/30m | Confirmed by you |
| **S2** Which lows and highs matter | 2514–2558 | Same | [02A](charts/02A_liquidity_references_on_the_chart.png) [02B](charts/02B_equal_lows_higher_timeframe_levels_and_what_each_level_may_d.png) [06](charts/06_the_liquidity_anchor_the_reason_a_setup_may_exist.png) | n_context, long, ok | Source rule |
| **S3** Taking the low (high) | 2664–2773; 1836–1849 | Wick only; a deeper low cancelled it | [R01](charts/R01_taking_the_low_four_valid_ways_and_what_is_not_enough.png) [03A](charts/03A_what_counts_as_a_liquidity_grab.png) [03B](charts/03B_the_bearish_mirror_and_what_happens_to_a_sweep_zone_afterwar.png) | ok, closebreak, three, retestlow, deeper / little, two, nosweep | Confirmed by you |
| **S4** Two legs | 3392–3421 | Same | [05B](charts/05B_where_and_when_the_break_must_happen.png) [11A](charts/11A_complete_long_setup_step_by_step_15_minute_chart.png) [12A](charts/12A_complete_short_setup_step_by_step_15_minute_chart.png) [13B](charts/13B_rejected_the_setup_breaks_or_is_blocked.png) | ok, long / p2low | Confirmed by you |
| **S5** Leg 2 must break clearly | 989–992 | Any break, wick included | [R02](charts/R02_second_leg_a_wick_alone_is_not_a_break.png) [R03](charts/R03_second_leg_the_break_must_be_clear.png) | share151, share249 / share149, wickonly, closeeq, closejust | Confirmed by you |
| **S6** Break of a significant high (low) | 3467–3483 | Break of structure only, wick included | [05A](charts/05A_break_of_structure_which_candles_count.png) [05B](charts/05B_where_and_when_the_break_must_happen.png) [13A](charts/13A_rejected_the_ingredients_are_missing.png) [R16](charts/R16_when_leg_2_supplies_the_entry.png) | ok, downA, optB2 / bflat | Confirmed by you |
| **S7** Momentum | 794–815 | Same | [04](charts/04_momentum_a_displacement_candle_or_a_3_candle_gap.png) | long, fvgonly / n_nomom, optB2weak | Source rule, not disputed |
| **S8** Option A: entry from leg 1 | 3505 | Same | [07A](charts/07A_entry_order_block_option_a_leg_1.png) [11A](charts/11A_complete_long_setup_step_by_step_15_minute_chart.png) [12A](charts/12A_complete_short_setup_step_by_step_15_minute_chart.png) | ok, long, optAleg2 / r76 | Confirmed |
| **S9** A 75% pullback ends leg 1 | none | No limit | [R17](charts/R17_a_pullback_of_75_or_more_ends_leg_1.png) [R18](charts/R18_leg_1_has_an_imbalance_only_leg_2_breaks_the_old_high.png) [R19](charts/R19_the_same_limits_for_shorts_and_all_16_runs.png) | r74, b83 / r76 | Confirmed by you |
| **S10** When leg 2 supplies the entry | 3507 | Refused if leg 1 had any strong candle | [R16](charts/R16_when_leg_2_supplies_the_entry.png) [07B](charts/07B_option_b_slow_first_leg_strong_second_leg.png) | b72, b83, optB2, optB2disp, downB, b12, b77 / b69, optB2bos1, bflat, bflat72, optB2weak, d72, d78, e72 | Confirmed by you, including the case 2+3 with an imbalance in leg 1 |
| **S11** Protected low (high) for Option B | 3485–3500, 3790–3795 | Same | [07B](charts/07B_option_b_slow_first_leg_strong_second_leg.png) [13B](charts/13B_rejected_the_setup_breaks_or_is_blocked.png) | optB2 / optB2prot, n_optBprot | Source rule, not disputed |
| **S12** Trend filter | 3511–3526 | Same | [01B](charts/01B_same_15_minute_setup_rejected_by_a_strong_4_hour_downtrend.png) [10D](charts/10D_countertrend_scalp_stop_behind_the_zone.png) | long, htf_up, scalp / htf_down | Source rule |
| **E1** A zone is used once | 3558–3570, 1612–1623 | The candle next to the block already counted as a return, so almost every block died; the scan never started | [R04](charts/R04_the_zone_is_used_up_by_the_first_return_even_before_confirma.png) [R05](charts/R05_a_later_confirmation_cannot_bring_the_zone_back.png) [09A](charts/09A_what_counts_as_the_first_return.png) [09B](charts/09B_blocks_that_never_become_an_entry.png) | ok, pregap / prereturn2, repeat, edgetouch, samehost | Confirmed by you |
| **E2** Broken zone | 3560–3575, 3762–3833 | Same | [09B](charts/09B_blocks_that_never_become_an_entry.png) [13B](charts/13B_rejected_the_setup_breaks_or_is_blocked.png) | ok / preinvalid, liveinvalid, expired, breach | Source rule, not disputed |
| **E3** Which zone gives the entry | 1900–1931 | Upper edge of a 1-minute gap, or the block edge | [R06](charts/R06_entry_at_a_valid_order_block.png) [R07](charts/R07_entry_at_the_end_of_the_imbalance.png) [R09](charts/R09_a_strong_order_block_inside_the_imbalance.png) [R10](charts/R10_preferred_entry_against_the_beginning_of_the_imbalance.png) | ok, noblock, apart, overlap, pregap / x_begin copy | Confirmed by you |
| **E4** Narrow imbalance | none | Did not exist | [R08](charts/R08_entry_at_the_midpoint_of_a_narrow_imbalance.png) | narrow / ok in midpoint mode | Confirmed by you |
| **E5** Confirmation on the entry timeframe | 1836–1896 | Wick grab only; any close beyond | [11B](charts/11B_the_1_minute_part_of_the_long_confirmation_entry_and_stop.png) [12B](charts/12B_the_1_minute_part_of_the_short_confirmation_entry_and_stop.png) [13C](charts/13C_rejected_the_entry_stage.png) | ok, afterpivot / ltfnosweep, ltfnomom, ltfwick, ltfsmall, ltfnever | Confirmed by you |
| **O1** Stop | 1632–1633, 1919–1922 | No buffer; plan still issued after the level broke | [R11](charts/R11_stop_with_a_buffer_long.png) [R12](charts/R12_stop_with_a_buffer_short.png) [R13](charts/R13_forex_buffer_sizes_on_the_same_entry.png) [R14](charts/R14_gold_buffer_sizes_on_a_real_setup.png) [10A](charts/10A_entry_stop_and_targets_long.png) [10B](charts/10B_entry_stop_and_targets_short.png) [10C](charts/10C_refused_orders.png) | ok, optB2, noblock / breach, n_stopbreach | Confirmed by you |
| **O2** Buffer size | 1919–1922 | Only for scalps | [R13](charts/R13_forex_buffer_sizes_on_the_same_entry.png) [R14](charts/R14_gold_buffer_sizes_on_a_real_setup.png) | ok with buffers 0.5 to 3, gold 1, 5, 10 | Confirmed by you |
| **O3** No hidden maximum stop | 1923–1933 | Refused over 8 pips or 1 × ATR | [10C](charts/10C_refused_orders.png) [15F](charts/15F_your_real_trades_against_the_order_rules.png) | n_wide | Confirmed by you |
| **O4** Targets | 1934–1960 | Session opens are never used as a target | [10A](charts/10A_entry_stop_and_targets_long.png) [10B](charts/10B_entry_stop_and_targets_short.png) [13D](charts/13D_rejected_the_order_itself.png) [02B](charts/02B_equal_lows_higher_timeframe_levels_and_what_each_level_may_d.png) | ok, long, optAleg2 / n_wide, n_notarget | You confirmed that liquidity is the target: equal highs and lows, session opens, daily highs and lows |
| **E6** No entry against untouched liquidity | 1945–1949, 1135–1138 | **Missing.** Equal lows are context only; session opens can never be a target | [R15A](charts/R15A_a_long_that_your_liquidity_rule_refuses.png) [02B](charts/02B_equal_lows_higher_timeframe_levels_and_what_each_level_may_d.png) | None yet | Confirmed by you |
| **O5** Countertrend scalp | 1919–1922, 1950–1953 | Second 1-minute low only, often on the wrong side | [10D](charts/10D_countertrend_scalp_stop_behind_the_zone.png) | scalp, scalp_S | My reading, to confirm |
| **O6** One plan per setup | 1623, 1964 | Same | [R05](charts/R05_a_later_confirmation_cannot_bring_the_zone_back.png) [13C](charts/13C_rejected_the_entry_stage.png) | ok / repeat, samehost, n_dup | Confirmed by you |
| **O7** Extra legs | none | Same | [15E](charts/15E_your_last_example_extra_legs_do_not_cancel_the_idea.png) | Not tested as a rule: no number exists | UNRESOLVED |

## The images you asked for

| You asked for | Chart |
|---|---|
| Wick liquidity grab | [R01](charts/R01_taking_the_low_four_valid_ways_and_what_is_not_enough.png) A |
| Two-leg break that fails, wick only | [R02](charts/R02_second_leg_a_wick_alone_is_not_a_break.png) |
| Break that qualifies by close | [R03](charts/R03_second_leg_the_break_must_be_clear.png) |
| Zone used up before confirmation | [R04](charts/R04_the_zone_is_used_up_by_the_first_return_even_before_confirma.png) |
| Later confirmation cannot bring it back | [R05](charts/R05_a_later_confirmation_cannot_bring_the_zone_back.png) |
| Order block entry | [R06](charts/R06_entry_at_a_valid_order_block.png) |
| End of the imbalance | [R07](charts/R07_entry_at_the_end_of_the_imbalance.png) |
| Midpoint of a narrow imbalance | [R08](charts/R08_entry_at_the_midpoint_of_a_narrow_imbalance.png) |
| Strong block inside the imbalance | [R09](charts/R09_a_strong_order_block_inside_the_imbalance.png) |
| Preferred entry against the beginning | [R10](charts/R10_preferred_entry_against_the_beginning_of_the_imbalance.png) |
| Long stop with buffer | [R11](charts/R11_stop_with_a_buffer_long.png) |
| Short stop with buffer | [R12](charts/R12_stop_with_a_buffer_short.png) |
| Forex buffer sizes | [R13](charts/R13_forex_buffer_sizes_on_the_same_entry.png) |
| Gold buffer sizes | [R14](charts/R14_gold_buffer_sizes_on_a_real_setup.png) |
| Full long and short life | [R15A](charts/R15A_a_long_that_your_liquidity_rule_refuses.png) [R15B](charts/R15B_real_short_start_to_finish_a_win.png) |
| Leg 2 entry, your three conditions | [R16](charts/R16_when_leg_2_supplies_the_entry.png) |
| 75% pullback | [R17](charts/R17_a_pullback_of_75_or_more_ends_leg_1.png) |
