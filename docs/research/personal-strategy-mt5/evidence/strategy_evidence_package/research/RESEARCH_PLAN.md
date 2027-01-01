# Research plan, fixed before any profit result was seen

31 December 2026. Diagnostic study of the owner's clarified rules. The NO-GO for EA development stays in force whatever the result.

Seen before writing this: event counts from one 45-day EURUSD speed test (exposed data). No trade outcome was computed.

## Rules under test (research copy `research.pine`)
- **R1 Zone life.** A zone is *left* at the first closed setup-timeframe candle whose whole range is clear of the zone on the trade side. The first later candle that touches the zone's near edge consumes it, before or after confirmation.
- **R2 Breaks.** The second leg, the setup's BOS and the entry-timeframe second leg need a close beyond the level. An equal close does not count. Liquidity grabs still use wicks.
- **R3 Stop.** Structural level (block's far edge; the protected low/high for Option B) plus a buffer. No maximum stop. No ATR cap.
- **R4 Entry reference.** Block near edge; imbalance end; imbalance midpoint when narrow. The imbalance is the first three-candle gap of the qualifying leg.
- Plans whose level has traded beyond before publication are refused.

## Assumptions that are not the owner's rules
- *Narrow* = gap height of at most 0.5 x ATR(14) on the setup timeframe.
- *Strong block* = a displacement candle (existing source thresholds) within three candles of the block.
- *Imbalance containing a block* = the block is the gap's first candle, or their price ranges overlap.
- Orders: limit order one minute after the setup-timeframe candle closes, 24 h life, half closed at 3R, rest at the target or stop, fixed stop. Same as the previous study.
- Costs: recorded bid/ask, 0.7 pip commission, 0.2 pip stop slippage. Stress: +0.3 pip spread, 1.0 pip stop slippage.

## Data
| Set | Content | Use |
|---|---|---|
| Exposed | EURUSD, GBPUSD, USDJPY 2021-2025 | Comparison with earlier variants only |
| New pairs | USDCAD, GBPNZD, AUDUSD, NZDUSD, USDCHF, EURJPY, GBPJPY, EURGBP, 2023-2025 | Out-of-sample by instrument |
| New time | All 11 pairs, 2026 (no data 1 May to 9 August) | Out-of-sample by time |

New pairs share currencies and dates with the exposed pairs, so they are not fully independent. The 2026 set is the cleanest.

## Tests (fixed list, no search)
1. Entry modes A to E at a 1-pip buffer, 15m setups with 1m entries.
2. Buffers 0, 0.5, 1, 1.5, 2, 2.5, 3 pips on mode D. Reported in full; none selected.
3. Timeframe pairs 30m/1m, 30m/5m, 1h/1m, 1h/5m, 4h/15m, 4h/30m on the new sets, mode D, 1 pip. 4h charts use the default 4h filter (expected: rejects all) and a daily filter. The filter is never switched off to create trades.
4. Reference: random entries with the same pair, direction, risk and hour in another week.

## Primary outcome
Mode D, 1-pip buffer, 15m/1m, both new sets pooled: average R after baseline costs with a 95% interval from resampling calendar weeks, and the share reaching +3R before the stop against random. Target rule: documented 10-20R liquidity target. A second line without a target rule (exit at 3R) uses every filled signal.

## Decision rule
Another full research cycle is recommended only if the primary interval lies above zero **or** the +3R share beats random with an interval above zero, and the result does not come from one pair or one year. Fewer than 100 filled trades is reported as inconclusive.

## Amendment 1 (gold, written before any gold result)
- Data: Exness XAUUSD ticks, January 2024 to December 2026, turned into bid/ask minutes. Never used before. Quoted to $0.001; median spread about $0.11.
- One gold pip = **$0.10**. The owner's annotated gold trade has its stop about $1 beyond the zone, which is 10 such pips. With $0.01, 10 pips would be $0.10, less than the spread. There is no industry standard, so this needs the owner's confirmation.
- Buffers 1, 5 and 10 pips ($0.10, $0.50, $1.00), mode D, 15m/1m. Mode comparison at 5 pips.
- Costs: recorded spread + $0.07 commission + $0.05 stop slippage. Stress: +$0.10 spread, $0.20 slippage.
- Gold is reported separately and is not part of the primary outcome.

## Amendment 2 (the owner's later answers; written before any profit result was computed)
All market runs made under earlier rule versions were discarded without looking at profit.
- **R5 Taking the low (high).** Valid ways: a wick beyond that closes back; one **significant** candle that closes beyond; **several** candles in a row that close beyond (with or without a retest before the reversal). One small close beyond is not enough. *Significant* = the source's displacement candle (body at least 1 x ATR(14) and 65% of the range). *Several* = 3 closes in a row (assumption). A deeper low afterwards does not cancel it. The two legs must then complete. Same on the entry timeframe.
- **R6 Break size.** The best close of leg 2 lies beyond leg 1's extreme by at least **15%** of leg 1's height, on both timeframes. The owner said "about 15/25% or more". 25% on the setup timeframe is reported beside it as one fixed comparison.
- **R7 Option B.** Leg 2's block and imbalance are used when leg 1 has no imbalance **and** only leg 2 closes beyond the last swing high (low) of the move into the grab. A pullback above 70% is an optional extra: reported beside it as one fixed comparison. Leg 2 needs momentum and its higher low (lower high) must hold, as documented.
- **R8 Deep pullback.** A pullback of 75% or more of leg 1 ends leg 1's zones. Leg 2's zone may still be used under R7.
- **Structure break for Option A.** The documented BOS, or a close beyond the last swing high (low) of the move into the grab. The second form is reported separately.
- **Countertrend scalp stop.** The documented stop when it lies behind the entry, otherwise the zone's structural level.
- **Diagnostic.** Setups whose first leg starts at the furthest price since the grab against the rest. Report only.
- 1h/1m jobs are cut into 80-day pieces because of a runtime history limit.

Fixed comparisons are descriptive. None of them can replace the primary result.

## Amendment 3 (the owner's correction, written before any profit result was computed)
A market run on the previous wording of R7 was stopped after about 40 of 817 files and set aside without looking at profit.
- **R7 replaced.** Leg 2 supplies the entry when leg 1 has **no imbalance** (always needed) **and at least one** of the other two holds: the pullback took more than 70% of leg 1, or only leg 2 closes beyond the last swing high (low) of the move into the grab. Condition 1 alone is never enough. In every case one of the legs must have closed beyond that last swing high (low).
- If leg 1 has an imbalance, leg 2 never replaces it, even when conditions 2 and 3 both hold (reading of "the first is very very important"; to confirm).
- 70% and 75% are measured on the **whole first leg**, from its lowest wick to its highest wick (long). Not on the imbalance or the block.
- Results of leg-2 setups are split by which conditions held: 1+2+3, 1+3, 1+2.

## Amendment 4 (named experiment "2+3", written before any profit result was computed)
The owner's words leave one case open: the pullback exceeds 70% and only leg 2 breaks the old high, but leg 1 contains an imbalance. Two separate questions follow: *is the setup valid?* and *which leg supplies the entry?*
- **Primary reading (unchanged).** Condition 1 is mandatory for a leg-2 entry. Below 75% the setup is valid and leg 1 supplies the entry. From 75% leg 1 is finished and there is no setup.
- **Experiment 2+3.** Any two conditions suffice. The setup is valid at both depths and leg 2 supplies the entry. File `x_fvgok.pine`, 15m/1m, all pairs and gold, mode D, same buffer and costs.
- Reported: how often the case occurs, and the results of the affected setups under both readings. The experiment cannot replace the primary reading, whatever it earns.

## Amendment 5 (written before any profit result was computed)
- **Amendment 4 withdrawn.** The owner confirmed: with a pullback above 70%, only leg 2 breaking the old high, and an imbalance in leg 1, **leg 1 stays the entry source**. The experiment "2+3" was tested on drawings only. (The file `x_fvgok` ignores condition 1 altogether, so it is a wrong copy, not a clean "any two" version.) It is not run on market data. The number of setups that end because the pullback reached 75% is reported.
- **Session analysis**, descriptive only. No session filter is added to the strategy and none is recommended from these results alone.
  - Definitions, each in its own local time with daylight saving: Asia 09:00-18:00 Tokyo, London 08:00-17:00 London, New York 08:00-17:00 New York. London and New York equal the source defaults. The source's Asia default, 00:00-09:00 Tokyo, is 15:00-24:00 UTC and overlaps New York; it looks like UTC hours entered with a Tokyo time zone. It is reported as a suspected defect and left unchanged in the code under test, where session highs and lows can serve as targets. They are conventional hours, **not** confirmed trading windows of the owner.
  - Exclusive windows: Asia only; Asia-London; London only; London-New York; New York only; outside all. Inclusive counts (any time inside a session) are reported as well.
  - Four moments per trade: first leg begins (recovered from the logged pullback), setup confirmed, entry signal, order filled. Performance is grouped by the fill window; the other moments are cross-tabulated.
  - Per window: orders, fill rate, minutes to fill, trades, average R with a weekly interval, +1R and +3R rates, drawdown, losses within 5 and 30 minutes, spread at fill, 15-minute range before the fill, gaps through the stop, and how far price ran past the stop in the minute it was hit.
  - Real slippage cannot be measured from candles. The last two are upper-bound proxies.
  - With six windows, four moments and two exits some differences will appear by chance. Differences are called evidence only if their interval, widened for six comparisons (99.2%), excludes the average of the other windows and the sign holds in both new data sets.
- **Day boundary.** Daily and 4h candles start at 00:00 UTC in this study. The share of days on which the previous-day high or low differs under a 17:00 New York day is reported.
- **Correction to Amendment 5, still before any profit result.** The start of the first leg is not logged directly. The study uses the logged time of the zone's origin candle instead (the entry block, or the first candle of the imbalance). For leg-1 entries that is where leg 1 starts; for leg-2 entries it is where leg 2 starts. It is called *zone origin* in the tables.

## Amendment 6 (written before any profit result was computed)
- **Exact limits.** New drawings at exactly 70%, one tick deeper, one tick above 75% and exactly 75%, for all four combinations of "imbalance in leg 1" and "who closed above the old high".
- **Data gaps.** All 11 pairs miss the same weeks (longest: 1 May to 9 August 2026). Reported: setups, orders and trades near a gap. One fixed sensitivity: the primary result without trades held across a gap of more than 4 days and without setups confirmed in the first 14 days after one. The primary result itself is not changed.
- **Spread and the stop.** The candles here are midpoints, so both directions lose half a spread of buffer. On an MT5 bid chart a short loses the whole spread and a long nothing. Reported per buffer: share of stop-outs in which the chart price (bid) never reached the stop. The buffer is never adjusted.
- **Sessions in two parts.** Part A (where setups form, confirm, signal and fill; waiting times, spread, range, stop behaviour) contains no profit figure. Part B holds performance.

## Amendment 7 (written before any profit result was computed)
- **Spread test with MT5 conventions.** Long stops trigger on bid, short stops on ask (MetaTrader help). The structural level is read again from the **bid** high or low of the same origin candle, wherever the study's level is that candle's midpoint extreme; other orders are counted and left out. Stop = bid level plus or minus the unchanged buffer. Counted, without results: shorts already invalid when the order would be placed only because of the spread; stops triggered by ask while the bid high of that minute stayed below the stop; and of these, how many bid never reached the stop in the following 24 hours. Longs are shown for comparison.
- **Reconciliation.** A separate program, sharing no code with the study, checks every manifest line, recounts candles, checks that the windows join without holes or overlaps, re-simulates every primary trade minute by minute and recomputes the summary figures from the exported trade list.

## Correction log (all before any profit result was computed)
| # | Found by | Where | Expected | Observed | Resolution |
|---|---|---|---|---|---|
| C1 | recon2, first dry run | Exported trade lists, every short | Fill price 140.936 (example EURJPY, zone 1672938900000) | -140.936 | Display error in the export only: the simulator works with direction x price. Export corrected; results were computed from the right value |
| C2 | recon2, first dry run | The checker itself | Match Pine plans by time and direction | Matched by zone number | Checker corrected |
| C3 | recon2, second dry run | EURUSD short, signal 1702279500000; USDCHF short, signal 1754365800000 | Final target 1.07402 and 0.80274, both exactly 10.0R (Pine) | 1.07239 and 0.80269 (both Python programs) | Rounding made 10.0R read as 9.9999R. The rule includes 10R. Tolerance of 0.000001R added to both programs |
| C4 | planted-fault test | Spread test, all 7,767 test orders of the partial data | A level candle for nearly every order | "No level" for every order, in **both** programs | The logged setup time is the end of leg 2, not the origin candle. Both programs had the same wrong assumption, so their agreement proved nothing. The candle is now found from its exact logged price; the second program walks back candle by candle |
| C5 | same cause | Sessions, "zone origin" | Time of the block or first imbalance candle | Time of the end of leg 2 | Found from the exact logged prices of the block or imbalance. Shares not found are reported. The column of the export is renamed leg2_end_ms |
| C6 | the system | One analysis run of `ses.py` and one of `gapsp.py` at 16:0x UTC | Finished files | Killed: out of memory, because four analysis scripts ran beside the price test | No price-test part was hit. Scripts rerun one after the other |

### Outputs made invalid by C4 and C5, and replaced
| Output | Why invalid | Replaced by |
|---|---|---|
| `res_spread.json`, `spread_events.json` of every run before the fix | No structural level was matched, so nothing was tested | New files, level taken from the real candle |
| `res_ses.json`: "zones that began here", origin tables, same-window and cross-session groups | Used the end of leg 2 as the start | New files, origin from the exact logged prices |
| "Spread event: 7,767 comparisons, 0 differences" and the total of 37,393 | Both programs shared the wrong assumption | New totals after the correction, with zone origins checked one by one |
Not affected: trades, prices, results, confirmation, signal and fill sessions, gap flags. None of them uses the origin time.

### What the final check covers
Eleven planted faults: the first nine, plus a wrong origin candle and a wrong origin session. `recon3.py` recomputes every other result table from the raw events.

## Corrections after the full run (results already known; none changes a trade or a result)
| # | Found by | Where | Expected | Observed | Resolution |
|---|---|---|---|---|---|
| C7 | reading the session table | Forex, "trades per week" | 190 weeks with test data | Divided by 347 weeks, including 2020 to 2022, where the new pairs were not tested | Fixed in `ses.py`. Only the fields `weeks` and `perweek` changed. The second program now checks them |
| C8 | drawing chart R15A | Diagnostic group "Leg 1 starts at the lowest point" | A leg 1 that starts at the lowest price since the grab | The code compares with the grab candle only | Label corrected to "at or beyond the grab candle extreme". Numbers unchanged |
| C9 | recon4 | 10 of 720 comparisons that use random draws | Within the stated tolerance | Outside it, nearly all in groups of 9 to 29 trades | Checked one by one in `resolve10.py`. With 400,000 draws both programs agree within 0.003R; the random entry rate for 30/5 agrees over 15 seeds (22.6% and 22.8%). Published values were not replaced; the exact ones are listed in the reconciliation report |

## Amendment 8: rule given after the results were known
The user stated that untouched equal lows and highs are targets and must not be traded against; session opens and daily highs and lows are liquidity too. The research copy lacks this. No price test was rerun. `eqlow.py` only counts affected trades in the final trade lists; it is exploratory.
