# Open questions

Nothing here was decided for you. The middle column is what the tests used so they could run.

## Numbers you described in words

| # | Question | Used in the tests | Chart |
|---|---|---|---|
| 1 | How big is a "significant" candle through the low? | Body at least 1 × ATR(14) and 65% of the candle. This is the source's own strong-candle test | [R01](charts/R01_taking_the_low_four_valid_ways_and_what_is_not_enough.png) |
| 2 | How many closes are "plenty"? | 3 in a row | [R01](charts/R01_taking_the_low_four_valid_ways_and_what_is_not_enough.png) |
| 3 | Clear break of leg 1: 15% or 25%? | 15%. The 25% group is shown beside it | [R03](charts/R03_second_leg_the_break_must_be_clear.png) |
| 4 | How narrow is a "narrow" imbalance? | Up to half of ATR(14) | [R08](charts/R08_entry_at_the_midpoint_of_a_narrow_imbalance.png) |
| 5 | What makes a block "strong"? | A displacement candle within three candles | [R09](charts/R09_a_strong_order_block_inside_the_imbalance.png) |
| 6 | How far is "too far" for extra legs? | No limit. Only the 300-candle life | [15E](charts/15E_your_last_example_extra_legs_do_not_cancel_the_idea.png) |
| 7 | How long after the low is taken may leg 1 start? | 500 candles, from the source | [R01](charts/R01_taking_the_low_four_valid_ways_and_what_is_not_enough.png) |

## Readings to confirm

| # | Question | Used in the tests | Chart |
|---|---|---|---|
| 1 | Same case, but the pullback reaches 75%: leg 1 is finished and leg 2 is not allowed. No entry at all? | Yes, no entry | [R17](charts/R17_a_pullback_of_75_or_more_ends_leg_1.png) |
| 2 | One small close below the low, and the next candle closes back above: a grab or only a little break? | Not a grab. The level is spent | [R01](charts/R01_taking_the_low_four_valid_ways_and_what_is_not_enough.png) |
| 3 | Closes below, one back above, closes below again: does the count go on? | No. The count ends | [R01](charts/R01_taking_the_low_four_valid_ways_and_what_is_not_enough.png) |
| 4 | A small break, then a clean retest from below and a reversal? | Not enough without a wick, a significant close or 3 closes | [R01](charts/R01_taking_the_low_four_valid_ways_and_what_is_not_enough.png) |
| 5 | Does a very small imbalance in leg 1 still count as an imbalance? | Yes, any size | [R16](charts/R16_when_leg_2_supplies_the_entry.png) |
| 6 | Entry from leg 1 when only a small internal break happened and the old high was never broken? | Allowed, as in the source documents | [05A](charts/05A_break_of_structure_which_candles_count.png) |
| 7 | Does a wick count for the 70% and 75% pullback? | Yes. Measured from high to low | [R17](charts/R17_a_pullback_of_75_or_more_ends_leg_1.png) |
| 8 | Does the 75% rule also apply on the entry timeframe? | No | [R17](charts/R17_a_pullback_of_75_or_more_ends_leg_1.png) |
| 9 | Enter at the edge of the block, or deeper inside? | Edge. Your gold trade entered about 40% inside | [15F](charts/15F_your_real_trades_against_the_order_rules.png) [R06](charts/R06_entry_at_a_valid_order_block.png) |
| 10 | "The relevant low" for the stop: the far edge of the zone? | Yes. All four of your position tools fit that | [R11](charts/R11_stop_with_a_buffer_long.png) [15F](charts/15F_your_real_trades_against_the_order_rules.png) |
| 11 | One gold pip = $0.10? | Yes. 10 pips = $1, as in your gold trade | [R14](charts/R14_gold_buffer_sizes_on_a_real_setup.png) |
| 12 | Countertrend scalp: zone stop when the 1-minute stop is on the wrong side? | Yes | [10D](charts/10D_countertrend_scalp_stop_behind_the_zone.png) |
| 13 | A close exactly on the level | Not a break | [R02](charts/R02_second_leg_a_wick_alone_is_not_a_break.png) |
| 14 | 4h setups need a daily trend filter, because the 4h filter cannot judge a 4h chart | Daily filter, results reported apart | [01C](charts/01C_which_timeframes_go_together.png) |
| 15 | May one taken low start several setups? | Yes, as in the source | [13C](charts/13C_rejected_the_entry_stage.png) |
| 16 | A setup with an imbalance but no block | Allowed | [R07](charts/R07_entry_at_the_end_of_the_imbalance.png) |
| 17 | How near may untouched equal lows lie below a long before the trade is refused? | Not in the tests. Suggestion: refuse when they lie within one risk (1R) below the stop | [R15A](charts/R15A_a_long_that_your_liquidity_rule_refuses.png) |
| 18 | How equal must equal lows be? | Within 0.10 × ATR(14), as in the source | [02B](charts/02B_equal_lows_higher_timeframe_levels_and_what_each_level_may_d.png) |
| 19 | Do session opens and daily lows also forbid an entry, or only equal lows? Some daily low lies below almost every long | Not in the tests | [02B](charts/02B_equal_lows_higher_timeframe_levels_and_what_each_level_may_d.png) |
| 20 | May equal highs nearer than 10R be the final target? | No. Only 10R to 20R | [02B](charts/02B_equal_lows_higher_timeframe_levels_and_what_each_level_may_d.png) |
| 21 | May taking equal lows, or a session level, start a setup by itself? | No | [02B](charts/02B_equal_lows_higher_timeframe_levels_and_what_each_level_may_d.png) |

## Sessions and time

| # | Question | Used in the tests |
|---|---|---|
| 1 | Which hours do you really trade? | None are blocked. The usual session hours are used only to group results |
| 2 | The source's Asia session is 00:00 to 09:00 **Tokyo** time, which is 15:00 to 24:00 UTC. That looks like UTC hours typed in with a Tokyo clock. Which did you mean? | The source value inside the code; 09:00 to 18:00 Tokyo in the session study |
| 3 | When does a trading day start: 00:00 UTC, 17:00 New York, or your broker's midnight? | 00:00 UTC |

## Still undefined

Order type, order lifetime, partial size at 3R, break-even, trailing, position size, and what to do when two pairs signal together.

## Conflicts inside the old documents

- **Same candle expires and breaks a block:** the code says expired, your recorded decision says invalidated. No effect on entries.
- **Custom "Open" level as a trigger:** a test accepts it, the text forbids it. Left as it is.
- **Breaker blocks** have one ending ("failed retest") that is not in the documents. Context only.
- **A custom "High" typed in below the current price** is read as broken at once. Only possible with manual levels, which are off by default.
