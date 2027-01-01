# Sessions and timing

Part A shows when setups form, confirm, signal and fill. It contains no profit figure. Part B holds performance. **No session filter was added to your strategy, and none is recommended.**

## Windows used

| Session | Local hours | Clock |
|---|---|---|
| Asia | 09:00–18:00 | Tokyo |
| London | 08:00–17:00 | London |
| New York | 08:00–17:00 | New York |

Start included, end excluded, weekdays only. Each keeps its own daylight saving time. These are usual hours, **not your confirmed trading windows**. Every moment falls in exactly one row of the tables. London and New York normally overlap for four hours, and for five in the weeks when only one of them has changed its clock.

The source's own Asia session is 00:00–09:00 Tokyo, which is 15:00–24:00 UTC. That looks like a typing error. It was left unchanged and is a question for you.

**Broker time.** The study starts its day at 00:00 UTC. With a day starting at 17:00 New York, the previous-day high or low differs by more than half a pip on 29 to 53% of days, depending on the pair (gold 38%). Your broker's midnight therefore changes setups.

# Part A: timing, without profit figures

## Forex, all signals (823 trades)
| Window | Zones that began here | Setups confirmed | Orders placed | Filled within 24 h | Never filled | Stop already traded | Trades filled here | Trades per week |
|---|---|---|---|---|---|---|---|---|
| Asia only | 2488 | 2124 (31%) | 379 | 287 | 92 | 0 | 274 | 1.44 |
| Asia-London | 584 | 632 (9%) | 88 | 56 | 32 | 0 | 66 | 0.35 |
| London only | 1071 | 1045 (15%) | 184 | 127 | 57 | 0 | 120 | 0.63 |
| London-New York | 1038 | 1510 (22%) | 251 | 151 | 100 | 0 | 221 | 1.16 |
| New York only | 940 | 1203 (17%) | 229 | 146 | 83 | 0 | 107 | 0.56 |
| Outside all | 835 | 442 (6%) | 70 | 56 | 13 | 0 | 35 | 0.18 |

| Window at fill | Median wait to fill, min | Median spread, pips | Median 15-minute range before the fill, pips | Trades ended by the stop | Stopped within 5 min | Stopped within 30 min | Opened beyond the stop | Largest such gap, pips | Price beyond the stop in that minute, median / 95% |
|---|---|---|---|---|---|---|---|---|---|
| Asia only | 105 | 0.5 | 7 | 81% | 11% | 26% | 0% | 13.6 | 1.0 / 9.8 |
| Asia-London | 192 | 0.6 | 10.8 | 83% | 6% | 26% | 0% | 0 | 0.5 / 15.7 |
| London only | 148 | 0.4 | 7.9 | 71% | 7% | 21% | 0% | 0 | 0.8 / 10.1 |
| London-New York | 190 | 0.4 | 10.5 | 81% | 23% | 41% | 0% | 0 | 0.9 / 12.8 |
| New York only | 63 | 0.6 | 7.4 | 79% | 12% | 16% | 4% | 45.2 | 0.8 / 9.6 |
| Outside all | 143 | 2 | 6.7 | 74% | 9% | 23% | 4% | 0.8 | 0.5 / 4.6 |

## Forex, only signals with your targets (400 trades)
| Window | Zones that began here | Setups confirmed | Orders placed | Filled within 24 h | Never filled | Stop already traded | Trades filled here | Trades per week |
|---|---|---|---|---|---|---|---|---|
| Asia only | 2488 | 2124 (31%) | 186 | 145 | 41 | 0 | 128 | 0.67 |
| Asia-London | 584 | 632 (9%) | 41 | 25 | 16 | 0 | 30 | 0.16 |
| London only | 1071 | 1045 (15%) | 87 | 63 | 24 | 0 | 62 | 0.33 |
| London-New York | 1038 | 1510 (22%) | 141 | 85 | 56 | 0 | 118 | 0.62 |
| New York only | 940 | 1203 (17%) | 115 | 61 | 54 | 0 | 43 | 0.23 |
| Outside all | 835 | 442 (6%) | 28 | 21 | 7 | 0 | 19 | 0.10 |

| Window at fill | Median wait to fill, min | Median spread, pips | Median 15-minute range before the fill, pips | Trades ended by the stop | Stopped within 5 min | Stopped within 30 min | Opened beyond the stop | Largest such gap, pips | Price beyond the stop in that minute, median / 95% |
|---|---|---|---|---|---|---|---|---|---|
| Asia only | 106 | 0.6 | 8.2 | 94% | 9% | 27% | 0% | 0 | 1.0 / 6.8 |
| Asia-London | 144 | 0.5 | 10.2 | 93% | 13% | 30% | 0% | 0 | 0.4 / 3.1 |
| London only | 172 | 0.4 | 7.9 | 92% | 11% | 23% | 0% | 0 | 0.8 / 11.9 |
| London-New York | 221 | 0.4 | 10.9 | 97% | 25% | 46% | 0% | 0 | 0.9 / 10.1 |
| New York only | 93 | 0.6 | 8 | 93% | 16% | 19% | 5% | 45.2 | 1.2 / 18.3 |
| Outside all | 244 | 2 | 13.6 | 100% | 5% | 21% | 0% | 0 | 0.8 / 12.9 |

Notes: "Opened beyond the stop" and "price beyond the stop" are upper limits for slippage. Minute prices cannot show the real fill. Orders are counted by the time they were placed, trades by the time they were filled. "Largest gap" of 45.2 pips is one trade held over a weekend. A stop does not limit the loss when price jumps over it.

## Hour of the fill, Forex, all signals
| Hour | 00 | 01 | 02 | 03 | 04 | 05 | 06 | 07 | 08 | 09 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| UTC | 41 | 42 | 26 | 26 | 30 | 29 | 51 | 54 | 41 | 45 | 33 | 28 | 55 | 68 | 56 | 38 | 27 | 22 | 34 | 20 | 20 | 6 | 13 | 18 |
| London | 31 | 43 | 31 | 29 | 32 | 22 | 33 | 64 | 51 | 36 | 42 | 30 | 34 | 73 | 52 | 59 | 30 | 19 | 32 | 20 | 19 | 17 | 6 | 18 |
| New York | 26 | 29 | 63 | 57 | 34 | 42 | 30 | 30 | 74 | 55 | 62 | 27 | 21 | 28 | 24 | 19 | 18 | 6 | 16 | 29 | 44 | 32 | 27 | 30 |

## From one session to the next, Forex, all signals
Each number is a count of trades.

| Zone began ↓ / Confirmed → | Asia only | Asia-London | London only | London-New York | New York only | Outside all |
|---|---|---|---|---|---|---|
| Asia only | 103 | 58 | 74 | 16 | 2 | 0 |
| Asia-London | 0 | 1 | 27 | 39 | 3 | 0 |
| London only | 0 | 0 | 8 | 86 | 25 | 0 |
| London-New York | 2 | 0 | 0 | 41 | 146 | 7 |
| New York only | 25 | 0 | 1 | 0 | 38 | 44 |
| Outside all | 73 | 1 | 2 | 0 | 0 | 1 |

| Confirmed ↓ / Signal → | Asia only | Asia-London | London only | London-New York | New York only | Outside all |
|---|---|---|---|---|---|---|
| Asia only | 81 | 25 | 52 | 27 | 12 | 6 |
| Asia-London | 6 | 4 | 15 | 16 | 16 | 3 |
| London only | 19 | 5 | 17 | 45 | 21 | 5 |
| London-New York | 50 | 7 | 12 | 32 | 67 | 14 |
| New York only | 96 | 12 | 21 | 28 | 31 | 26 |
| Outside all | 32 | 4 | 10 | 2 | 0 | 4 |

| Signal ↓ / Filled → | Asia only | Asia-London | London only | London-New York | New York only | Outside all |
|---|---|---|---|---|---|---|
| Asia only | 164 | 38 | 27 | 45 | 10 | 0 |
| Asia-London | 1 | 12 | 25 | 16 | 2 | 1 |
| London only | 9 | 5 | 45 | 61 | 5 | 2 |
| London-New York | 25 | 2 | 9 | 83 | 24 | 7 |
| New York only | 43 | 2 | 12 | 12 | 63 | 15 |
| Outside all | 32 | 7 | 2 | 4 | 3 | 10 |

- Only 23 of 823 trades begin, confirm, signal and fill in one window. **Almost every trade crosses sessions.** An EA with a session rule must therefore say which of the four moments the rule applies to.
- Fills are most frequent in the Asia-only window (274) and the London–New York overlap (221). The Asia-only window is also the longest.
- Quick stops are most frequent in the London–New York overlap: 41% of its trades were stopped within 30 minutes, against 16 to 26% elsewhere.

## Market conditions, 2023–2026
| Window | Median spread by pair, pips | 95% point of the spread by pair | Median 15-minute range by pair, pips | Gold: spread / 95% / range |
|---|---|---|---|---|
| Asia only | 0.2 to 2.3 | 0.4 to 4.1 | 2.0 to 12 | 1.1 / 2.0 / 43.9 |
| Asia-London | 0.2 to 2.1 | 0.4 to 3.9 | 4.6 to 17.1 | 1.1 / 2.0 / 47.8 |
| London only | 0.2 to 2 | 0.4 to 3.8 | 4.1 to 13.8 | 1.1 / 2.0 / 41.5 |
| London-New York | 0.2 to 2.2 | 0.4 to 4 | 4.7 to 16.9 | 1.1 / 2.0 / 70.4 |
| New York only | 0.2 to 2.5 | 0.4 to 5.7 | 2.4 to 9.3 | 1.1 / 2.0 / 36.9 |
| Outside all | 0.4 to 6.3 | 5.2 to 32.9 | 2.3 to 10.8 | 1.1 / 3.8 / 32.1 |

"Outside all" holds the hour around the daily rollover, where spreads jump.

## Gold, all signals (73 trades)
| Window | Zones that began here | Setups confirmed | Orders placed | Filled within 24 h | Never filled | Stop already traded | Trades filled here | Trades per week |
|---|---|---|---|---|---|---|---|---|
| Asia only | 219 | 208 (33%) | 27 | 17 | 10 | 0 | 20 | 0.13 |
| Asia-London | 44 | 57 (9%) | 9 | 4 | 5 | 0 | 4 | 0.03 |
| London only | 86 | 99 (16%) | 10 | 7 | 3 | 0 | 9 | 0.06 |
| London-New York | 99 | 121 (19%) | 27 | 20 | 7 | 0 | 25 | 0.16 |
| New York only | 149 | 96 (15%) | 29 | 21 | 7 | 0 | 10 | 0.06 |
| Outside all | 28 | 44 (7%) | 5 | 4 | 1 | 0 | 5 | 0.03 |

| Window at fill | Median wait to fill, min | Median spread, pips | Median 15-minute range before the fill, pips | Trades ended by the stop | Stopped within 5 min | Stopped within 30 min | Opened beyond the stop | Largest such gap, pips | Price beyond the stop in that minute, median / 95% |
|---|---|---|---|---|---|---|---|---|---|
| Asia only | 192 | 1.1 | 40.5 | 75% | 5% | 20% | 0% | 0 | 5.9 / 31 |
| Asia-London | 76 | 1.5 | 65.7 | 50% | 25% | 25% | 0% | 0 | 13.5 / 20.2 |
| London only | 193 | 1.4 | 71.3 | 67% | 11% | 11% | 0% | 0 | 1.9 / 21.8 |
| London-New York | 167 | 1.1 | 68.3 | 72% | 12% | 36% | 0% | 0 | 20.3 / 75.9 |
| New York only | 52 | 1.1 | 50.5 | 80% | 10% | 10% | 0% | 0 | 12.7 / 62.3 |
| Outside all | 236 | 1.8 | 63.3 | 100% | 0% | 0% | 0% | 0 | 4.5 / 5.8 |

With your targets gold has 34 trades. Those rows are in `research/results/res_ses.json`; they are too few to read.

# Part B: performance by session

With six windows, two directions and two target rules, some rows will look good by chance. The plan asked for three things before calling a window different: a 99.2% range that excludes the other windows' average, the same sign in both data sets, and enough trades.

## Forex, all signals, out at 3R
| Window at fill | Trades | Won | Average | 95% range | 99.2% range | Worst drop | Reached +3R | Random entry, +3R |
|---|---|---|---|---|---|---|---|---|
| Asia only | 274 | 19% | -0.32R | -0.51 to -0.11 | -0.58 to -0.04 | 87.2R | 21% | 23% |
| Asia-London | 66 | 17% | -0.43R | -0.76 to -0.05 | -0.86 to +0.09 | 32.3R | 17% | 21% |
| London only | 120 | 29% | +0.08R | -0.27 to +0.44 | -0.39 to +0.59 | 19.2R | 32% | 21% |
| London-New York | 221 | 19% | -0.33R | -0.55 to -0.10 | -0.62 to -0.01 | 75.9R | 20% | 21% |
| New York only | 107 | 21% | -0.27R | -0.59 to +0.06 | -0.67 to +0.17 | 32.0R | 21% | 18% |
| Outside all | 35 | 26% | -0.07R | -0.64 to +0.59 | -0.86 to +0.85 | 14.5R | 26% | 22% |
| All | 823 | 21% | -0.26R | -0.37 to -0.14 | -0.40 to -0.11 | 214.2R | 22% | – |
| One window from origin to fill | 23 | 35% | +0.27R | -0.45 to +1.13 | -0.75 to +1.33 | 6.4R | 35% | – |
| Cross-session | 800 | 21% | -0.27R | -0.38 to -0.15 | -0.42 to -0.12 | 221.3R | 22% | – |

| Window at fill | Long trades | Long average | Short trades | Short average | 2023–2025 average (new pairs) | 2026 average |
|---|---|---|---|---|---|---|
| Asia only | 134 | -0.29R | 140 | -0.35R | -0.26R | -0.48R |
| Asia-London | 33 | -0.50R | 33 | -0.37R | -0.47R | -0.31R |
| London only | 57 | +0.25R | 63 | -0.08R | +0.20R | -0.17R |
| London-New York | 115 | -0.37R | 106 | -0.28R | -0.19R | -0.67R |
| New York only | 56 | -0.54R | 51 | +0.01R | -0.24R | -0.38R |
| Outside all | 23 | -0.04R | 12 | -0.12R | -0.17R | +0.52R |

## Forex, your targets
| Window at fill | Trades | Won | Average | 95% range | 99.2% range | Worst drop | Reached +3R | Random entry, +3R |
|---|---|---|---|---|---|---|---|---|
| Asia only | 128 | 18% | -0.35R | -0.69 to +0.08 | -0.78 to +0.23 | 59.4R | 19% | 22% |
| Asia-London | 30 | 20% | -0.31R | -0.93 to +0.50 | -1.04 to +0.82 | 16.7R | 20% | 24% |
| London only | 62 | 24% | -0.17R | -0.67 to +0.43 | -0.80 to +0.65 | 24.2R | 29% | 23% |
| London-New York | 118 | 16% | -0.64R | -0.88 to -0.35 | -0.95 to -0.23 | 75.8R | 17% | 23% |
| New York only | 43 | 30% | -0.23R | -0.83 to +0.43 | -0.98 to +0.73 | 16.0R | 30% | 18% |
| Outside all | 19 | 37% | -0.38R | -0.79 to +0.05 | -0.92 to +0.20 | 8.1R | 37% | 18% |
| All | 400 | 21% | -0.39R | -0.58 to -0.18 | -0.65 to -0.09 | 176.5R | 22% | – |
| One window from origin to fill | 14 | 29% | +0.02R | -0.98 to +1.58 | -1.12 to +2.24 | 8.6R | 29% | – |
| Cross-session | 386 | 20% | -0.41R | -0.60 to -0.19 | -0.66 to -0.12 | 176.7R | 22% | – |

| Window at fill | Long trades | Long average | Short trades | Short average | 2023–2025 average (new pairs) | 2026 average |
|---|---|---|---|---|---|---|
| Asia only | 52 | -0.16R | 76 | -0.48R | -0.53R | +0.09R |
| Asia-London | 12 | -0.32R | 18 | -0.31R | -0.52R | +1.02R |
| London only | 31 | +0.34R | 31 | -0.69R | +0.05R | -0.47R |
| London-New York | 61 | -0.79R | 57 | -0.48R | -0.57R | -0.79R |
| New York only | 16 | -1.27R | 27 | +0.38R | -0.17R | -0.35R |
| Outside all | 12 | -0.43R | 7 | -0.28R | -0.41R | -0.10R |

- **No window passes.** London only is slightly above zero at 3R (+0.08R), but its range runs from −0.27 to +0.44R. It was +0.20R in 2023–2025 and −0.17R in 2026, and with your targets it lost.
- The row with one window from start to fill has 23 trades. Too few.
- The London–New York overlap lost under both rules.

## Gold, all signals, out at 3R
| Window at fill | Trades | Won | Average | 95% range | 99.2% range | Worst drop | Reached +3R | Random entry, +3R |
|---|---|---|---|---|---|---|---|---|
| Asia only | 20 | 25% | -0.02R | -0.62 to +0.79 | -0.83 to +1.18 | 5.2R | 25% | 23% |
| Asia-London | 4 | 50% | +0.99R | -1.02 to +3.00 | – | 2.0R | 50% | 30% |
| London only | 9 | 33% | +0.95R | -1.01 to +3.10 | -1.02 to +4.17 | 4.1R | 33% | 23% |
| London-New York | 25 | 28% | +0.10R | -0.56 to +0.82 | -0.73 to +1.14 | 6.2R | 28% | 24% |
| New York only | 10 | 20% | -0.22R | -1.02 to +0.99 | -1.02 to +1.39 | 6.1R | 20% | 26% |
| Outside all | 5 | 0% | -1.02R | -1.02 to -1.01 | -1.03 to -1.01 | 5.1R | 0% | 23% |
| All | 73 | 26% | +0.10R | -0.32 to +0.58 | -0.46 to +0.74 | 13.8R | 26% | – |
| One window from origin to fill | 0 | – | – | – | – | – | – | – |
| Cross-session | 73 | 26% | +0.10R | -0.32 to +0.58 | -0.46 to +0.74 | 13.8R | 26% | – |

No window has more than 25 trades. Nothing can be concluded.
