# Image register

**142 picture files in the evidence folder, 111 different pictures.** The others are exact copies kept inside older versions. All are unchanged originals. One more picture was added for the session questions; it is a crop of the user's own screenshot.

Full list with complete SHA-256, size, path and direct image address for every file: **[images.csv](manifest/images.csv)**.

| Kind | Meaning |
|---|---|
| Drawn illustration | Invented candles. Shows a rule. **Not a trade, no evidence of profit** |
| Recorded prices | Real FXCM or Exness candles. Trades on them are **simulated** |
| User's own screenshot | The user's TradingView picture with markings added |
| Diagram, statistics | No price chart, or a graph of a table |

Rule names S1 to O7: [coverage matrix](evidence/strategy_evidence_package/2_COVERAGE_MATRIX.md). Questions R1a to Q16c: [decision register](03_DECISIONS_AND_OPEN_QUESTIONS.md).

**Out-of-date text printed inside charts**

| Chart | What to ignore |
|---|---|
| D4, panel B | “Open”. The user has answered: the setup is invalid |
| D6, table | “First half closes here”. Half was only a test assumption |
| 02B | “No entry against it, rule E6”. Withdrawn by the user |
| R15A in the evidence package | Its title says the rule refuses the trade. SUPERSEDED. Use V4 L1 |
| V1 L3, panels A and B | The question about a level inside the stop. Withdrawn |

## 1. Version 4: decision charts

| Chart | Kind | What it shows | Rule or topic | Open question | SHA-256 (start) |
|---|---|---|---|---|---|
| [D1 Which range must break?](evidence/liquidity_investigation_v4/charts/D1_which_range_must_break.png) | Recorded prices | USDCHF, November 2026. Two equal highs, five possible lows, five different answers. | Structural break | R1a R1b R1c | `445b7ec986f2` |
| [D2 How are the visits counted?](evidence/liquidity_investigation_v4/charts/D2_how_are_the_visits_counted.png) | Recorded prices | USDCHF, October 2026. The kind of repeated revisiting you described for CHF pairs. | Visit counting | R1a R1c R2a R3b R3c | `e51961060fab` |
| [D3 Line, zone or average?](evidence/liquidity_investigation_v4/charts/D3_line_zone_or_average.png) | Recorded prices | USDCHF, 28 October 2026. The three candles that decide the question. | Zone clearance | R3a R3b | `96d0c4cf0e66` |
| [D4 Which setups must wait for a triple?](evidence/liquidity_investigation_v4/charts/D4_which_setups_must_wait_for_a_triple.png) | Drawn illustration | For highs, turn both pictures upside down. | Untaken triple | R4a R4b | `2d32b11f18a5` |
| [D5 When has the level been taken?](evidence/liquidity_investigation_v4/charts/D5_when_has_the_level_been_taken.png) | Recorded prices | USDCHF, three real cases. Any of the three ways is allowed. | Taking the level | R5a R5b R5c Q11a | `03656c1b27cc` |
| [D6 Which target would you choose?](evidence/liquidity_investigation_v4/charts/D6_which_target_would_you_choose.png) | Recorded prices | R15A, USDCHF long, 24 December 2026. What happened afterwards is left out on purpose. | Targets | R6a R6b R6c R6d R6e R6f | `09c5dc1b33d9` |
| [L1 R15A under version 4](evidence/liquidity_investigation_v4/charts/L1_r15a_under_version_4.png) | Recorded prices, simulated trade | USDCHF, 24 December 2026. | Example R15A | – | `a909d6d2125a` |

## 2. Added for the session questions

| Chart | Kind | What it shows | Rule or topic | Open question | SHA-256 (start) |
|---|---|---|---|---|---|
| [GOLD1M Your own 1-minute gold chart, 9 June 2026, with your session boxes](question_images/USER_GOLD_1M_2026-06-09_session_boxes_crop.png) | User's own screenshot, cropped | Session boxes, a day line, the entry zone and the position tool, with the time axis | Session clock | Q11a Q11b Q11c | `cbab3fd6bc80` |

## 3. Evidence package: the strategy, rule by rule

| Chart | Kind | What it shows | Rule or topic | Open question | SHA-256 (start) |
|---|---|---|---|---|---|
| [01A How the three timeframes work together](evidence/strategy_evidence_package/charts/01A_how_the_three_timeframes_work_together.png) | Drawn illustration | A long setup that agrees with a strong 4-hour uptrend. 4h for bias, 15m for the setup, 1m for the entry. 15m → 1m is one of your timeframe pairs (Chart 01C). | S1 | – | `8b21dca70687` |
| [01B Same 15-minute setup, rejected by a strong 4-hour downtrend](evidence/strategy_evidence_package/charts/01B_same_15_minute_setup_rejected_by_a_strong_4_hour_downtrend.png) | Drawn illustration | The lower chart is a complete bullish pattern. The 4h regime is strongly bearish, and no reversal evidence exists, so the setup never becomes tradable. | S12 | Q16a | `c63ac61c4970` |
| [01C Which timeframes go together](evidence/strategy_evidence_package/charts/01C_which_timeframes_go_together.png) | Diagram | Your rule. The two-leg movement is read on the higher timeframe. The lower timeframe is only for the entry. | S1 | Q16a | `d29c2dce0398` |
| [02A Liquidity references on the chart](evidence/strategy_evidence_package/charts/02A_liquidity_references_on_the_chart.png) | Drawn illustration | The levels this strategy watches, on two synthetic days. A level is stored as soon as it is known and is consumed by its first interaction. | S2 | Q7a Q7b | `83dc2d233441` |
| [02B Equal lows, higher-timeframe levels and what each level may do](evidence/strategy_evidence_package/charts/02B_equal_lows_higher_timeframe_levels_and_what_each_level_may_d.png) | Drawn illustration | Two swing lows at nearly the same price become one pool. Higher-timeframe swings appear only when confirmed. | S2, O4, E6 | R3c Q8b | `04dc1b3a3f01` |
| [03A What counts as a liquidity grab](evidence/strategy_evidence_package/charts/03A_what_counts_as_a_liquidity_grab.png) | Drawn illustration | Four versions of the same moment. Only the highlighted candle changes. | S3 | – | `9e7b56a07389` |
| [03B The bearish mirror, and what happens to a sweep zone afterwards](evidence/strategy_evidence_package/charts/03B_the_bearish_mirror_and_what_happens_to_a_sweep_zone_afterwar.png) | Drawn illustration | Sweeps are symmetric. The zone between the level and the wick tip has its own life after the event. | S3 | – | `7db2c97929e7` |
| [04 Momentum: a displacement candle or a 3-candle gap](evidence/strategy_evidence_package/charts/04_momentum_a_displacement_candle_or_a_3_candle_gap.png) | Drawn illustration | Momentum must happen inside the qualifying leg. One of the two forms is enough. | S7 | – | `ff509b469616` |
| [05A Break of structure: which candles count](evidence/strategy_evidence_package/charts/05A_break_of_structure_which_candles_count.png) | Drawn illustration | Bias before the highlighted candle is bearish. Only that candle changes. Swing pivots need 3 candles on each side before they can be broken. | S6 | Q13c | `add0f81d95f1` |
| [05B Where and when the break must happen](evidence/strategy_evidence_package/charts/05B_where_and_when_the_break_must_happen.png) | Drawn illustration | The break has to fall inside leg 1 or leg 2 of the pattern. | S4, S6 | – | `2dc5b11eb325` |
| [06 The liquidity anchor: the reason a setup may exist](evidence/strategy_evidence_package/charts/06_the_liquidity_anchor_the_reason_a_setup_may_exist.png) | Drawn illustration | Every setup needs one earlier sweep of a strong level. The pattern's first pivot carries it. | S2 | Q7a Q8c Q16b | `0ccff7522be9` |
| [07A Entry order block, Option A (leg 1)](evidence/strategy_evidence_package/charts/07A_entry_order_block_option_a_leg_1.png) | Drawn illustration | There is one entry order block per setup. The 1m stage confirms the entry; it does not add a second block. The imbalance of the same leg is a second possible zone (Charts R07 to R09). | S8 | – | `c018c6a19fe1` |
| [07B Option B: slow first leg, strong second leg](evidence/strategy_evidence_package/charts/07B_option_b_slow_first_leg_strong_second_leg.png) | Drawn illustration | The alternative path. Here leg 1 has no imbalance and only leg 2 breaks the last high of the down-move. The block then comes from leg 2. | S10, S11 | – | `c700e1cff6b7` |
| [08A Breaker block lifecycle, main path](evidence/strategy_evidence_package/charts/08A_breaker_block_lifecycle_main_path.png) | Drawn illustration | A broken swing block changes direction. This lifecycle is separate from the entry order block: a breaker never creates, blocks or prices an entry. | Breaker lifecycle | – | `55b28fc8c7ce` |
| [08B Breaker block: the other endings](evidence/strategy_evidence_package/charts/08B_breaker_block_the_other_endings.png) | Drawn illustration | All four stop the cycle for good. | Breaker lifecycle | – | `b23eedbc420a` |
| [09A What counts as the first return?](evidence/strategy_evidence_package/charts/09A_what_counts_as_the_first_return.png) | Drawn illustration | Settled by your answer 1. Price must leave the block first. The next touch uses it up, even before confirmation. | E1 | Q12a Q12b | `49fe0db99907` |
| [09B Blocks that never become an entry](evidence/strategy_evidence_package/charts/09B_blocks_that_never_become_an_entry.png) | Drawn illustration | Four ways the block ends before a 1-minute scan can work. | E1, E2 | – | `bdfd3d2b4293` |
| [10A Entry, stop and targets: long](evidence/strategy_evidence_package/charts/10A_entry_stop_and_targets_long.png) | Drawn illustration | One accepted plan with its real numbers. The strategy prints a plan. It does not place or manage a trade. | O1, O4 | – | `926814c91ef7` |
| [10B Entry, stop and targets: short](evidence/strategy_evidence_package/charts/10B_entry_stop_and_targets_short.png) | Drawn illustration | One accepted plan with its real numbers. The strategy prints a plan. It does not place or manage a trade. | O1, O4 | – | `ed7b9b59b476` |
| [10C Refused orders](evidence/strategy_evidence_package/charts/10C_refused_orders.png) | Drawn illustration | The 1-minute pattern is complete, but no order may be placed. | O1, O3 | – | `bb68e7a1b25b` |
| [10D Countertrend scalp: stop behind the zone](evidence/strategy_evidence_package/charts/10D_countertrend_scalp_stop_behind_the_zone.png) | Drawn illustration | A long against a strong 4h downtrend, allowed because the 4h chart already showed sweep → break → displacement. | S12, O5 | Q16c | `27a31567f65e` |
| [11A Complete long setup, step by step (15-minute chart)](evidence/strategy_evidence_package/charts/11A_complete_long_setup_step_by_step_15_minute_chart.png) | Drawn illustration | Every stage in order for a trend-neutral long, qualification path "Option A", under your updated rules. Chart 11B shows the 1-minute part. | S4, S8 | – | `0f487205c5b9` |
| [11B The 1-minute part of the long: confirmation, entry and stop](evidence/strategy_evidence_package/charts/11B_the_1_minute_part_of_the_long_confirmation_entry_and_stop.png) | Drawn illustration | The same two-leg idea repeats inside the block. The plan exists only when the whole 1m pattern is confirmed. | E5 | – | `2b326c3d0787` |
| [12A Complete short setup, step by step (15-minute chart)](evidence/strategy_evidence_package/charts/12A_complete_short_setup_step_by_step_15_minute_chart.png) | Drawn illustration | Every stage in order for a trend-neutral short, qualification path "Option A", under your updated rules. Chart 12B shows the 1-minute part. | S4, S8 | – | `9f9652c7ead0` |
| [12B The 1-minute part of the short: confirmation, entry and stop](evidence/strategy_evidence_package/charts/12B_the_1_minute_part_of_the_short_confirmation_entry_and_stop.png) | Drawn illustration | The same two-leg idea repeats inside the block. The plan exists only when the whole 1m pattern is confirmed. | E5 | – | `0499121b888b` |
| [13A Rejected: the ingredients are missing](evidence/strategy_evidence_package/charts/13A_rejected_the_ingredients_are_missing.png) | Drawn illustration | Each panel removes one thing from the accepted long. | S6 | – | `3f89625cb97a` |
| [13B Rejected: the setup breaks or is blocked](evidence/strategy_evidence_package/charts/13B_rejected_the_setup_breaks_or_is_blocked.png) | Drawn illustration | Four setups that formed, or nearly formed, and were then refused. | S4, S11, E2 | – | `b85a5bdb65ca` |
| [13C Rejected: the entry stage](evidence/strategy_evidence_package/charts/13C_rejected_the_entry_stage.png) | Drawn illustration | The setup is confirmed, but no entry may follow. | E5, O6 | Q16b | `541f32cc740f` |
| [13D Rejected: the order itself](evidence/strategy_evidence_package/charts/13D_rejected_the_order_itself.png) | Drawn illustration | The scan succeeds but the order cannot be valid. Details in Charts 10C and 10D. | O4 | – | `5f316310985b` |
| [14A Strategy states over one long setup](evidence/strategy_evidence_package/charts/14A_strategy_states_over_one_long_setup.png) | Drawn illustration | The background shows the state at each candle close. | States | – | `537149a71551` |
| [14B State diagram](evidence/strategy_evidence_package/charts/14B_state_diagram.png) | Diagram | The same states as Chart 14A, with every exit. Long and short are identical. | States | – | `6e4ce555b8ae` |
| [15A Your example 1: the zone was null because the high never broke](evidence/strategy_evidence_package/charts/15A_your_example_1_the_zone_was_null_because_the_high_never_brok.png) | User's own screenshot, marked | XAUUSD (Tickmill), 1h captured 9 Nov 2026 and 4h captured 12 Nov 2026. | S5, S6 | – | `3113971fe1e1` |
| [15B Your example 2: a two-leg move on the lower timeframe](evidence/strategy_evidence_package/charts/15B_your_example_2_a_two_leg_move_on_the_lower_timeframe.png) | User's own screenshot, marked | BTCUSD (CRYPTO), 1 minute, captured 3 Aug 2026. A sell plan waiting for price to return. | S4, O1 | – | `6f797f24ff52` |
| [15C Your examples 3 and 4: two legs on 15m, entry on 1m](evidence/strategy_evidence_package/charts/15C_your_examples_3_and_4_two_legs_on_15m_entry_on_1m.png) | User's own screenshot, marked | XAUUSD (Tickmill), 9 June 2026. The same trade seen on both timeframes. | S1, E3, O1 | Q15a | `f65825f1038f` |
| [15D Your example 5: liquidity grab down, then two legs up](evidence/strategy_evidence_package/charts/15D_your_example_5_liquidity_grab_down_then_two_legs_up.png) | User's own screenshot, marked | GBPNZD (FXCM), 15 minute, captured 6 March 2026. | S3, S4 | Order life | `7e6d8906b737` |
| [15E Your last example: extra legs do not cancel the idea](evidence/strategy_evidence_package/charts/15E_your_last_example_extra_legs_do_not_cancel_the_idea.png) | User's own screenshot, marked | USDCAD (FXCM), 15 minute, captured 6 March 2026. An old trade, and a loss. | O7 | Q13e | `c7cce5ed1333` |
| [15F Your real trades against the order rules](evidence/strategy_evidence_package/charts/15F_your_real_trades_against_the_order_rules.png) | Numbers from user's screenshots | All four stops are larger than the canonical cap. Your answer 3 removes that cap. | O1, O3, E3 | Q10a Q10b Q10c Q15a | `63f4a580e356` |
| [R01 Taking the low: four valid ways, and what is not enough](evidence/strategy_evidence_package/charts/R01_taking_the_low_four_valid_ways_and_what_is_not_enough.png) | Drawn illustration | Your rule: a liquidity grab is only one way. A break of the low also counts when it is significant. The two-leg setup must then complete. | S3 | R5c R5d R5e R5f Q8c | `e791eb6e0357` |
| [R02 Second leg: a wick alone is not a break](evidence/strategy_evidence_package/charts/R02_second_leg_a_wick_alone_is_not_a_break.png) | Drawn illustration | Rule 2, second part. If leg 2 only pokes through the leg 1 extreme and closes back, there is no two-leg setup and no zone. | S5 | Q13b | `c6dce0cf1dc4` |
| [R03 Second leg: the break must be clear](evidence/strategy_evidence_package/charts/R03_second_leg_the_break_must_be_clear.png) | Drawn illustration | Your rule: leg 2 has to close beyond leg 1 by an obvious amount, about 15 to 25% of leg 1 or more. | S5 | Q13a Q13d | `f014fcdbda37` |
| [R04 The zone is used up by the first return, even before confirmation](evidence/strategy_evidence_package/charts/R04_the_zone_is_used_up_by_the_first_return_even_before_confirma.png) | Drawn illustration | Rule 1. Price leaves the zone, then comes back while leg 2 is still forming. That visit consumes the zone. | E1 | Q12a Q12b | `b9a2ec142cfb` |
| [R05 A later confirmation cannot bring the zone back](evidence/strategy_evidence_package/charts/R05_a_later_confirmation_cannot_bring_the_zone_back.png) | Drawn illustration | One zone, one use. Confirmation does not reset it, and a second visit gives no second entry. | E1, O6 | – | `73a4f56a5980` |
| [R06 Entry at a valid order block](evidence/strategy_evidence_package/charts/R06_entry_at_a_valid_order_block.png) | Drawn illustration | Your first choice whenever a valid block exists. | E3 | Q15a | `1031a1ac0a96` |
| [R07 Entry at the end of the imbalance](evidence/strategy_evidence_package/charts/R07_entry_at_the_end_of_the_imbalance.png) | Drawn illustration | Used when there is no usable order block. The "end" is the side price reaches last. | E3 | – | `f405d55f0d71` |
| [R08 Entry at the midpoint of a narrow imbalance](evidence/strategy_evidence_package/charts/R08_entry_at_the_midpoint_of_a_narrow_imbalance.png) | Drawn illustration | A small gap has little room between its middle and its end, so the midpoint is acceptable. | E4 | Q15b | `5c5917a39e39` |
| [R09 A strong order block inside the imbalance](evidence/strategy_evidence_package/charts/R09_a_strong_order_block_inside_the_imbalance.png) | Drawn illustration | Your best case: the block and the imbalance come from the same move. | E3 | Q15c | `d9c308ba0e5a` |
| [R10 Preferred entry against the beginning of the imbalance](evidence/strategy_evidence_package/charts/R10_preferred_entry_against_the_beginning_of_the_imbalance.png) | Drawn illustration | Same candles, same stop, four possible entries. | E3 | – | `6fa49049af45` |
| [R11 Stop with a buffer: long](evidence/strategy_evidence_package/charts/R11_stop_with_a_buffer_long.png) | Drawn illustration | Rule 3. The stop goes a little below the low of the zone used for entry. | O1 | Q10b | `f75ec474ad5b` |
| [R12 Stop with a buffer: short](evidence/strategy_evidence_package/charts/R12_stop_with_a_buffer_short.png) | Drawn illustration | Rule 3. The stop goes a little above the high of the zone used for entry. | O1 | – | `ec8aa0965be7` |
| [R13 Forex buffer sizes on the same entry](evidence/strategy_evidence_package/charts/R13_forex_buffer_sizes_on_the_same_entry.png) | Drawn illustration | One entry, one structural level, six buffers. Only the distance behind the structure changes. | O1, O2 | Q10a | `c1a204704146` |
| [R14 Gold buffer sizes on a real setup](evidence/strategy_evidence_package/charts/R14_gold_buffer_sizes_on_a_real_setup.png) | Recorded prices | XAUUSD, long, entry at the midpoint of a narrow imbalance. Buffers of 1, 5 and 10 gold pips, where one pip is $0.10 (to confirm). | O1, O2 | Q10c | `e182b07aca6c` |
| [R15A A long that your liquidity rule refuses](evidence/strategy_evidence_package/charts/R15A_a_long_that_your_liquidity_rule_refuses.png) | Recorded prices, simulated trade | USDCHF, 24 December 2026. The simulation took it, because the rule was missing. It lost. Leg 2 supplies the entry under conditions 1 + 2: no imbalance in leg 1, and a pullback of 71.7%. | S3, S9, S10, E6 superseded | – | `83d12ebe9f78` |
| [R15B Real short, start to finish: a win](evidence/strategy_evidence_package/charts/R15B_real_short_start_to_finish_a_win.png) | Recorded prices, simulated trade | GBPJPY, 17 to 24 December 2026. Leg 2 supplies the entry under conditions 1 + 3: no imbalance in leg 1, and only leg 2 breaks the old low. | S3, S5, E1, O1 | – | `d2dbe4bb149b` |
| [R16 When leg 2 supplies the entry](evidence/strategy_evidence_package/charts/R16_when_leg_2_supplies_the_entry.png) | Drawn illustration | 1: no imbalance in leg 1 (always needed). 2: pullback over 70% of the whole first leg. 3: only leg 2 breaks the last high of the down-move. At least two of the three must hold. | S6, S10 | Q13c Q14d | `b7eb03e3dda6` |
| [R17 A pullback of 75% or more ends leg 1](evidence/strategy_evidence_package/charts/R17_a_pullback_of_75_or_more_ends_leg_1.png) | Drawn illustration | Measured on the entire first leg, from its low to its high. Not on the imbalance or the order block. | S9 | Q14a Q14b Q14c | `644ea26020dc` |
| [R18 Leg 1 has an imbalance, only leg 2 breaks the old high](evidence/strategy_evidence_package/charts/R18_leg_1_has_an_imbalance_only_leg_2_breaks_the_old_high.png) | Drawn illustration | The case you confirmed, at the exact limits. Leg 1 runs from -4 to 32: 36 pips. Leg 1 stays the source; whether an entry follows depends on its zone. | S9 | Q14a | `9f6a69fe7887` |
| [R19 The same limits for shorts, and all 16 runs](evidence/strategy_evidence_package/charts/R19_the_same_limits_for_shorts_and_all_16_runs.png) | Drawn illustration | Mirror of Chart R18. The table is read directly from the test output files. | S9 | – | `f912c62bd1a0` |

## 4. Version 3 (history)

| Chart | Kind | What it shows | Rule or topic | Open question | SHA-256 (start) |
|---|---|---|---|---|---|
| [L1 R15A under your clarified rules](evidence/liquidity_investigation_v3/charts/L1_r15a_under_your_clarified_rules.png) | Recorded prices, simulated trade | USDCHF, 24 December 2026. On every longer-term reading in the source, the equal lows were not yet established. | Example R15A | – | `8449254d0fc1` |
| [S1 From liquidity to target: seven separate stages](evidence/liquidity_investigation_v3/charts/S1_from_liquidity_to_target_seven_separate_stages.png) | Drawn illustration | Each stage needs its own evidence. None replaces the next. | Order of events | – | `f3938ab52ae5` |
| [S2 Three ways to take equal-high or triple-high liquidity](evidence/liquidity_investigation_v3/charts/S2_three_ways_to_take_equal_high_or_triple_high_liquidity.png) | Drawn illustration | Any one of the three is enough. For lows, turn the picture upside down. | Taking the level | R5b R5c | `69f030956545` |

## 5. Version 2 (history)

| Chart | Kind | What it shows | Rule or topic | Open question | SHA-256 (start) |
|---|---|---|---|---|---|
| [L1 R15A in the right order](evidence/liquidity_investigation_v2/charts/L1_r15a_in_the_right_order.png) | Recorded prices, simulated trade | USDCHF, 24 December 2026. The setup grew out of the equal lows; it did not start by taking them. | Example R15A | – | `b0e3d5618d02` |
| [L2 Equal highs behind a short](evidence/liquidity_investigation_v2/charts/L2_equal_highs_behind_a_short.png) | Recorded prices, simulated trade | NZDUSD, 7 and 8 December 2026. Chosen by a fixed rule: the last filled short of the 3R test with clean equal highs up to 0.5R beyond the stop. | Equal highs, level age | Q8a | `d7bc6f61dd1a` |
| [L3 Session opens and forgotten levels](evidence/liquidity_investigation_v2/charts/L3_session_opens_and_forgotten_levels.png) | Recorded prices, simulated trade | GBPJPY, December 2026. | Session opens, level memory | Q7b Q7c Q8a Q9 | `0486163fd4e8` |
| [L4 How close is the nearest untouched level behind the entry?](evidence/liquidity_investigation_v2/charts/L4_how_close_is_the_nearest_untouched_level_behind_the_entry.png) | Statistics | 1,239 Forex orders on 15m/1m, one per setup. Distance is measured from the stop, in risk (R). | Distance of levels | – | `159d99848868` |
| [L5 Does price go to these levels more often than elsewhere?](evidence/liquidity_investigation_v2/charts/L5_does_price_go_to_these_levels_more_often_than_elsewhere.png) | Statistics | Forex, 15m. Nearest untouched level behind the entry, less than 10R from price at the time of the order. Share reached within 24 hours. | Price and levels | – | `eca05e4e7655` |
| [L6 Target experiments on the recorded signals](evidence/liquidity_investigation_v2/charts/L6_target_experiments_on_the_recorded_signals.png) | Statistics | Forex, 15m/1m. Average result per trade after costs, with the 95% range. Calculated before your clarification. | Target experiments | – | `61e849482748` |
| [S1 From double high to entry: separate events](evidence/liquidity_investigation_v2/charts/S1_from_double_high_to_entry_separate_events.png) | Drawn illustration | What happens in which order. The events are separate; none replaces another. | Order of events | – | `1fd0b16e1e46` |

## 6. Version 1 (history)

| Chart | Kind | What it shows | Rule or topic | Open question | SHA-256 (start) |
|---|---|---|---|---|---|
| [L1 The refused long, rebuilt from raw prices](evidence/liquidity_investigation/charts/L1_the_refused_long_rebuilt_from_raw_prices.png) | Recorded prices, simulated trade | USDCHF, 24 December 2026. The trade in chart R15A. | Example R15A | – | `eec32316ef2c` |
| [L2 The same situation for a short](evidence/liquidity_investigation/charts/L2_the_same_situation_for_a_short.png) | Recorded prices, simulated trade | NZDUSD, 7 and 8 December 2026. Chosen by a fixed rule: the last filled short of the 3R test with clean equal highs up to 0.5R beyond the stop. | Equal highs | – | `d6a27fa97613` |
| [L3 Three cases your decision must cover](evidence/liquidity_investigation/charts/L3_three_cases_your_decision_must_cover.png) | Recorded prices, simulated trade | GBPJPY, December 2026. A and C are the last of their kind in the data, whatever the result. B is the same setup as C. | Equal highs, opens, memory | – | `351a967b57a3` |
| [L4 How close is the nearest untouched level behind the entry?](evidence/liquidity_investigation/charts/L4_how_close_is_the_nearest_untouched_level_behind_the_entry.png) | Statistics | 1,239 Forex orders on 15m/1m, one per setup. Distance is measured from the stop, in risk (R). | Distance of levels | – | `ba4294315d86` |
| [L5 Does price go to these levels more often than elsewhere?](evidence/liquidity_investigation/charts/L5_does_price_go_to_these_levels_more_often_than_elsewhere.png) | Statistics | Forex, 15m. Nearest untouched level behind the entry, less than 10R from price at the time of the order. Share reached within 24 hours. | Price and levels | – | `eca05e4e7655` |
| [L6 What different readings would have done](evidence/liquidity_investigation/charts/L6_what_different_readings_would_have_done.png) | Statistics | Forex, 15m/1m, the recorded signals replayed in time order. Average result per trade after costs, with the 95% range. | Readings compared | – | `8cc45d53d3d0` |

## 7. First atlas: what the unchanged script does

Made before the user corrected the rules. It describes the script, including its defects.

| Chart | Kind | What it shows | Rule or topic | Open question | SHA-256 (start) |
|---|---|---|---|---|---|
| [01A How the three timeframes work together](evidence/strategy_atlas/charts/01A_how_the_three_timeframes_work_together.png) | Drawn illustration | A long setup that agrees with a strong 4-hour uptrend. 4h for bias, 15m for the setup, 1m for the entry. 15m → 1m is one of your timeframe pairs (Chart 01C). | S1 | – | `323428947fcd` |
| [01B Same 15-minute setup, rejected by a strong 4-hour downtrend](evidence/strategy_atlas/charts/01B_same_15_minute_setup_rejected_by_a_strong_4_hour_downtrend.png) | Drawn illustration | The lower chart is a complete bullish pattern. The 4h regime is strongly bearish, and no reversal evidence exists, so the setup never becomes tradable. | S12 | Q16a | `c63ac61c4970` |
| [01C Which timeframes go together](evidence/strategy_atlas/charts/01C_which_timeframes_go_together.png) | Diagram | Your rule. The two-leg movement is read on the higher timeframe. The lower timeframe is only for the entry. | S1 | – | `b6a57aa02eef` |
| [02A Liquidity references on the chart](evidence/strategy_atlas/charts/02A_liquidity_references_on_the_chart.png) | Drawn illustration | The levels this strategy watches, on two synthetic days. A level is stored as soon as it is known and is consumed by its first interaction. | S2 | Q7a Q7b | `83dc2d233441` |
| [02B Equal lows, higher-timeframe levels and what each level may do](evidence/strategy_atlas/charts/02B_equal_lows_higher_timeframe_levels_and_what_each_level_may_d.png) | Drawn illustration | Two swing lows at nearly the same price become one pool. Higher-timeframe swings appear only when confirmed. | S2, O4, E6 | – | `6e92503ee062` |
| [03A What counts as a liquidity sweep](evidence/strategy_atlas/charts/03A_what_counts_as_a_liquidity_sweep.png) | Drawn illustration | Four versions of the same moment. Only the highlighted candle changes. | S3 | – | `5fe067c98770` |
| [03B The bearish mirror, and what happens to a sweep zone afterwards](evidence/strategy_atlas/charts/03B_the_bearish_mirror_and_what_happens_to_a_sweep_zone_afterwar.png) | Drawn illustration | Sweeps are symmetric. The zone between the level and the wick tip has its own life after the event. | S3 | – | `6057beb6964d` |
| [04 Momentum: a displacement candle or a 3-candle gap](evidence/strategy_atlas/charts/04_momentum_a_displacement_candle_or_a_3_candle_gap.png) | Drawn illustration | Momentum must happen inside the qualifying leg. One of the two forms is enough. | S7 | – | `c60271e25b9c` |
| [05A Break of structure: which candles count](evidence/strategy_atlas/charts/05A_break_of_structure_which_candles_count.png) | Drawn illustration | Bias before the highlighted candle is bearish. Only that candle changes. Swing pivots need 3 candles on each side before they can be broken. | S6 | – | `81c2d0ccf579` |
| [05B Where and when the break must happen](evidence/strategy_atlas/charts/05B_where_and_when_the_break_must_happen.png) | Drawn illustration | The break has to fall inside leg 1 or leg 2 of the pattern. | S4, S6 | – | `a6d6311c8f0c` |
| [06 The liquidity anchor: the reason a setup may exist](evidence/strategy_atlas/charts/06_the_liquidity_anchor_the_reason_a_setup_may_exist.png) | Drawn illustration | Every setup needs one earlier sweep of a strong level. The pattern's first pivot carries it. | S2 | – | `3d828ed41e59` |
| [07A Entry order block, Option A (leg 1)](evidence/strategy_atlas/charts/07A_entry_order_block_option_a_leg_1.png) | Drawn illustration | There is one entry order block per setup. The strategy has no separate "parent block" and "entry block" pair: the 15m block is the parent, and the 1m stage only refines the price. | S8 | – | `0f8740742050` |
| [07B Option B: slow first leg, strong second leg](evidence/strategy_atlas/charts/07B_option_b_slow_first_leg_strong_second_leg.png) | Drawn illustration | The alternative path. Leg 1 has neither momentum nor BOS. Leg 2 has both. The block then comes from leg 2. | S10, S11 | – | `dda8748b8a78` |
| [08A Breaker block lifecycle, main path](evidence/strategy_atlas/charts/08A_breaker_block_lifecycle_main_path.png) | Drawn illustration | A broken swing block changes direction. This lifecycle is separate from the entry order block: a breaker never creates, blocks or prices an entry. | Breaker lifecycle | – | `55b28fc8c7ce` |
| [08B Breaker block: the other endings](evidence/strategy_atlas/charts/08B_breaker_block_the_other_endings.png) | Drawn illustration | All four stop the cycle for good. | Breaker lifecycle | – | `b23eedbc420a` |
| [09A What counts as the retest? Three readings of the same chart](evidence/strategy_atlas/charts/09A_what_counts_as_the_retest_three_readings_of_the_same_chart.png) | Drawn illustration | This is the most important open question. It decides which setups survive. | E1 | – | `a1185fd2be28` |
| [09B Blocks that never become an entry](evidence/strategy_atlas/charts/09B_blocks_that_never_become_an_entry.png) | Drawn illustration | Four ways the block ends before a 1-minute scan can work. | E1, E2 | – | `64d8c161a2c6` |
| [10A Entry, stop and targets: long](evidence/strategy_atlas/charts/10A_entry_stop_and_targets_long.png) | Drawn illustration | One accepted plan with its real numbers. The strategy prints a plan. It does not place or manage a trade. | O1, O4 | – | `c7572f9ffa84` |
| [10B Entry, stop and targets: short](evidence/strategy_atlas/charts/10B_entry_stop_and_targets_short.png) | Drawn illustration | One accepted plan with its real numbers. The strategy prints a plan. It does not place or manage a trade. | O1, O4 | – | `d73c7f95795f` |
| [10C Invalid orders](evidence/strategy_atlas/charts/10C_invalid_orders.png) | Drawn illustration | Three plans that should not exist. The code catches two of them. | O1, O3 | – | `7feb296afb2c` |
| [10D Countertrend scalp: a different stop, with a side effect](evidence/strategy_atlas/charts/10D_countertrend_scalp_a_different_stop_with_a_side_effect.png) | Drawn illustration | A long against a strong 4h downtrend, allowed because the 4h chart already showed sweep → break → displacement. | S12, O5 | – | `7cfb186f6c0d` |
| [11A Complete long setup, step by step (15-minute chart)](evidence/strategy_atlas/charts/11A_complete_long_setup_step_by_step_15_minute_chart.png) | Drawn illustration | Every stage in order for a trend-neutral long, qualification path "Option A". Chart 11B shows the 1-minute part. | S4, S8 | – | `cdb86d1bf157` |
| [11B The 1-minute part of the long: confirmation, entry and stop](evidence/strategy_atlas/charts/11B_the_1_minute_part_of_the_long_confirmation_entry_and_stop.png) | Drawn illustration | The same two-leg idea repeats inside the block. The plan exists only when the whole 1m pattern is confirmed. | E5 | – | `f3b7d8ad279e` |
| [12A Complete short setup, step by step (15-minute chart)](evidence/strategy_atlas/charts/12A_complete_short_setup_step_by_step_15_minute_chart.png) | Drawn illustration | Every stage in order for a trend-neutral short, qualification path "Option A". Chart 12B shows the 1-minute part. | S4, S8 | – | `f016fba51a6a` |
| [12B The 1-minute part of the short: confirmation, entry and stop](evidence/strategy_atlas/charts/12B_the_1_minute_part_of_the_short_confirmation_entry_and_stop.png) | Drawn illustration | The same two-leg idea repeats inside the block. The plan exists only when the whole 1m pattern is confirmed. | E5 | – | `0a0f9417f6cd` |
| [13A Rejected: the ingredients are missing](evidence/strategy_atlas/charts/13A_rejected_the_ingredients_are_missing.png) | Drawn illustration | Each panel removes one thing from the accepted long. | S6 | – | `f3da08146a11` |
| [13B Rejected: the setup breaks or is blocked](evidence/strategy_atlas/charts/13B_rejected_the_setup_breaks_or_is_blocked.png) | Drawn illustration | Four setups that formed, or nearly formed, and were then refused. | S4, S11, E2 | – | `fc73694622ff` |
| [13C Rejected: the entry stage](evidence/strategy_atlas/charts/13C_rejected_the_entry_stage.png) | Drawn illustration | The setup is confirmed, but no entry may follow. | E5, O6 | – | `e58e074fe373` |
| [13D Rejected: the order itself](evidence/strategy_atlas/charts/13D_rejected_the_order_itself.png) | Drawn illustration | The scan succeeds but the order cannot be valid. Details in Charts 10C and 10D. | O4 | – | `3652cf358b36` |
| [14A Strategy states over one long setup](evidence/strategy_atlas/charts/14A_strategy_states_over_one_long_setup.png) | Drawn illustration | The background shows the state at each candle close. | States | – | `8f8910821e6f` |
| [14B State diagram](evidence/strategy_atlas/charts/14B_state_diagram.png) | Diagram | The same states as Chart 14A, with every exit. Long and short are identical. | States | – | `bfe5ebc8ac2a` |
| [15A Your example 1: the zone was null because the high never broke](evidence/strategy_atlas/charts/15A_your_example_1_the_zone_was_null_because_the_high_never_brok.png) | User's own screenshot, marked | XAUUSD (Tickmill), 1h captured 9 Nov 2026 and 4h captured 12 Nov 2026. | S5, S6 | – | `9dc6f705a224` |
| [15B Your example 2: a two-leg move on the lower timeframe](evidence/strategy_atlas/charts/15B_your_example_2_a_two_leg_move_on_the_lower_timeframe.png) | User's own screenshot, marked | BTCUSD (CRYPTO), 1 minute, captured 3 Aug 2026. A sell plan waiting for price to return. | S4, O1 | – | `1f7d508edb0c` |
| [15C Your examples 3 and 4: two legs on 15m, entry on 1m](evidence/strategy_atlas/charts/15C_your_examples_3_and_4_two_legs_on_15m_entry_on_1m.png) | User's own screenshot, marked | XAUUSD (Tickmill), 9 June 2026. The same trade seen on both timeframes. | S1, E3, O1 | – | `401de15ca827` |
| [15D Your example 5: liquidity grab down, then two legs up](evidence/strategy_atlas/charts/15D_your_example_5_liquidity_grab_down_then_two_legs_up.png) | User's own screenshot, marked | GBPNZD (FXCM), 15 minute, captured 6 March 2026. | S3, S4 | Order life | `7e6d8906b737` |
| [15E Your last example: extra legs do not cancel the idea](evidence/strategy_atlas/charts/15E_your_last_example_extra_legs_do_not_cancel_the_idea.png) | User's own screenshot, marked | USDCAD (FXCM), 15 minute, captured 6 March 2026. An old trade, and a loss. | O7 | – | `ed2112657999` |
| [15F Your real trades against the code's order rules](evidence/strategy_atlas/charts/15F_your_real_trades_against_the_code_s_order_rules.png) | Numbers from user's screenshots | All four stops are larger than the code's default cap. | O1, O3, E3 | – | `417669112f63` |

## 8. Decision guide

The same six pictures as D1 to D6 in version 4.

| Chart | Kind | What it shows | Rule or topic | Open question | SHA-256 (start) |
|---|---|---|---|---|---|
| [D1 Which range must break?](evidence/liquidity_decision_guide/charts/D1_which_range_must_break.png) | Recorded prices | USDCHF, November 2026. Two equal highs, five possible lows, five different answers. | Structural break | R1a R1b R1c | `445b7ec986f2` |
| [D2 How are the visits counted?](evidence/liquidity_decision_guide/charts/D2_how_are_the_visits_counted.png) | Recorded prices | USDCHF, October 2026. The kind of repeated revisiting you described for CHF pairs. | Visit counting | R1a R1c R2a R3b R3c | `e51961060fab` |
| [D3 Line, zone or average?](evidence/liquidity_decision_guide/charts/D3_line_zone_or_average.png) | Recorded prices | USDCHF, 28 October 2026. The three candles that decide the question. | Zone clearance | R3a R3b | `96d0c4cf0e66` |
| [D4 Which setups must wait for a triple?](evidence/liquidity_decision_guide/charts/D4_which_setups_must_wait_for_a_triple.png) | Drawn illustration | For highs, turn both pictures upside down. | Untaken triple | R4a R4b | `2d32b11f18a5` |
| [D5 When has the level been taken?](evidence/liquidity_decision_guide/charts/D5_when_has_the_level_been_taken.png) | Recorded prices | USDCHF, three real cases. Any of the three ways is allowed. | Taking the level | R5a R5b R5c Q11a | `03656c1b27cc` |
| [D6 Which target would you choose?](evidence/liquidity_decision_guide/charts/D6_which_target_would_you_choose.png) | Recorded prices | R15A, USDCHF long, 24 December 2026. What happened afterwards is left out on purpose. | Targets | R6a R6b R6c R6d R6e R6f | `09c5dc1b33d9` |

## 9. Copies inside older versions

19 files under `previous_version` and `previous_versions` are exact copies of the version 1 and version 2 charts above. They are listed in [images.csv](manifest/images.csv).

## 10. The user's raw screenshots

Seven original TradingView pictures are **not published**, because a TradingView account name is printed at the top of each. The marked charts 15A to 15E show them without that line. Their hashes:

| Picture | SHA-256 | Shown in |
|---|---|---|
| Gold 1h, 9 Nov 2026 | `a36fe5b60d24abbc7a852e72e29f88dd4f3b93701cc7b99f8bb7f9d2dce9357a` | 15A |
| Gold 4h, 12 Nov 2026 | `24c0a5bfb73b3620188499c02a2cba40ddc4db2aa4e74d23a304f34a3c6fdb9b` | 15A |
| Bitcoin 1m, 3 Aug 2026 | `2708e1e80ed891572f953045ce6778afa033a9e5bcbf54db495c92917fb25161` | 15B |
| Gold 15m, 9 June 2026 | `5859c4977d246cb5e779d3887a2444c38e938cb18fc60c4a920c156187b7cac9` | 15C |
| Gold 1m, 9 June 2026 | `39105c3a7f777f934fd98a27a5df40edf06d79589ec276675adc45f215a5993f` | 15C and the crop above |
| GBPNZD 15m, 6 March 2026 | `893bf483dda3d63ed8307a09d1a0619a73ce8106f456a8aadf47fa7df7ac4eaa` | 15D |
| USDCAD 15m, 6 March 2026 | `661e1f38d4f350d8a382afc93e63fb2c5d4738ab17ef71cf065350dd343116bd` | 15E |

An eighth upload was the user's copy of chart R15A with the equal-lows correction. It is the same chart as the one in the archive, at a lower resolution.
