# Strategy evidence package

**Result in one line:** the written rules are clear and correctly tested, but on new Forex data they lost money and picked entries no better than chance. The evidence does not justify building the MT5 EA.

**Correction after the first delivery:** untouched equal lows and highs are targets, never something to trade against (rule E6 in document 1). The tested code did not have this rule. See [results, section 12](5_RESULTS_AND_RECOMMENDATION.md) and chart R15A.

No EA code exists. Your original Pine Script was not changed, and nothing was committed.

## Read in this order

| # | Document | What it answers |
|---|---|---|
| 1 | [Readiness and decisions](11_READINESS_AND_DECISIONS.md) | The recommendation, seven separate conclusions, and what only you can decide |
| 2 | [Results](5_RESULTS_AND_RECOMMENDATION.md) | Every performance table, costs, spread, gaps, gold |
| 3 | [Sessions and timing](10_SESSIONS_AND_TIMING.md) | Asia, London, New York and overlaps. Part A has no profit figures |
| 4 | [Strategy specification](1_STRATEGY_SPECIFICATION.md) | Your rules |
| 5 | [Definitions and states](8_DEFINITIONS_AND_STATES.md) | Exact meaning of every term; the 70% and 75% limits |
| 6 | [MT5 EA preparation](7_MT5_EA_PREPARATION.md) | Inputs, states, orders, risk, errors, tests |
| 7 | [Open questions](3_OPEN_QUESTIONS.md) | Everything not settled, with what the tests used |

## Evidence index

| Evidence | Where |
|---|---|
| Rule tests: 307 runs, 559 checks, 24 wrong copies | [4](4_TEST_EVIDENCE.md), `research/rule_tests/` |
| Reconciliation and every discrepancy | [12](12_RECONCILIATION_REPORT.md) |
| Rule → code → test → chart → real prices → EA | [9](9_TRACEABILITY_MATRIX.md) |
| Rule → chart → your Pine Script today | [2](2_COVERAGE_MATRIX.md) |
| All documented scenarios | [6](6_SCENARIO_REGISTER.md) |
| Plan and amendments, with each correction | `research/RESEARCH_PLAN.md` |
| All 817 parts with hashes | `research/results/manifest_817.csv` |
| Final result files, trade lists, hashes | `research/results/`, `SNAPSHOT.json` |
| Raw events of all 817 parts | `research/raw_events.zip` |
| Research copy of the Pine Script | `research/research.pine` |
| Optional patch, **not applied** | [proposal](proposal/PATCH_PROPOSAL.md) |

The price files themselves are too large to include.

## Where your ten points are answered

| Your point | Document |
|---|---|
| 1 Rules and definitions | 1, 8 |
| 2 Leg 2: validity and entry source | 8 §4, charts R16 to R19 |
| 3 States; confirmed or unresolved | 8, 3, 7 §2 |
| 4 Test evidence | 4 |
| 5 Real-price results | 5, 10, 12 |
| 6 Gold | 5 §8, chart R14 |
| 7 Full long and short examples | R15A, R15B (real); 11A to 12B (drawn) |
| 8 MT5 preparation | 7 |
| 9 Traceability | 9 |
| 10 Readiness | 11 |

## Charts

Most charts are **drawn illustrations**, not real trades; each carries a badge. R14, R15A and R15B use real recorded prices with simulated trades. 15A to 15F are your own screenshots with my markings.

| Chart | Kind |
|---|---|
| [01A · how the three timeframes work together](charts/01A_how_the_three_timeframes_work_together.png) | Drawn |
| [01B · same 15 minute setup rejected by a strong 4 hour downtrend](charts/01B_same_15_minute_setup_rejected_by_a_strong_4_hour_downtrend.png) | Drawn |
| [01C · which timeframes go together](charts/01C_which_timeframes_go_together.png) | Drawn |
| [02A · liquidity references on the chart](charts/02A_liquidity_references_on_the_chart.png) | Drawn |
| [02B · equal lows higher timeframe levels and what each level may d](charts/02B_equal_lows_higher_timeframe_levels_and_what_each_level_may_d.png) | Drawn |
| [03A · what counts as a liquidity grab](charts/03A_what_counts_as_a_liquidity_grab.png) | Drawn |
| [03B · the bearish mirror and what happens to a sweep zone afterwar](charts/03B_the_bearish_mirror_and_what_happens_to_a_sweep_zone_afterwar.png) | Drawn |
| [04 · momentum a displacement candle or a 3 candle gap](charts/04_momentum_a_displacement_candle_or_a_3_candle_gap.png) | Drawn |
| [05A · break of structure which candles count](charts/05A_break_of_structure_which_candles_count.png) | Drawn |
| [05B · where and when the break must happen](charts/05B_where_and_when_the_break_must_happen.png) | Drawn |
| [06 · the liquidity anchor the reason a setup may exist](charts/06_the_liquidity_anchor_the_reason_a_setup_may_exist.png) | Drawn |
| [07A · entry order block option a leg 1](charts/07A_entry_order_block_option_a_leg_1.png) | Drawn |
| [07B · option b slow first leg strong second leg](charts/07B_option_b_slow_first_leg_strong_second_leg.png) | Drawn |
| [08A · breaker block lifecycle main path](charts/08A_breaker_block_lifecycle_main_path.png) | Drawn |
| [08B · breaker block the other endings](charts/08B_breaker_block_the_other_endings.png) | Drawn |
| [09A · what counts as the first return](charts/09A_what_counts_as_the_first_return.png) | Drawn |
| [09B · blocks that never become an entry](charts/09B_blocks_that_never_become_an_entry.png) | Drawn |
| [10A · entry stop and targets long](charts/10A_entry_stop_and_targets_long.png) | Drawn |
| [10B · entry stop and targets short](charts/10B_entry_stop_and_targets_short.png) | Drawn |
| [10C · refused orders](charts/10C_refused_orders.png) | Drawn |
| [10D · countertrend scalp stop behind the zone](charts/10D_countertrend_scalp_stop_behind_the_zone.png) | Drawn |
| [11A · complete long setup step by step 15 minute chart](charts/11A_complete_long_setup_step_by_step_15_minute_chart.png) | Drawn |
| [11B · the 1 minute part of the long confirmation entry and stop](charts/11B_the_1_minute_part_of_the_long_confirmation_entry_and_stop.png) | Drawn |
| [12A · complete short setup step by step 15 minute chart](charts/12A_complete_short_setup_step_by_step_15_minute_chart.png) | Drawn |
| [12B · the 1 minute part of the short confirmation entry and stop](charts/12B_the_1_minute_part_of_the_short_confirmation_entry_and_stop.png) | Drawn |
| [13A · rejected the ingredients are missing](charts/13A_rejected_the_ingredients_are_missing.png) | Drawn |
| [13B · rejected the setup breaks or is blocked](charts/13B_rejected_the_setup_breaks_or_is_blocked.png) | Drawn |
| [13C · rejected the entry stage](charts/13C_rejected_the_entry_stage.png) | Drawn |
| [13D · rejected the order itself](charts/13D_rejected_the_order_itself.png) | Drawn |
| [14A · strategy states over one long setup](charts/14A_strategy_states_over_one_long_setup.png) | Drawn |
| [14B · state diagram](charts/14B_state_diagram.png) | Drawn |
| [15A · your example 1 the zone was null because the high never brok](charts/15A_your_example_1_the_zone_was_null_because_the_high_never_brok.png) | Your chart |
| [15B · your example 2 a two leg move on the lower timeframe](charts/15B_your_example_2_a_two_leg_move_on_the_lower_timeframe.png) | Your chart |
| [15C · your examples 3 and 4 two legs on 15m entry on 1m](charts/15C_your_examples_3_and_4_two_legs_on_15m_entry_on_1m.png) | Your chart |
| [15D · your example 5 liquidity grab down then two legs up](charts/15D_your_example_5_liquidity_grab_down_then_two_legs_up.png) | Your chart |
| [15E · your last example extra legs do not cancel the idea](charts/15E_your_last_example_extra_legs_do_not_cancel_the_idea.png) | Your chart |
| [15F · your real trades against the order rules](charts/15F_your_real_trades_against_the_order_rules.png) | Your chart |
| [R01 · taking the low four valid ways and what is not enough](charts/R01_taking_the_low_four_valid_ways_and_what_is_not_enough.png) | Drawn |
| [R02 · second leg a wick alone is not a break](charts/R02_second_leg_a_wick_alone_is_not_a_break.png) | Drawn |
| [R03 · second leg the break must be clear](charts/R03_second_leg_the_break_must_be_clear.png) | Drawn |
| [R04 · the zone is used up by the first return even before confirma](charts/R04_the_zone_is_used_up_by_the_first_return_even_before_confirma.png) | Drawn |
| [R05 · a later confirmation cannot bring the zone back](charts/R05_a_later_confirmation_cannot_bring_the_zone_back.png) | Drawn |
| [R06 · entry at a valid order block](charts/R06_entry_at_a_valid_order_block.png) | Drawn |
| [R07 · entry at the end of the imbalance](charts/R07_entry_at_the_end_of_the_imbalance.png) | Drawn |
| [R08 · entry at the midpoint of a narrow imbalance](charts/R08_entry_at_the_midpoint_of_a_narrow_imbalance.png) | Drawn |
| [R09 · a strong order block inside the imbalance](charts/R09_a_strong_order_block_inside_the_imbalance.png) | Drawn |
| [R10 · preferred entry against the beginning of the imbalance](charts/R10_preferred_entry_against_the_beginning_of_the_imbalance.png) | Drawn |
| [R11 · stop with a buffer long](charts/R11_stop_with_a_buffer_long.png) | Drawn |
| [R12 · stop with a buffer short](charts/R12_stop_with_a_buffer_short.png) | Drawn |
| [R13 · forex buffer sizes on the same entry](charts/R13_forex_buffer_sizes_on_the_same_entry.png) | Drawn |
| [R14 · gold buffer sizes on a real setup](charts/R14_gold_buffer_sizes_on_a_real_setup.png) | Real prices |
| [R15A · a long that your liquidity rule refuses](charts/R15A_a_long_that_your_liquidity_rule_refuses.png) | Real prices |
| [R15B · real short start to finish a win](charts/R15B_real_short_start_to_finish_a_win.png) | Real prices |
| [R16 · when leg 2 supplies the entry](charts/R16_when_leg_2_supplies_the_entry.png) | Drawn |
| [R17 · a pullback of 75 or more ends leg 1](charts/R17_a_pullback_of_75_or_more_ends_leg_1.png) | Drawn |
| [R18 · leg 1 has an imbalance only leg 2 breaks the old high](charts/R18_leg_1_has_an_imbalance_only_leg_2_breaks_the_old_high.png) | Drawn |
| [R19 · the same limits for shorts and all 16 runs](charts/R19_the_same_limits_for_shorts_and_all_16_runs.png) | Drawn |
