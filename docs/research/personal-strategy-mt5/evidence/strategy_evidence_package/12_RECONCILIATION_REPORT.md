# Reconciliation report

A second program rebuilt every trade and every result table from the raw event files and the recorded bid and ask prices. It shares no code with the study. **All direct comparisons agree. No difference is left unexplained.** Results were opened only after the trade-by-trade check (section 2) and the first line of section 3 had passed. The other lines of section 3, and C7 to C9, came afterwards. They changed no trade and no result.

## 1. Completeness

| Check | Result |
|---|---|
| Parts planned / finished / failed | 817 / 817 / 0 |
| Candle counts, reported against recounted | 817 of 817 equal |
| Unexpected files, events outside their window, events out of order | 0 |
| One line per part, with file hash | `research/results/manifest_817.csv` |

## 2. Trade by trade

| Checked | Comparisons | Differences |
|---|---|---|
| Signal times | 5,010 | 0 |
| Entry, stop and targets, Pine copy against second program | 973 | 0 |
| Duplicate trades | 1,330 | 0 |
| Missing or extra trades | 1,330 | 0 |
| Signal, order, fill and exit time; limit, fill and stop price; result before and after costs | 11,970 | 0 |
| Fill price lies inside the ask (long) or bid (short) range of that minute | 1,330 | 0 |
| Stop valid when the order was placed | 2,660 | 0 |
| Stop triggered by bid (long) or ask (short) | 1,114 | 0 |
| Session of the fill | 1,330 | 0 |
| Data used in the earlier study left out | 1,330 | 0 |
| Counts of orders, unfilled, skipped and so on | 26 | 0 |
| Data-gap flags | 1,223 | 0 |
| Start of each zone and its sessions | 7,581 | 0 |
| Four sessions of each trade | 1,330 | 0 |
| Spread-only stops, all buffers | 7,767 | 0 |
| **Total** | **46,304** | **0** |

Both target rules are included. This list covers the main Forex test and the gold test, trade by trade. The other tests were rebuilt trade by trade as well, but compared as table rows.

## 3. Every result table

| Checked | Comparisons | Differences |
|---|---|---|
| Trades, wins, total, drawdown: entry modes, buffers, pairs, groups, older data, timeframes, gold | 394 | 0 |
| Averages, profit factors, +1R and +3R rates, medians, session tables, gap and spread tables | 3,780 | 0 |
| Side groups, higher costs, stop sizes, block against imbalance, counts of setups and refusals | 223 | 0 |
| Values that use random draws (ranges, random entries), within a stated tolerance | 720 | 10, all resolved below |

The second program used its own random numbers, so the last row cannot match exactly.

## 4. Planted faults

Eleven faults were put into a copy of the results. **All eleven were found:** wrong fill time, fill price, stop, result, session, gap flag, spread event, origin candle and origin session; one duplicated and one missing trade.

## 5. Every discrepancy found

| # | Where | Expected | Observed | Resolution |
|---|---|---|---|---|
| C1 | Exported lists, fill price of every short; example EURJPY, setup 1672938900000 | 140.936 | −140.936 | Wrong sign in the export only. Fixed. Results always used the right value |
| C2 | The checker | Match plans by time and direction | Matched by zone number | Checker fixed |
| C3 | EURUSD short, signal 1702279500000 | Final target 1.07402 | 1.07239 | Exactly 10.0R was read as 9.9999R. Tolerance added to both programs |
| C3 | USDCHF short, signal 1754365800000 | Final target 0.80274 | 0.80269 | Same |
| C4 | Spread test, all 7,767 test orders | A level candle for nearly every order | None found | Wrong assumption about the start of a zone, in **both** programs. Rebuilt |
| C5 | Session in which a zone began | Time of the zone's own candle | End of leg 2 | Same cause. Rebuilt |
| C6 | One analysis run | Finished file | Stopped, out of memory | Repeated one after the other. No price-test part was hit |
| C7 | Forex, trades per week | 190 test weeks | 347 weeks | Fixed. Only `weeks` and `perweek` changed |
| C8 | Label of one side group | At the lowest price since the grab | At or beyond the grab candle extreme | Label fixed. Numbers unchanged |
| C9 | Ten random-draw values | Within tolerance | Outside | Sampling noise; see below |

**C9 in detail.** The published values were kept. These are the better ones, from 400,000 draws, where both programs agree within 0.003R:

| Value | Published | Better value |
|---|---|---|
| EURUSD, 3R, lower end (18 trades) | −0.94 | −1.12 |
| USDJPY, 3R, lower end (29) | −0.92 | −0.86 |
| Forex targets, new pairs, Outside all, lower end (17) | −0.79 | −0.87 |
| Gold targets, zone began London only, lower end (9) | −0.80 | −1.01 |
| Gold targets, short, London–New York, lower / upper end (10) | −0.88 / +0.19 | −1.02 / +0.30 |
| Gold 3R, Asia only, 99.2% upper end (20) | +1.18 | +0.99 |
| Gold 3R, confirmed Asia only, upper end (16) | +2.14 | +2.25 |
| Gold 3R, zone began London only, 99.2% upper end (12) | +1.98 | +1.66 |
| 30/5, targets, random entries reaching +3R (69) | 19.6% | 22.7% (average of 15 repeats) |

None changes a conclusion. The last one makes the 30/5 row look **less** good than published.

## 6. Outputs that were invalid and are not in this package

| Output | Why |
|---|---|
| All spread results before the correction | C4 |
| Tables by the session in which a zone began, before the correction | C5 |
| The earlier "37,393 comparisons, 0 differences" | It included 7,767 comparisons that proved nothing (C4) |
| The first final session file | C7. Replaced as a whole |

The final package was scanned: every result file equals the final snapshot, and no older version is inside.

## 7. What this check cannot show

- It proves that trades follow correctly **from the signals**. The signals come from one Pine copy. Their evidence is the 307 rule runs and 559 checks in `4_TEST_EVIDENCE.md`.
- C4 shows that two programs can share a wrong assumption. The planted faults and the real charts lower that risk. They do not remove it.
- I wrote both programs. "Independent" means separate code, not a separate person.
- The quality of the price data itself was checked for gaps, clock and negative spreads, not against a second provider.
