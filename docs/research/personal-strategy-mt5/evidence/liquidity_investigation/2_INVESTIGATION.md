# Liquidity investigation

**Research only.** Everything here uses prices and signals that were already tested once. No threshold is preferred and none is a rule. Your decisions are in [1_DECISIONS.md](1_DECISIONS.md).

## Main findings

1. **My earlier claim was wrong.** The research copy did not follow all confirmed rules. Section 6 lists what it affects.
2. **No written rule covers the refused long.** The source says nothing about untouched lows behind a long's stop. Your correction adds a rule.
3. **"Equal lows" has two meanings in practice.** Under a strict meaning, 27% of the Forex orders have such a level between the entry and 1R beyond the stop. Under the source's own meaning it is 61%.
4. **Two more faults in the finished test.** 52-week levels never existed in it. It also forgot older untouched levels: 680 of the 801 signals without a 10–20R target had one.
5. **Nothing tried here made the Forex 15m/1m result positive.** Very strict refusals leave too few trades to judge.
6. **The effect on starting setups is unknown.** It needs a new run.

Words used here: **R** is the distance from entry to stop. **Behind the entry** means lows below a long, or highs above a short. **Target side** means highs above a long, or lows below a short. **Untouched** means no candle has traded beyond the level since it formed.

## 1. The original liquidity rules

| Level | In the source | Can start a setup | Can be the final target | Can refuse an entry | Status |
|---|---|---|---|---|---|
| Equal highs, equal lows | Yes, lines 2227–2261 | No, "Context only" (can be switched on) | Yes | No | Source implements; your correction adds "do not enter against them" |
| Swing highs, lows (20 and 50 candles) | Yes, 2514–2527 | Yes | Yes | No | Documented, ADR-021 |
| Previous day high, low | Yes, 2533–2536 | Yes | Yes | No | Documented, ADR-021 |
| Previous week, month | Yes, 2540–2550 | Yes | Yes | No | Documented, ADR-021 |
| 52-week high, low | Yes, 2554–2557 | Yes | Yes | No | Documented. **Missing from every test** |
| Session highs, lows (Asia, London, New York, overlap) | Yes, 2572–2648 | No, "contextual only" | Yes | No | Documented, ADR-021 |
| Session opens | Yes, 2572–2648 | No | **Never** | No | You named them as liquidity. The source gives them no direction and uses them up on their own first candle |
| 4h, daily, weekly swings | Yes, 2265–2302 | No by default | Yes | No | Documented, ADR-023 |
| Your own custom levels | Yes, off | If you choose | Yes | No | Not used in the tests |

**The levels were never equal in importance.** ADR-021 separates levels that may start a setup from levels that are only context.

| Question | Answer from the source and your earlier messages | Kind |
|---|---|---|
| Must liquidity be taken before entry? | Yes, one level of the "can start a setup" kind on the side the move comes from: a low before a long. The entry timeframe also needs a low taken. Neither has to be the nearest low | Confirmed and implemented |
| Must *equal* lows below a long be taken first? | Not in any document. It is one way to read your correction | **Unresolved** |
| Can opposing liquidity be the target? | Yes. Untouched highs for a long: nearest one 10R to 20R away (ADR-036). For trades against the trend: nearest one beyond 3R (ADR-035) | Confirmed and implemented |
| May a target be nearer than 10R? | ADR-036 says to ignore those. Your correction says equal levels "should be targets", without a distance | **Unresolved** |
| Does liquidity move the stop? | Not in the code. You wrote that the buffer should reduce the chance of price taking liquidity "immediately around the structural level", and that it depends on "nearby liquidity". No formula was given | **Unresolved** |
| How near is "against"? | Nowhere defined. The 1R in my last package was my number | **My assumption, not a rule** |

**History:** equal levels appear in the source from commit `df1d17e`, already as "Context only". The opposing-liquidity target came with `ebe375d`, the 10–20R range with `f1ded24` and `6494d4e`. No later commit adds a refusal.

**Your words:** "Whenever there is equal lows, those equal lows are liquidity zones that price will always take out most times so trades should not be entered against those places but instead they should be targets. Other liquidity zones are session opens, daily highs and lows, and so on."

## 2. The refused long, R15A

![L1](charts/L1_the_refused_long_rebuilt_from_raw_prices.png)

USDCHF, 24 December 2026, times UTC.

| Fact | Value |
|---|---|
| Three lows | 04:30 at 0.863615, 06:00 at 0.863625, 07:00 at 0.863625 |
| Known as equal lows | 06:45 for the first two, 07:45 for the third |
| Equal by the source's rule? | Yes. 0.1 pip apart, well inside its tolerance of 0.10 ATR |
| Untouched when the order was placed at 12:46? | Yes |
| Entry, stop, risk | 0.864575, 0.863910, 6.65 pips |
| Lows below the entry | 9.50 to 9.60 pips, 1.43R to 1.44R |
| Lows below the stop | 2.85 to 2.95 pips, 0.43R to 0.44R |
| Final target | 0.8718925, equal highs 11.0R away; 82.7 to 82.8 pips from the lows |
| What happened | Filled 13:03, stopped 13:34 (−1.14R). The lows were taken at 14:09. Low of the move 0.861345 at 15:18 |

- **Do they qualify?** As equal lows, yes. As a reason to refuse, no source rule says so; your correction does.
- **Was the stop in the way?** Yes. Price had to pass the stop to reach the lows. The buffer was a fixed 1 pip behind the entry structure at 0.864015 and did not look at the lows.
- **The lowest of the three was also a swing low.** Under the source it could start a later setup, but only once taken.
- **Why the code allowed it:** it stored the lows as "Context only" (line 1134). The order step checks only levels on the target side (line 1945). No step compares untouched lows with the entry or stop.

**The same for a short:** chosen by a fixed rule, the last filled short of the 3R test with intact equal highs up to 0.5R beyond the stop. NZDUSD, 7 December 2026: entry 0.540855, stop 0.541180, equal highs 0.541235. That is 1.17R above the entry and 0.17R beyond the stop. It lost 1.28R.

![L2](charts/L2_the_same_situation_for_a_short.png)

## 3. How near are the levels?

![L4](charts/L4_how_close_is_the_nearest_untouched_level_behind_the_entry.png)

Share of orders with at least one untouched level of that kind between the entry and the given distance **beyond the stop**. Forex 15m/1m, 1239 orders, one per setup.

| Category | Between entry and stop | Up to 0.25R | 0.5R | 1R | 1.5R | 2R | Long, 1R | Short, 1R |
|---|---|---|---|---|---|---|---|---|
| Equal, both intact | 14% | 19% | 21% | 27% | 31% | 34% | 27% | 26% |
| Equal, as stored | 46% | 52% | 56% | 61% | 65% | 67% | 58% | 64% |
| Swing 20/50 | 27% | 38% | 48% | 60% | 68% | 72% | 58% | 62% |
| Previous day | 15% | 22% | 28% | 39% | 47% | 53% | 36% | 42% |
| Previous week/month | 1% | 1% | 2% | 4% | 5% | 7% | 4% | 4% |
| 4h/daily/weekly swing | 7% | 12% | 16% | 23% | 29% | 33% | 23% | 22% |
| Session high/low | 38% | 47% | 55% | 65% | 71% | 76% | 64% | 67% |
| Session open | 6% | 7% | 8% | 11% | 14% | 17% | 13% | 10% |

**By market, up to 1R beyond the stop:**

| Market | Orders | Equal, both intact | Equal, as stored | Swing 20/50 | Previous day | Previous week/month | 4h/daily/weekly swing | Session high/low | Session open |
|---|---|---|---|---|---|---|---|---|---|
| Forex 15m/1m | 1239 | 27% | 61% | 60% | 39% | 4% | 23% | 65% | 11% |
| Forex 30m/1m | 792 | 24% | 59% | 52% | 62% | 8% | 41% | 77% | 22% |
| Forex 30m/5m | 456 | 32% | 67% | 62% | 74% | 12% | 50% | 86% | 24% |
| Forex 1h/1m | 528 | 20% | 48% | 41% | 75% | 20% | 51% | 84% | 44% |
| Forex 1h/5m | 310 | 26% | 57% | 48% | 82% | 23% | 59% | 86% | 45% |
| Forex 4h/15m | 91 | 18% | 36% | 38% | 80% | 60% | 41% | 76% | 77% |
| Forex 4h/30m | 68 | 22% | 38% | 37% | 81% | 68% | 41% | 75% | 78% |
| Gold 15m/1m | 111 | 17% | 54% | 56% | 35% | 4% | 21% | 68% | 10% |

**By target setup, up to 1R beyond the stop, Forex 15m/1m:**

| Target setup | Equal, both intact | Equal, as stored | Swing 20/50 | Previous day | Previous week/month | 4h/daily/weekly swing | Session high/low | Session open |
|---|---|---|---|---|---|---|---|---|
| all orders (3R test) | 27% | 61% | 60% | 39% | 4% | 23% | 65% | 11% |
| orders with a 10-20R target | 24% | 58% | 63% | 41% | 5% | 23% | 62% | 9% |

- Longs and shorts look alike.
- On 1h and 4h setups, previous-day and session levels are near most of the time, because the stops are wider.
- **52-week levels** are 0% because the test never had them. With them restored, about 1% of Forex 15m/1m orders have one up to 2R beyond the stop.
- **Two meanings of equal levels.** *As stored:* the source averages the two prices and does not mind if price went through the first low before the second formed. *Both intact:* neither low has been traded through. The two differ by more than a factor of two.
- **Session opens** use an assumption: untouched from the candle after the opening candle until price returns.

Every single level with its price, pips, R from the entry, R beyond the stop and distance to the final target is in `tables/levels_per_signal.csv` (levels up to 25R away). All bands, split by direction and target setup, are in `tables/distance_bands.csv`.

**Does price go to these levels more often than elsewhere?**

![L5](charts/L5_does_price_go_to_these_levels_more_often_than_elsewhere.png)

I compared each level with a price equally far away on the other side. Within 24 hours the difference is small for every category (−1.5 to +2.8 points), and every range includes zero. For equal levels it is 35% against 37% (both intact) and 47% against 48% (as stored). Within five days swing levels were reached more often: 70% against 64%, range +1 to +10 points. This was measured only at moments with a setup in the other direction, so it does not disprove your observation in general.

## 4. Different targets

**Your target rule is unchanged.** These are experiments. The recorded signals were replayed in time order with one position per pair. This is not a full rerun (section 6). Forex 15m/1m:

| Reading | Orders | Filled | Trades | Ended at the stop | First / last target reached | Average before costs | Average after costs | 95% range | Profit factor | Worst drop | Costs per trade |
|---|---|---|---|---|---|---|---|---|---|---|---|
| **Used in the test:** half at 3R, half at nearest level 10–20R | 616 | 67% | 400 | 95% | 21% / 5% | −0.27R | −0.39R | −0.58R to −0.20R | 0.57 | 176R | 0.12R |
| Same, but no level is forgotten | 1146 | 69% | 724 | 93% | 21% / 7% | −0.16R | −0.27R | −0.42R to −0.11R | 0.70 | 215R | 0.11R |
| **Comparison in the test:** all at 3R | 1239 | 69% | 823 | 79% | 21% / 21% | −0.15R | −0.26R | −0.36R to −0.14R | 0.71 | 214R | 0.11R |
| All at nearest level of any kind, at least 0R away | 1171 | 70% | 783 | 80% | 20% / 20% | −0.27R | −0.37R | −0.49R to −0.24R | 0.59 | 303R | 0.11R |
| All at nearest level of any kind, at least 1R away | 1165 | 69% | 777 | 82% | 18% / 18% | −0.26R | −0.37R | −0.49R to −0.24R | 0.60 | 299R | 0.11R |
| All at nearest level of any kind, at least 3R away | 1102 | 69% | 723 | 86% | 14% / 14% | −0.19R | −0.30R | −0.45R to −0.14R | 0.69 | 232R | 0.11R |
| All at nearest equal highs/lows (both intact), at least 1R away | 1115 | 70% | 724 | 90% | 10% / 10% | −0.35R | −0.47R | −0.64R to −0.27R | 0.54 | 338R | 0.11R |
| All at nearest equal highs/lows (both intact), at least 3R away | 1097 | 70% | 699 | 93% | 7% / 7% | −0.34R | −0.45R | −0.66R to −0.21R | 0.57 | 313R | 0.11R |
| Half at nearest level of any kind (at least 1R), half at 10–20R | 616 | 67% | 400 | 95% | 16% / 5% | −0.30R | −0.43R | −0.63R to −0.22R | 0.55 | 195R | 0.12R |
| Half at nearest equal highs/lows (at least 1R), half at 10–20R | 566 | 67% | 366 | 97% | 7% / 5% | −0.48R | −0.61R | −0.83R to −0.38R | 0.42 | 228R | 0.13R |

- In the rows with half and half, "ended at the stop" includes trades that had already banked the first half.
- "Any kind" leaves out session opens. With opens the results are in `tables/outcomes_all_readings.csv`.
- **Nearer targets were reached more often than 10–20R, but not often enough.** Every average stays below zero, and so does every range.

**Refuse when a level on the target side is too near the entry** (your current targets):

| Reading | Orders | Filled | Trades | Ended at the stop | First / last target reached | Average before costs | Average after costs | 95% range | Profit factor | Worst drop | Costs per trade |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Equal, both intact, nearer than 1R | 615 | 67% | 399 | 95% | 21% / 5% | −0.27R | −0.39R | −0.58R to −0.20R | 0.57 | 175R | 0.12R |
| Equal, both intact, nearer than 2R | 603 | 67% | 392 | 95% | 20% / 5% | −0.29R | −0.41R | −0.60R to −0.21R | 0.55 | 180R | 0.12R |
| Equal, both intact, nearer than 3R | 579 | 66% | 375 | 95% | 21% / 5% | −0.26R | −0.39R | −0.58R to −0.18R | 0.58 | 164R | 0.13R |
| Any level except opens, nearer than 1R | 605 | 66% | 391 | 95% | 21% / 5% | −0.26R | −0.39R | −0.58R to −0.19R | 0.57 | 171R | 0.12R |
| Any level except opens, nearer than 2R | 555 | 65% | 351 | 96% | 18% / 4% | −0.38R | −0.50R | −0.68R to −0.31R | 0.46 | 197R | 0.13R |
| Any level except opens, nearer than 3R | 476 | 62% | 292 | 96% | 19% / 4% | −0.36R | −0.50R | −0.68R to −0.29R | 0.46 | 161R | 0.13R |

## 5. Refusing trades with a level behind the entry

![L6](charts/L6_what_different_readings_would_have_done.png)

Each cell shows trades and average after costs. A level between entry and stop also refuses. ° means the 95% range includes zero.

**Your current targets** (without refusal: 400 trades, −0.39R):

| Levels that refuse | 0.25R | 0.5R | 1R | 1.5R | 2R |
|---|---|---|---|---|---|
| Equal, both intact | 328: −0.44R | 319: −0.42R | 305: −0.46R | 293: −0.44R | 284: −0.43R |
| Equal, as stored | 208: −0.49R | 196: −0.46R | 180: −0.42R | 172: −0.41R | 163: −0.40R |
| Swings | 241: −0.52R | 193: −0.41R | 149: −0.43R | 121: −0.57R | 106: −0.61R |
| Previous day | 300: −0.42R | 270: −0.40R | 233: −0.40R | 206: −0.49R | 184: −0.43R |
| Previous week, month | 393: −0.40R | 392: −0.40R | 379: −0.38R | 371: −0.39R | 360: −0.40R |
| 4h, daily, weekly swings | 354: −0.45R | 338: −0.47R | 313: −0.49R | 295: −0.49R | 280: −0.49R |
| Session highs, lows | 236: −0.53R | 199: −0.51R | 157: −0.54R | 130: −0.58R | 110: −0.54R |
| Session opens | 382: −0.41R | 380: −0.41R | 373: −0.42R | 363: −0.44R | 351: −0.43R |
| The four you named together | 175: −0.59R | 137: −0.54R | 93: −0.62R | 75: −0.65R | 54: −0.54R |
| All except opens | 101: −0.63R | 79: −0.57R | 46: −0.25R ° | 31: −0.45R ° | 21: −0.31R ° |

**All at 3R** (without refusal: 823 trades, −0.26R):

| Levels that refuse | 0.25R | 0.5R | 1R | 1.5R | 2R |
|---|---|---|---|---|---|
| Equal, both intact | 669: −0.27R | 646: −0.26R | 603: −0.29R | 574: −0.29R | 550: −0.28R |
| Equal, as stored | 408: −0.33R | 376: −0.30R | 335: −0.27R | 306: −0.28R | 287: −0.31R |
| Swings | 505: −0.29R | 420: −0.27R | 327: −0.27R | 265: −0.36R | 223: −0.45R |
| Previous day | 640: −0.23R | 587: −0.24R | 507: −0.25R | 449: −0.30R | 395: −0.29R |
| Previous week, month | 814: −0.26R | 812: −0.26R | 791: −0.26R | 783: −0.26R | 769: −0.26R |
| 4h, daily, weekly swings | 726: −0.24R | 692: −0.26R | 638: −0.28R | 599: −0.30R | 567: −0.30R |
| Session highs, lows | 444: −0.37R | 372: −0.40R | 288: −0.38R | 238: −0.38R | 202: −0.39R |
| Session opens | 771: −0.27R | 764: −0.29R | 739: −0.27R | 716: −0.27R | 689: −0.28R |
| The four you named together | 339: −0.42R | 270: −0.42R | 189: −0.42R | 152: −0.44R | 114: −0.42R |
| All except opens | 197: −0.43R | 153: −0.46R | 96: −0.32R ° | 71: −0.36R ° | 55: −0.43R |

**Full figures at 1R, your current targets.** 1R is shown only because it was in the earlier package:

| Reading | Orders | Filled | Trades | Ended at the stop | First / last target reached | Average before costs | Average after costs | 95% range | Profit factor | Worst drop | Costs per trade |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Equal, both intact | 467 | 67% | 305 | 95% | 18% / 5% | −0.34R | −0.46R | −0.67R to −0.24R | 0.51 | 150R | 0.12R |
| Equal, as stored | 260 | 70% | 180 | 94% | 19% / 6% | −0.29R | −0.42R | −0.68R to −0.13R | 0.55 | 85R | 0.13R |
| Swings | 228 | 66% | 149 | 96% | 21% / 4% | −0.30R | −0.43R | −0.70R to −0.13R | 0.51 | 75R | 0.13R |
| Previous day | 360 | 66% | 233 | 95% | 21% / 5% | −0.27R | −0.40R | −0.62R to −0.17R | 0.56 | 107R | 0.13R |
| Session highs, lows | 233 | 68% | 157 | 96% | 18% / 4% | −0.40R | −0.54R | −0.78R to −0.26R | 0.43 | 92R | 0.14R |
| Session opens | 561 | 68% | 373 | 95% | 20% / 5% | −0.30R | −0.42R | −0.60R to −0.23R | 0.54 | 178R | 0.13R |
| The four you named together | 142 | 66% | 93 | 97% | 16% / 3% | −0.47R | −0.62R | −0.93R to −0.23R | 0.37 | 67R | 0.15R |
| All except opens | 67 | 69% | 46 | 93% | 22% / 7% | −0.11R | −0.25R | −0.82R to +0.48R | 0.72 | 22R | 0.15R |

- No refusal distance gives a positive average.
- Only strict readings, or a few with nearest-level targets, have a range that includes zero. The strict ones have 96 trades or fewer.
- **"Refused" was tried in two ways:** the setup may signal again later, or it is lost. For equal levels the trades were the same.

**Gold, 5-pip buffer:**

| Reading | Orders | Filled | Trades | Ended at the stop | First / last target reached | Average before costs | Average after costs | 95% range | Profit factor | Worst drop | Costs per trade |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Half 3R, half 10–20R | 56 | 67% | 34 | 94% | 24% / 6% | −0.16R | −0.19R | −0.74R to +0.57R | 0.76 | 11R | 0.02R |
| All at 3R | 111 | 69% | 73 | 74% | 26% / 26% | +0.12R | +0.10R | −0.34R to +0.55R | 1.13 | 14R | 0.02R |
| All at nearest level, at least 3R | 96 | 69% | 63 | 78% | 22% / 22% | +0.27R | +0.25R | −0.35R to +0.92R | 1.32 | 10R | 0.02R |
| All at 3R, refuse equal (both intact) within 1R | 92 | 69% | 61 | 74% | 26% / 26% | +0.14R | +0.12R | −0.36R to +0.63R | 1.16 | 9R | 0.02R |
| All at 3R, refuse equal (as stored) within 1R | 51 | 73% | 37 | 73% | 27% / 27% | +0.23R | +0.22R | −0.45R to +0.91R | 1.29 | 9R | 0.02R |

Gold stays **inconclusive** under every reading: 73 trades at most, and every range includes zero.

**Other timeframes, no refusal** (trades: average, range):

| Setup / entry | Half 3R, half 10–20R | All at 3R | All at nearest level, at least 3R |
|---|---|---|---|
| 15m / 1m | 400: −0.39R (−0.58R to −0.20R) | 823: −0.26R (−0.36R to −0.14R) | 723: −0.30R (−0.45R to −0.14R) |
| 30m / 1m | 209: −0.23R (−0.50R to +0.05R) | 517: −0.09R (−0.24R to +0.08R) | 452: −0.28R (−0.47R to −0.08R) |
| 30m / 5m | 69: −0.09R (−0.57R to +0.46R) | 198: −0.12R (−0.36R to +0.14R) | 174: −0.13R (−0.43R to +0.20R) |
| 1h / 1m | 126: −0.50R (−0.78R to −0.17R) | 348: −0.27R (−0.44R to −0.10R) | 305: −0.22R (−0.45R to +0.01R) |
| 1h / 5m | 44: −0.45R (−0.88R to +0.05R) | 148: −0.21R (−0.47R to +0.08R) | 120: −0.01R (−0.40R to +0.41R) |
| 4h / 15m | 14: −0.74R (−1.05R to −0.29R) | 28: −0.16R (−0.74R to +0.50R) | 17: −0.48R (−1.05R to +0.39R) |
| 4h / 30m | 6: −1.02R (−1.03R to −1.01R) | 14: −1.03R (−1.03R to −1.02R) | 9: −1.03R (−1.04R to −1.02R) |

All 317 combinations were run on each of the seven timeframe pairs, and on gold with three buffers. That is 3,170 results. **None has a range above zero.** Some averages are positive on small samples; with this many tries that is expected, and none was selected.

## 6. Audit of the finished test

**Correction:** I wrote that the research copy follows every rule you had confirmed before the run. That is wrong. The missing or different parts are:

| # | Fault | In your source too? | Size |
|---|---|---|---|
| 1 | No refusal in front of untouched liquidity | Yes | Section 5 |
| 2 | 52-week levels never existed. Each test part had only 30 days of higher-timeframe history | No, a fault of the test setup | A setup starter and target was missing |
| 3 | Older levels are forgotten: only the newest 150 records are kept, including used ones | Yes, line 1132 | At the moment they were taken, the test no longer knew 17% of the 20-candle swings, 26% of the 50-candle swings, 21% of previous-day, 45% of previous-week and 64% of previous-month levels |
| 4 | Weekly swings were mostly missing at the start of each part | Test setup | Included in the tables as it was |
| 5 | Session opens can never be a target | Yes | You named them as liquidity |
| 6 | **My earlier count in section 12 of the results** said "pool as in the source". It used the stricter "both intact" meaning | – | 99 of 400 trades there. With the source's meaning, 223 |

**What this affects**

| Result in the earlier package | Affected by | Can trade-level data fix it? |
|---|---|---|
| Rule tests (559 checks) | They pass, but none covers rule E6, 52-week levels or forgotten levels | New tests needed |
| 400 trades, your targets | 1, 2, 3, 5 | Refusal: partly. Targets: partly, from the signals. New setups: no |
| 823 trades, 3R | 1, 2, 3 | Refusal: partly. New setups: no |
| Per pair, year, direction, session, option, buffer and entry mode | Same as above | Same limits, and smaller samples |
| Comparison with random entries | 1, 2, 3 | No, needs a rerun |
| Other timeframes, gold | Same, and too few trades | No |
| Prices, fills, spreads, costs | Not affected | – |

**Why filtering is not a rerun**

- **Deleting rows** from the 400 or 823 trades misses the trades that a refused one would have blocked. The replay here fixes that.
- **The replay still misses new setups.** A setup that starts because equal lows were taken was never recorded. Moments when only such "context" levels were taken are about 2.6 times as common as moments with a level that may start a setup (65,650 against 25,071 in the test period). Few of these would become setups, but it shows the size of the gap.
- **It also misses changed zones.** A refused first return still used up the zone in the recorded data.

| Change | Needs |
|---|---|
| Refuse near liquidity; choose another target; partial target | Replay gives a first look. A final answer needs a rerun |
| Restore 52-week and forgotten levels as targets | Replay gives a first look |
| Restore them as setup starters | **Full rerun** |
| Let equal, session or open levels start a setup | **Full rerun** |
| Wait until the equal lows are taken, then enter | **Full rerun** |
| Move the stop behind the level | Not measured here. A new calculation from recorded signals, then a rerun |

**Is there enough data?** Gold: no, 34 and 73 trades. 4h setups: no, 28 at most. 1h/5m with your targets: 44, no. 30m/5m with your targets: 69, no. 15m/1m: yes, unless the refusal covers every kind of level.

**Does NO-GO still stand?**

| Reading | Status |
|---|---|
| Refuse near one kind of level, Forex 15m/1m, targets as tested | **Still negative.** Every average and range is below zero |
| Other targets, no refusal | **Still negative** |
| Nearest-level targets together with refusal of stored equal levels | Averages negative; four of these ranges include zero |
| Refuse near any kind of level at 1R or more | **Inconclusive.** Averages negative, too few trades |
| Setups started by equal, session or 52-week levels; waiting for the lows to be taken | **Inconclusive.** Never tested |
| Gold; 4h setups | **Inconclusive**, as before |

So the statement "your corrected strategy loses money" is **not** proven. The statement "there is no evidence that justifies building the EA" still holds under every reading tried.

## 7. Proposed test plan, for your review

**Nothing here has been started.** It depends on your answers.

| Step | What | Data | Stops if |
|---|---|---|---|
| 1 | Write your answers as exact rules, with accept and refuse examples for long and short | None | An answer is unclear |
| 2 | Repair the test setup: a full year of history for 52-week levels, and the level memory you choose | Short pieces | Rebuilt levels differ from the raw candles |
| 3 | Rule tests and deliberately wrong copies for each new rule | Synthetic | A wrong copy is not caught |
| 4 | Full run of the **old** rules with only the repairs, to separate repairs from rule changes | All 817 parts | – |
| 5 | Full run of **your one chosen** rule set. Not a search over distances | All 817 parts | – |
| 6 | The same rule set on data never used so far: other pairs, or months after December 2026 | New | – |

Steps 4 and 5 use prices that have been seen. Only step 6 is a fair test. Success limits should be fixed before step 5.

## 8. How this was checked

- **Levels** were rebuilt from the raw one-minute prices and compared with the lists the test wrote. Forex 15m/1m: about 99% of 46,108 levels match, and 2,705 of 3,123 lists are identical. Setups on 30m and 1h, and gold, also match at about 99%. **4h setups match less well (about 91%), so read those rows with care.**
- **The replay** without changes gives exactly the 400 and 823 frozen trades.
- **A second, separately written simulation** gives identical trades for six readings.
- **Previous-day levels** were rebuilt by a third method: identical for all 1,579 signals with a plan.
- **Ranges** come from redrawing whole weeks at random, 4,000 times for the main figures.
- **The plan** was written before the results. After the first distance table I added two definitions: session opens, and "both intact". Both are recorded in `research/PLAN.md`.

**What was not touched:** the PineScript, the repository, the finished experiment and its snapshots, and the earlier package. Note that my previous correction did replace the first package file with a second version. The result files were the same in both.
