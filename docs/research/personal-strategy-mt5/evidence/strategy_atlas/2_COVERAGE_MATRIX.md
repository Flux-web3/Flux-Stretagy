# Rule-to-chart coverage

Line numbers refer to `pine/liquidity_structure_engine.pine`. Names such as `n_wide` are the synthetic runs in `evidence/scenarios`. The suffix `_S` is the mirrored short. "Repo test" means an existing Python test, which checks a model or the source text and does not run Pine.

| Rule | Source lines | Documented intent | Chart | Positive run | Negative run | Status |
|---|---|---|---|---|---|---|
| Trend filter: strong 4h regime | 328–410, 2004–2043 | ADR-033, T-44 | [01A](charts/01A_how_the_three_timeframes_work_together.png) 1–2 | htf_up | htf_down ([01B](charts/01B_same_15_minute_setup_rejected_by_a_strong_4_hour_downtrend.png)) | Works |
| Trend filter: countertrend needs sweep → break → displacement | 405–409, 3511–3524 | ADR-033 | [01B](charts/01B_same_15_minute_setup_rejected_by_a_strong_4_hour_downtrend.png) 4 | scalp | htf_down | Works |
| Trend filter must be higher than the chart | 1560–1565, 3514–3517 | PRODUCT_SPEC | [01C](charts/01C_which_timeframes_go_together.png) | long | filter set to 15m on a 15m chart: all rejected | Conflicts with your 4h pair |
| Timeframe pairs | 1166–1172, 1254–1259 | Your message | [01C](charts/01C_which_timeframes_go_together.png) | 15m → 1m only | Not tested on 4h, 1h or 30m | Possible by settings, not enforced |
| Strong levels | 201–204, 1331–1334, 2514–2558 | ADR-021 | [02A](charts/02A_liquidity_references_on_the_chart.png) | long | n_context ([06](charts/06_the_liquidity_anchor_the_reason_a_setup_may_exist.png) B) | Works; PWH/PMH/52W class read, not run as anchors |
| Session highs, lows and opens are context only | 2560–2653 | L-12 | [02A](charts/02A_liquidity_references_on_the_chart.png) 3–4 | Used as target in long | n_context | Works |
| Equal highs and lows | 2227–2263 | L-13 to L-15 | [02B](charts/02B_equal_lows_higher_timeframe_levels_and_what_each_level_may_d.png) 1–2 | long (equal low printed) | – | Works; no negative run |
| Higher-timeframe swing levels | 2265–2305 | T-18 | [02B](charts/02B_equal_lows_higher_timeframe_levels_and_what_each_level_may_d.png) 3 | htf_up | – | Works; no negative run |
| Custom Open as an anchor | 2482–2512 | L-17 against its test | [02B](charts/02B_equal_lows_higher_timeframe_levels_and_what_each_level_may_d.png) | Repo unit test only | – | UNRESOLVED |
| Sweep: beyond and close back on one candle | 2664–2773 | L-05, L-06 | [03A](charts/03A_what_counts_as_a_liquidity_sweep.png) | sw_valid, sw_valid_S | sw_break, sw_equal, sw_touch | Works; close exactly on level UNRESOLVED |
| Sweep zone lifecycle | 2775–2830 | ADR-003 | [03B](charts/03B_the_bearish_mirror_and_what_happens_to_a_sweep_zone_afterwar.png) | sw_valid (mitigated) | n_anchorinv | Works; expiry not run |
| Displacement candle | 794–815, 3213–3214 | D-* | [04](charts/04_momentum_a_displacement_candle_or_a_3_candle_gap.png) A | long | n_nomom, n_share | Works |
| Fair value gap as momentum | 794–815 | D-13 | [04](charts/04_momentum_a_displacement_candle_or_a_3_candle_gap.png) B | fvgonly | n_nomom | Works |
| BOS and CHoCH | 874–1025, 989–992 | S-*, D-23 | [05A](charts/05A_break_of_structure_which_candles_count.png) | st_close, st_wick | st_none, st_choch, st_two | Works; wick as a break UNRESOLVED |
| BOS inside a leg | 3467–3483 | D-06, D-08 | [05B](charts/05B_where_and_when_the_break_must_happen.png) A | long | n_nobos | Works; pullback-only break checked by repo test |
| Same level gives CHoCH, then BOS | 905–945 | Not documented | [05B](charts/05B_where_and_when_the_break_must_happen.png) C | wickfirst | n_nobos | UNRESOLVED |
| Anchor age and validity | 3332–3421, 3454–3459 | ADR-041 | [06](charts/06_the_liquidity_anchor_the_reason_a_setup_may_exist.png) | long | n_anchorinv, n_context | Works; 500-candle limit not run |
| Option A | 3505 | ADR-027 | [07A](charts/07A_entry_order_block_option_a_leg_1.png), [11A](charts/11A_complete_long_setup_step_by_step_15_minute_chart.png), [12A](charts/12A_complete_short_setup_step_by_step_15_minute_chart.png) | long, long_S | n_nomom, n_nobos | Works |
| Option B | 3507 | ADR-027, D-30 to D-40 | [07B](charts/07B_option_b_slow_first_leg_strong_second_leg.png) | optB, optB_S | n_optBprot, n_nomom | Works |
| Block selection | 840–871 | ADR-007 | [07A](charts/07A_entry_order_block_option_a_leg_1.png) | long, optB | fvgonly (picks the earlier candle) | Works; gap-led case UNRESOLVED |
| Breaker lifecycle | 2832–3009 | ADR-004, ADR-005, B-* | [08A](charts/08A_breaker_block_lifecycle_main_path.png), [08B](charts/08B_breaker_block_the_other_endings.png) | brk_cont | brk_inv, brk_direct, brk_fail, brk_expR, brk_exp2 | Works; expiry order and extra ending UNRESOLVED |
| Mitigation blocks (context only) | 3011–3168 | ADR-006, M-* | [07A](charts/07A_entry_order_block_option_a_leg_1.png) note | Not drawn | Not drawn | Never affects entries; not run on purpose here |
| Retest before confirmation | 3558–3570 | ADR-041, T-06 | [09A](charts/09A_what_counts_as_the_retest_three_readings_of_the_same_chart.png) | ret_ok | n_overlap, n_prem, ret_all | UNRESOLVED and defective |
| Return after confirmation | 3762–3833 | ADR-039 | [09A](charts/09A_what_counts_as_the_retest_three_readings_of_the_same_chart.png) B | ret_ok, long | n_inv, n_preinv, n_expired | Works |
| Scan starts on the first touch | 1612–1668 | T-06 | [11B](charts/11B_the_1_minute_part_of_the_long_confirmation_entry_and_stop.png) 1 | long (with fix) | long unmodified: never starts | DEFECT, fix proposed |
| Broken block cancels the scan | 1583–1597 | T-07 | [10C](charts/10C_invalid_orders.png) A | Patched run cancels | n_stopbreach, n_stopbreach_S | DEFECT, fix proposed |
| Entry-timeframe pattern | 1836–1896 | T-08, T-09, ADR-034 | [11B](charts/11B_the_1_minute_part_of_the_long_confirmation_entry_and_stop.png), [12B](charts/12B_the_1_minute_part_of_the_short_confirmation_entry_and_stop.png) | long, long_S | n_noltfsweep | Works; other missing parts by repo tests only |
| Entry price | 1900–1931 | ADR-037 | [11B](charts/11B_the_1_minute_part_of_the_long_confirmation_entry_and_stop.png) 7 | long | Repo test_ltf_fvg_entry_freshness | Works |
| Stop: block edge or protected pivot | 1632–1633, 1919–1922 | ADR-034 | [10A](charts/10A_entry_stop_and_targets_long.png) 2 | long, long_S, optB (level only) | n_scalpstop | Works; buffer UNRESOLVED |
| Stop cap | 1923–1933 | ADR-035 | [10C](charts/10C_invalid_orders.png) B, [15F](charts/15F_your_real_trades_against_the_code_s_order_rules.png) | long | n_wide | Works; size and unit UNRESOLVED |
| TP1 at 3R | 1934 | ADR-035 | [10A](charts/10A_entry_stop_and_targets_long.png) 3 | long, long_S | – | Works |
| Final target 10R to 20R | 1937–1960 | ADR-036 | [10A](charts/10A_entry_stop_and_targets_long.png) 4 | long, long_S | n_notarget | Works |
| Scalp stop and target | 1919–1922, 1950–1953 | ADR-034, H-* | [10D](charts/10D_countertrend_scalp_a_different_stop_with_a_side_effect.png) | scalp, scalp_S | n_scalpstop | Works as written; geometry UNRESOLVED |
| One plan per block | 1623, 1964 | T-11 | [13C](charts/13C_rejected_the_entry_stage.png) D | long | n_dup | Works |
| One sweep, several setups | 3454–3459 | Not documented | [13C](charts/13C_rejected_the_entry_stage.png) D | – | n_dup (setup #2 on sweep #3) | UNRESOLVED |
| Scan timeout | 1991–1996 | T-11 | [13D](charts/13D_rejected_the_order_itself.png) note | Patched run reports it | Unmodified is silent | DEFECT, fix proposed |
| Order type, lifetime, partials, break-even, trailing, size | None | None | [10A](charts/10A_entry_stop_and_targets_long.png) | – | – | NOT DEFINED |
| Confluence score | None | ADR-012 | [06](charts/06_the_liquidity_anchor_the_reason_a_setup_may_exist.png) note | – | – | Not implemented |
| State lifecycle | All of the above | T-*, B-* | [14A](charts/14A_strategy_states_over_one_long_setup.png), [14B](charts/14B_state_diagram.png) | long | [13A](charts/13A_rejected_the_ingredients_are_missing.png), [13B](charts/13B_rejected_the_setup_breaks_or_is_blocked.png), [13C](charts/13C_rejected_the_entry_stage.png), [13D](charts/13D_rejected_the_order_itself.png) | See rows above |

## What was checked

- Every synthetic chart was run through the source with PineTS 0.13.1, an offline Pine runtime. The labels matched the charts.
- Long and short mirrors were run for the sweep, Option A, Option B, the scalp and the stop breach. They matched, except for one tick on the scalp stop.
- **Not checked:** TradingView itself, real price data, and the 4h, 1h and 30m pairs.
- PineTS shows 4h values one 4h candle later than TradingView documents. The scenarios were built so both timings give the same result.
