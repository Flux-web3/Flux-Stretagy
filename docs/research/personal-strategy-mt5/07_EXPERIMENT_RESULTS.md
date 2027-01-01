# The 817-part experiment: complete results

**Negative on Forex. Inconclusive on gold. Frozen; do not change or rerun.** How it was done: [document 6](06_EXPERIMENT_METHODOLOGY.md).

> **Read this first**
> - HISTORICAL DATA TEST of the **research copy** with the rules confirmed before the run. Not the canonical script, which gives no entry. **Not version 4**, whose liquidity rules were never run on prices.
> - **"Your targets" / "Targets exit"** = half closed at 3R, the rest at the nearest untaken level from 10R to 20R. **Half is a test ASSUMPTION**, not the user's rule.
> - **"3R exit"** = everything closed at 3R, for comparison.
> - R = the amount risked on one trade. A range is the 95% interval from resampling weeks.
> - The tables below are an unchanged copy of the [original results document](evidence/strategy_evidence_package/5_RESULTS_AND_RECOMMENDATION.md). Only this box, the names above unnamed tables, links, and the warning in section 12 were added.

| Headline, Forex 15m/1m | Targets exit | 3R exit |
|---|---|---|
| Trades | 400 | 823 |
| Average | **−0.39R** (−0.58 to −0.19) | **−0.26R** (−0.36 to −0.14) |
| Won / profit factor | 21% / 0.57 | 21% / 0.71 |
| Total / worst drop | −157.5R / 176.5R | −210.0R / 214.2R |
| Reached +3R, against random entries | 22.0% / 22.3% | 22.1% / 22.1% |

Trade lists: [targets](evidence/strategy_evidence_package/research/results/trades_fx_primary_doc.csv), [3R](evidence/strategy_evidence_package/research/results/trades_fx_primary_3R.csv), [gold targets](evidence/strategy_evidence_package/research/results/trades_gold_doc.csv), [gold 3R](evidence/strategy_evidence_package/research/results/trades_gold_3R.csv). Result files: [results/](evidence/strategy_evidence_package/research/results).

## 1. The main test, fixed in advance

Your entry rule (block first, else imbalance), 1-pip buffer, 15-minute setups, 1-minute entries. The data was never used before: 8 new pairs in 2023–2025 and all 11 pairs in 2026.

| Question fixed before the run | Your targets | All out at 3R |
|---|---|---|
| Trades | 400 | 823 |
| Average per trade | **−0.39R** (−0.58 to −0.19) | **−0.26R** (−0.36 to −0.14) |
| Reached +3R | 22.0% | 22.1% |
| Random entries, same pair, direction, risk and hour | 22.3% | 22.1% |
| Difference from random | −0.3 points (−4.5 to +4.1) | 0.0 points (−2.7 to +2.9) |

The plan allowed another research cycle only if the average was above zero, or +3R came clearly more often than at random. **Neither happened.** Both ranges for the average lie fully below zero.

## 2. How many setups there were

Forex main test: 6,956 confirmed setups (4,884 from leg 1, 2,072 from leg 2). They gave 1,588 entry signals.

| | Your targets | All out at 3R |
|---|---|---|
| Signals | 1,588 | 1,588 |
| No untouched level between 10R and 20R | −801 | not needed |
| Second signal of the same setup | −162 | −340 |
| Zone already broken | −9 | −9 |
| **Orders** | **616** | **1,239** |
| Not filled within 24 hours | −198 | −377 |
| Another trade open on that pair | −18 | −38 |
| No prices in the next 24 hours | 0 | −1 |
| **Trades** | **400** | **823** |

A further 2,103 possible setups were refused because the pullback took 75% or more of leg 1 and leg 2 did not qualify.

## 3. Two target rules, by data set, direction, pair and year

### Your targets: half at 3R, the rest at a level between 10R and 20R
| Data | Trades | Won | Average per trade | 95% range | Profit factor | Total | Worst drop |
|---|---|---|---|---|---|---|---|
| 8 new pairs, 2023–2025 | 275 | 23% | -0.42R | -0.60 to -0.22 | 0.53 | -115.5R | 117.1R |
| All 11 pairs, 2026 | 125 | 17% | -0.34R | -0.78 to +0.23 | 0.65 | -42.0R | 61.4R |
| Main test, both together | 400 | 21% | -0.39R | -0.58 to -0.19 | 0.57 | -157.5R | 176.5R |
| Old pairs, 2021–2025 (seen before) | 194 | 24% | -0.16R | -0.44 to +0.15 | 0.81 | -31.0R | 43.7R |
| Main test with higher costs | 400 | 19% | -0.52R | -0.72 to -0.31 | 0.49 | -209.6R | 227.9R |

| Direction | Trades | Won | Average per trade | 95% range | Profit factor | Total | Worst drop |
|---|---|---|---|---|---|---|---|
| Short | 216 | 24% | -0.38R | -0.61 to -0.10 | 0.56 | -82.2R | 85.2R |
| Long | 184 | 17% | -0.41R | -0.74 to +0.01 | 0.58 | -75.4R | 95.8R |

| Pair | Trades | Won | Average per trade | 95% range | Profit factor | Total | Worst drop |
|---|---|---|---|---|---|---|---|
| AUDUSD | 37 | 22% | -0.61R | -1.19 to +0.11 | 0.41 | -22.7R | 30.8R |
| EURGBP | 19 | 21% | -0.52R | -1.17 to +0.42 | 0.48 | -9.9R | 12.3R |
| EURJPY | 52 | 13% | -0.45R | -0.92 to +0.16 | 0.52 | -23.5R | 25.6R |
| EURUSD | 10 | 20% | -0.75R | -1.18 to -0.13 | 0.2 | -7.5R | 9.4R |
| GBPJPY | 55 | 22% | -0.40R | -0.78 to +0.10 | 0.52 | -21.8R | 34.1R |
| GBPNZD | 46 | 20% | -0.43R | -0.85 to +0.13 | 0.5 | -20.0R | 22.3R |
| GBPUSD | 15 | 27% | +0.23R | -0.96 to +1.89 | 1.29 | 3.5R | 9.9R |
| NZDUSD | 51 | 29% | -0.31R | -0.74 to +0.23 | 0.62 | -16.0R | 25.6R |
| USDCAD | 49 | 14% | -0.53R | -1.01 to +0.04 | 0.48 | -26.1R | 28.9R |
| USDCHF | 52 | 23% | -0.34R | -0.83 to +0.27 | 0.61 | -17.9R | 18.8R |
| USDJPY | 14 | 21% | +0.31R | -1.08 to +2.24 | 1.36 | 4.3R | 10.9R |

| Year | Trades | Won | Average per trade | 95% range | Profit factor | Total | Worst drop |
|---|---|---|---|---|---|---|---|
| 2023 | 93 | 18% | -0.62R | -0.85 to -0.30 | 0.33 | -57.2R | 57.2R |
| 2024 | 85 | 25% | -0.27R | -0.66 to +0.19 | 0.68 | -23.1R | 37.3R |
| 2025 | 97 | 25% | -0.36R | -0.63 to -0.10 | 0.59 | -35.2R | 47.2R |
| 2026 | 125 | 17% | -0.34R | -0.78 to +0.23 | 0.65 | -42.0R | 61.4R |

### Every signal, all out at 3R
| Data | Trades | Won | Average per trade | 95% range | Profit factor | Total | Worst drop |
|---|---|---|---|---|---|---|---|
| 8 new pairs, 2023–2025 | 606 | 23% | -0.19R | -0.32 to -0.07 | 0.78 | -116.1R | 125.6R |
| All 11 pairs, 2026 | 217 | 17% | -0.43R | -0.64 to -0.23 | 0.54 | -94.0R | 99.9R |
| Main test, both together | 823 | 21% | -0.26R | -0.36 to -0.14 | 0.71 | -210.0R | 214.2R |
| Old pairs, 2021–2025 (seen before) | 402 | 27% | -0.01R | -0.18 to +0.16 | 0.98 | -5.5R | 37.4R |
| Main test with higher costs | 822 | 20% | -0.38R | -0.50 to -0.27 | 0.61 | -315.5R | 318.5R |

| Direction | Trades | Won | Average per trade | 95% range | Profit factor | Total | Worst drop |
|---|---|---|---|---|---|---|---|
| Short | 405 | 22% | -0.24R | -0.40 to -0.07 | 0.73 | -96.1R | 106.2R |
| Long | 418 | 21% | -0.27R | -0.43 to -0.10 | 0.7 | -113.9R | 114.9R |

| Pair | Trades | Won | Average per trade | 95% range | Profit factor | Total | Worst drop |
|---|---|---|---|---|---|---|---|
| AUDUSD | 89 | 18% | -0.44R | -0.75 to -0.11 | 0.55 | -39.3R | 42.2R |
| EURGBP | 58 | 21% | -0.36R | -0.76 to +0.05 | 0.63 | -20.7R | 24.4R |
| EURJPY | 96 | 17% | -0.39R | -0.68 to -0.06 | 0.57 | -37.2R | 40.6R |
| EURUSD | 18 | 22% | -0.14R | -0.94 to +0.88 | 0.85 | -2.5R | 14.8R |
| GBPJPY | 108 | 21% | -0.19R | -0.48 to +0.11 | 0.77 | -20.8R | 34.7R |
| GBPNZD | 98 | 21% | -0.20R | -0.53 to +0.17 | 0.77 | -19.2R | 21.9R |
| GBPUSD | 23 | 22% | -0.23R | -0.93 to +0.70 | 0.73 | -5.4R | 13.2R |
| NZDUSD | 104 | 25% | -0.14R | -0.48 to +0.21 | 0.84 | -14.7R | 22.8R |
| USDCAD | 92 | 27% | -0.00R | -0.37 to +0.39 | 1.0 | -0.4R | 22.2R |
| USDCHF | 108 | 19% | -0.36R | -0.66 to -0.04 | 0.61 | -38.7R | 43.2R |
| USDJPY | 29 | 17% | -0.39R | -0.92 to +0.21 | 0.57 | -11.2R | 19.5R |

| Year | Trades | Won | Average per trade | 95% range | Profit factor | Total | Worst drop |
|---|---|---|---|---|---|---|---|
| 2023 | 202 | 21% | -0.23R | -0.47 to +0.01 | 0.73 | -47.0R | 57.9R |
| 2024 | 200 | 24% | -0.14R | -0.35 to +0.07 | 0.83 | -28.9R | 41.4R |
| 2025 | 204 | 23% | -0.20R | -0.42 to +0.04 | 0.78 | -40.1R | 56.9R |
| 2026 | 217 | 17% | -0.43R | -0.64 to -0.23 | 0.54 | -94.0R | 99.9R |

- Every year lost under both rules.
- With your targets GBPUSD and USDJPY were above zero, with 15 and 14 trades. Their ranges run from about −1R to +2R, so this says nothing. At 3R both lost.
- The older data was already used in the earlier study. It is shown for comparison and proves nothing new.

## 4. Entry modes: is preferring the block a benefit?

**Targets exit**

| Entry | Trades | Won | Average per trade | 95% range | Profit factor | Total | Worst drop |
|---|---|---|---|---|---|---|---|
| A · Order block only | 174 | 20% | -0.38R | -0.67 to -0.05 | 0.58 | -66.3R | 87.6R |
| B · End of the imbalance only | 330 | 22% | -0.30R | -0.51 to -0.08 | 0.66 | -99.9R | 109.0R |
| C · Midpoint, narrow only | 214 | 23% | -0.25R | -0.54 to +0.07 | 0.72 | -54.2R | 63.2R |
| D · Your rule: block first, else imbalance | 400 | 21% | -0.39R | -0.58 to -0.19 | 0.57 | -157.5R | 176.5R |
| E · Imbalance with a strong block | 71 | 21% | -0.37R | -0.81 to +0.12 | 0.59 | -26.6R | 40.8R |

**3R exit**

| Entry | Trades | Won | Average per trade | 95% range | Profit factor | Total | Worst drop |
|---|---|---|---|---|---|---|---|
| A · Order block only | 369 | 20% | -0.28R | -0.45 to -0.11 | 0.69 | -104.7R | 110.5R |
| B · End of the imbalance only | 701 | 21% | -0.25R | -0.37 to -0.13 | 0.72 | -172.9R | 178.0R |
| C · Midpoint, narrow only | 484 | 20% | -0.27R | -0.42 to -0.12 | 0.69 | -132.9R | 133.8R |
| D · Your rule: block first, else imbalance | 823 | 21% | -0.26R | -0.36 to -0.14 | 0.71 | -210.0R | 214.2R |
| E · Imbalance with a strong block | 160 | 21% | -0.26R | -0.53 to -0.00 | 0.71 | -42.3R | 44.6R |

**No benefit was found.** On the 218 setups where both entries were filled, the block averaged −0.32R and the end of the imbalance −0.16R. The block was worse by 0.02 to 0.32R. This is not a reason to change your rule: every mode lost.

## 5. Stop buffers and stop sizes

**Targets exit**

| Buffer | Trades | Lost before +1R | Median stop | Median spread | Average per trade | 95% range | Profit factor |
|---|---|---|---|---|---|---|---|
| 0 pips | 434 | 56% | 7.3 pips | 0.5 pips | -0.36R | -0.56 to -0.13 | 0.63 |
| 0.5 pips | 422 | 55% | 7.8 pips | 0.5 pips | -0.37R | -0.56 to -0.16 | 0.61 |
| 1 pips | 400 | 56% | 8.4 pips | 0.5 pips | -0.39R | -0.58 to -0.19 | 0.57 |
| 1.5 pips | 383 | 55% | 8.9 pips | 0.5 pips | -0.30R | -0.51 to -0.07 | 0.66 |
| 2 pips | 367 | 56% | 9.5 pips | 0.5 pips | -0.32R | -0.52 to -0.09 | 0.64 |
| 2.5 pips | 350 | 55% | 10.3 pips | 0.6 pips | -0.37R | -0.56 to -0.16 | 0.58 |
| 3 pips | 333 | 56% | 11.0 pips | 0.6 pips | -0.36R | -0.56 to -0.14 | 0.58 |

**3R exit**

| Buffer | Trades | Lost before +1R | Median stop | Median spread | Average per trade | 95% range | Profit factor |
|---|---|---|---|---|---|---|---|
| 0 pips | 824 | 57% | 8.7 pips | 0.5 pips | -0.34R | -0.44 to -0.23 | 0.64 |
| 0.5 pips | 823 | 56% | 9.2 pips | 0.5 pips | -0.30R | -0.41 to -0.18 | 0.67 |
| 1 pips | 823 | 56% | 9.7 pips | 0.5 pips | -0.26R | -0.36 to -0.14 | 0.71 |
| 1.5 pips | 820 | 55% | 10.2 pips | 0.5 pips | -0.18R | -0.30 to -0.07 | 0.79 |
| 2 pips | 820 | 54% | 10.7 pips | 0.5 pips | -0.19R | -0.31 to -0.07 | 0.78 |
| 2.5 pips | 819 | 53% | 11.2 pips | 0.5 pips | -0.18R | -0.30 to -0.05 | 0.79 |
| 3 pips | 819 | 53% | 11.7 pips | 0.5 pips | -0.17R | -0.29 to -0.04 | 0.8 |

- At 3R, larger buffers lost less. The reason fits the costs: a wider stop makes the fixed costs smaller in R. No buffer brought the average to zero, so **no size is recommended from these results**.
- With your targets there is no clear order between the sizes.
- Stop sizes in the main test: half were under 9.7 pips, 95% under 31 pips, the largest 177 pips. 62% were wider than the old 8-pip limit. Nothing was refused for being wide.

## 6. Groups inside the main test

These groups were listed before the run. They describe; they do not select.

**Targets exit**

| Source leg | Trades | Won | Average per trade | 95% range | Profit factor | Total | Worst drop |
|---|---|---|---|---|---|---|---|
| Leg 1 | 272 | 19% | -0.47R | -0.68 to -0.25 | 0.49 | -128.9R | 139.8R |
| Leg 2 | 128 | 23% | -0.22R | -0.58 to +0.20 | 0.74 | -28.6R | 36.7R |

**Targets exit**

| Break of 25% or more | Trades | Won | Average per trade | 95% range | Profit factor | Total | Worst drop |
|---|---|---|---|---|---|---|---|
| No | 73 | 19% | -0.55R | -0.94 to -0.10 | 0.44 | -40.1R | 50.7R |
| Yes | 327 | 21% | -0.36R | -0.56 to -0.14 | 0.6 | -117.4R | 130.3R |

**Targets exit**

| Break / conditions | Trades | Won | Average per trade | 95% range | Profit factor | Total | Worst drop |
|---|---|---|---|---|---|---|---|
| Leg 2 entry, 1+2 | 28 | 21% | -0.47R | -0.98 to +0.26 | 0.47 | -13.1R | 14.5R |
| Leg 2 entry, 1+2+3 | 72 | 21% | -0.31R | -0.74 to +0.23 | 0.65 | -22.1R | 30.3R |
| Leg 2 entry, 1+3 | 28 | 32% | +0.23R | -0.63 to +1.34 | 1.3 | 6.5R | 11.5R |
| Leg 1 entry, documented break | 260 | 20% | -0.45R | -0.66 to -0.22 | 0.51 | -117.9R | 128.9R |
| Leg 1 entry, old high broken | 12 | 8% | -0.92R | -1.11 to -0.57 | 0.08 | -11.0R | 11.0R |

**3R exit**

| Source leg | Trades | Won | Average per trade | 95% range | Profit factor | Total | Worst drop |
|---|---|---|---|---|---|---|---|
| Leg 1 | 522 | 20% | -0.28R | -0.42 to -0.15 | 0.68 | -148.7R | 157.2R |
| Leg 2 | 301 | 22% | -0.20R | -0.38 to -0.02 | 0.76 | -61.3R | 65.6R |

**3R exit**

| Break of 25% or more | Trades | Won | Average per trade | 95% range | Profit factor | Total | Worst drop |
|---|---|---|---|---|---|---|---|
| No | 171 | 23% | -0.18R | -0.43 to +0.08 | 0.8 | -30.7R | 53.9R |
| Yes | 652 | 21% | -0.28R | -0.40 to -0.16 | 0.69 | -179.4R | 182.9R |

**3R exit**

| Break / conditions | Trades | Won | Average per trade | 95% range | Profit factor | Total | Worst drop |
|---|---|---|---|---|---|---|---|
| Leg 2 entry, 1+2 | 56 | 21% | -0.24R | -0.69 to +0.27 | 0.72 | -13.5R | 14.1R |
| Leg 2 entry, 1+2+3 | 179 | 21% | -0.24R | -0.48 to +0.01 | 0.73 | -42.3R | 48.1R |
| Leg 2 entry, 1+3 | 66 | 26% | -0.08R | -0.50 to +0.35 | 0.9 | -5.5R | 17.7R |
| Leg 1 entry, documented break | 494 | 21% | -0.28R | -0.42 to -0.13 | 0.69 | -138.5R | 150.1R |
| Leg 1 entry, old high broken | 28 | 18% | -0.37R | -0.93 to +0.22 | 0.59 | -10.2R | 13.9R |

- One group is above zero with your targets: leg 2 entries under conditions 1 + 3, +0.23R. It has 28 trades and a range from −0.63 to +1.34R. The same setups lost at 3R (66 trades, −0.08R). With this many groups, one such number is expected by chance.
- Asking for a 25% break instead of 15% did not help.
- No countertrend scalp was traded in the main test, so that rule has **no** market evidence.

## 7. Timeframes

**Targets exit**

| Setup / entry | Zones | Signals | Trades | Average per trade | 95% range | Reached +3R | Random entry |
|---|---|---|---|---|---|---|---|
| 15 / 1 | 6956 | 1588 | 400 | -0.39R | -0.58 to -0.19 | 22% | 22% |
| 30 / 1 | 3553 | 995 | 209 | -0.23R | -0.51 to +0.07 | 24% | 22% |
| 30 / 5 | 3553 | 568 | 69 | -0.09R | -0.56 to +0.50 | 26% | 20% |
| 60 / 1 | 1807 | 649 | 126 | -0.50R | -0.79 to -0.17 | 15% | 22% |
| 60 / 5 | 1808 | 371 | 44 | -0.45R | -0.86 to +0.07 | 18% | 23% |
| 240 / 15 (daily filter) | 488 | 114 | 14 | -0.74R | -1.04 to -0.36 | 14% | 24% |
| 240 / 30 (daily filter) | 488 | 82 | 6 | -1.02R | -1.03 to -1.01 | 0% | 23% |
| 240 / 15 (4h filter) | 0 | 0 | 0 | –R | – to – | –% | –% |

**3R exit**

| Setup / entry | Zones | Signals | Trades | Average per trade | 95% range | Reached +3R | Random entry |
|---|---|---|---|---|---|---|---|
| 15 / 1 | 6956 | 1588 | 823 | -0.26R | -0.36 to -0.14 | 22% | 22% |
| 30 / 1 | 3553 | 995 | 517 | -0.09R | -0.24 to +0.07 | 25% | 22% |
| 30 / 5 | 3553 | 568 | 198 | -0.12R | -0.35 to +0.13 | 24% | 23% |
| 60 / 1 | 1807 | 649 | 348 | -0.27R | -0.44 to -0.10 | 20% | 22% |
| 60 / 5 | 1808 | 371 | 148 | -0.21R | -0.48 to +0.06 | 22% | 22% |
| 240 / 15 (daily filter) | 488 | 114 | 28 | -0.16R | -0.73 to +0.47 | 21% | 26% |
| 240 / 30 (daily filter) | 488 | 82 | 14 | -1.03R | -1.04 to -1.02 | 0% | 24% |
| 240 / 15 (4h filter) | 0 | 0 | 0 | –R | – to – | –% | –% |

- No pair of timeframes has a range above zero. 30/1 and 30/5 are closest to zero.
- 4h setups with the daily filter: 28 trades at most. Too few to judge.
- 4h setups with the 4h filter: none pass. That filter cannot judge its own timeframe.

## 8. Gold

One gold pip = $0.10 (to confirm). Exness prices, 2024–2026, 625 setups and 134 signals. Kept apart from Forex.

**Targets exit**

| Buffer | Trades | Lost before +1R | Median stop | Average per trade | 95% range | Reached +3R | Random entry |
|---|---|---|---|---|---|---|---|
| 1 pips ($0.10) | 37 | 54% | 59 pips | -0.25R | -0.77 to +0.43 | 22% | 24% |
| 5 pips ($0.50) | 34 | 59% | 64 pips | -0.19R | -0.78 to +0.59 | 24% | 24% |
| 10 pips ($1.00) | 33 | 64% | 68 pips | -0.47R | -0.90 to +0.11 | 18% | 24% |

**3R exit**

| Buffer | Trades | Lost before +1R | Median stop | Average per trade | 95% range | Reached +3R | Random entry |
|---|---|---|---|---|---|---|---|
| 1 pips ($0.10) | 73 | 51% | 70 pips | +0.05R | -0.38 to +0.53 | 25% | 25% |
| 5 pips ($0.50) | 73 | 55% | 74 pips | +0.10R | -0.32 to +0.58 | 26% | 25% |
| 10 pips ($1.00) | 73 | 56% | 79 pips | +0.04R | -0.37 to +0.50 | 25% | 25% |

**Targets exit**

| Entry, 5-pip buffer | Trades | Won | Average per trade | 95% range | Profit factor | Total | Worst drop |
|---|---|---|---|---|---|---|---|
| A · Order block only | 14 | 29% | +0.44R | -0.88 to +2.08 | 1.6 | 6.1R | 5.1R |
| B · End of the imbalance only | 29 | 14% | -0.75R | -0.96 to -0.47 | 0.15 | -21.7R | 22.7R |
| C · Midpoint, narrow only | 19 | 21% | -0.60R | -0.92 to -0.18 | 0.26 | -11.4R | 12.4R |
| D · Your rule: block first, else imbalance | 34 | 24% | -0.19R | -0.78 to +0.59 | 0.76 | -6.3R | 11.3R |
| E · Imbalance with a strong block | 5 | 0% | -1.02R | -1.03 to -1.01 | 0.0 | -5.1R | 5.1R |

**3R exit**

| Entry, 5-pip buffer | Trades | Won | Average per trade | 95% range | Profit factor | Total | Worst drop |
|---|---|---|---|---|---|---|---|
| A · Order block only | 31 | 23% | -0.11R | -0.65 to +0.54 | 0.86 | -3.5R | 11.5R |
| B · End of the imbalance only | 62 | 21% | -0.10R | -0.54 to +0.36 | 0.87 | -6.5R | 18.8R |
| C · Midpoint, narrow only | 46 | 22% | -0.03R | -0.57 to +0.64 | 0.97 | -1.2R | 15.6R |
| D · Your rule: block first, else imbalance | 73 | 26% | +0.10R | -0.32 to +0.58 | 1.13 | 7.3R | 13.8R |
| E · Imbalance with a strong block | 9 | 0% | -1.03R | -1.04 to -1.02 | 0.0 | -9.3R | 9.3R |

**Inconclusive.** The plan called fewer than 100 trades inconclusive; gold has 34 and 73. At 3R the average is +0.04 to +0.10R, but the range runs from about −0.4 to +0.6R and +3R came as often as at random (25–26% against 25%). It is no evidence of an advantage, and none against one.

**Precision.** This feed quotes to $0.001 (point and tick). The median spread at the fills was 1.1 to 1.8 pips by session window, so a 1-pip buffer is about as large as the spread. The stop itself is about 60 to 80 pips from the entry, which is why the buffer changes little. See chart R14.

## 9. Execution realism

| Test | Before all costs | After spread | After commission and slippage: **main result** | Plus 0.5 pip a night | 1 pip | 2 pips | Trades held overnight |
|---|---|---|---|---|---|---|---|
| Forex, your targets | -0.16R | -0.27R | **-0.39R** | -0.42R | -0.45R | -0.50R | 19% |
| Forex, all out at 3R | -0.05R | -0.15R | **-0.26R** | -0.26R | -0.27R | -0.29R | 15% |

| Test | Before all costs | After spread | **Main result** | Plus $0.25 a night | $0.50 | $1.00 | Trades held overnight |
|---|---|---|---|---|---|---|---|
| Gold, your targets | -0.14R | -0.16R | **-0.19R** | -0.23R | -0.27R | -0.35R | 26% |
| Gold, all out at 3R | +0.14R | +0.12R | **+0.10R** | +0.09R | +0.08R | +0.07R | 19% |

- **Costs are not the only problem.** With your targets the average is already −0.16R before any cost.
- **Financing was not in the test.** No past swap table was available. The columns charge every night against the trade, three nights on Wednesday, and never credit it. The amounts are my assumptions, not broker rates. They show direction and size only.
- **Higher costs** (+0.3 pip spread, 1.0 pip stop slippage): −0.52R and −0.38R, see section 3.
- **Slippage** is assumed: 0.2 pip on Forex stops, 0.5 pip on gold stops. Minute prices cannot show real slippage.
- **Weekend jumps** passed the stop by far in three trades of the 3R test: 13.6, 17.9 and 45.2 pips. They cost −1.7R, −2.9R and −5.9R instead of about −1R (USDCAD twice, AUDUSD once). Whether to hold over a weekend is not in your rules.
- **Limit orders** count as filled when the price is touched. A real broker may fill fewer.

### What the spread does to shorts

Read with MT5 rules: stop placed from the bid chart, triggered by ask. The buffer was never changed.

| | Buffer | Short orders | Refused at placement, only because of the spread | Shorts stopped | Stopped while the chart (bid) stayed below the stop | Bid never got there in the next 24 h |
|---|---|---|---|---|---|---|
| Forex | 0.5 pips | 603 | 0 | 336 | 129 (38%) | 4 |
| Forex | 1 pips | 603 | 0 | 333 | 141 (42%) | 9 |
| Forex | 1.5 pips | 603 | 0 | 330 | 133 (40%) | 7 |
| Forex | 2 pips | 603 | 0 | 327 | 138 (42%) | 6 |
| Forex | 2.5 pips | 603 | 0 | 322 | 130 (40%) | 3 |
| Forex | 3 pips | 603 | 0 | 324 | 138 (43%) | 2 |
| Gold | 1 pips | 47 | 0 | 31 | 3 (10%) | 0 |
| Gold | 5 pips | 47 | 0 | 31 | 8 (26%) | 0 |
| Gold | 10 pips | 47 | 0 | 31 | 6 (19%) | 0 |

- **No short was refused at placement only because of the spread.**
- On Forex about four in ten short stops were triggered while the bid chart was still below the stop in that minute. Nearly always the bid followed within a day: with a 1-pip buffer only 9 of 141 cases never did.
- So the spread mostly brings the stop forward. It rarely decides whether the trade is stopped at all.

### Data gaps

All 11 Forex pairs miss the same weeks. The longest gap is 1 May to 9 August 2026. Exact times per pair are in [res_cov.json](evidence/strategy_evidence_package/research/results/res_cov.json).

| | Trades | Held across a gap | Setup within 14 days after a gap | Average without both |
|---|---|---|---|---|
| Your targets | 400 | 1 | 29 | -0.42R (-0.61 to -0.19), 370 trades |
| All out at 3R | 823 | 1 | 53 | -0.24R (-0.36 to -0.13), 769 trades |

| Pair | Trades (targets / 3R) | Held across a gap | Within 14 days after one | 2026 trades before 1 May / after 9 August, 3R |
|---|---|---|---|---|
| EURUSD | 10 / 18 | 0 / 0 | 0 / 0 | 9 / 9 |
| GBPUSD | 15 / 23 | 0 / 0 | 2 / 4 | 8 / 15 |
| USDJPY | 14 / 29 | 0 / 0 | 3 / 3 | 10 / 19 |
| USDCAD | 49 / 92 | 0 / 0 | 3 / 4 | 11 / 6 |
| GBPNZD | 46 / 98 | 0 / 0 | 3 / 5 | 11 / 7 |
| AUDUSD | 37 / 89 | 0 / 0 | 2 / 7 | 14 / 5 |
| NZDUSD | 51 / 104 | 0 / 0 | 1 / 5 | 11 / 12 |
| USDCHF | 52 / 108 | 1 / 1 | 5 / 8 | 7 / 10 |
| EURJPY | 52 / 96 | 0 / 0 | 5 / 8 | 11 / 11 |
| GBPJPY | 55 / 108 | 0 / 0 | 4 / 5 | 8 / 12 |
| EURGBP | 19 / 58 | 0 / 0 | 1 / 4 | 6 / 5 |

The gaps do not explain the loss. Gold has no such gap.

## 10. How sure is this?

| Question | Answer |
|---|---|
| Could the loss be bad luck? | Unlikely for the rules as coded. Both main ranges lie below zero, every year lost, and two separate parts of the data agree |
| Is there a small hidden advantage? | None seen. The +3R rate equals random to within about ±3 points |
| Are the 11 pairs independent? | No. They share currencies and dates, so the real evidence is thinner than 823 trades sounds |
| What does it prove about **your own** trading? | Nothing directly. It tests the written rules with my numbers for "significant", "plenty" and "narrow" |
| Comparison with the earlier study | That study also ended with NO-GO. Its rules differed, so the averages cannot be compared one for one |

## 11. Recommendation

**Do not start the MT5 EA, and do not run another cycle of the same kind.** Changing numbers until this data looks good would only fit the past.

If you want to go on, the useful next evidence is your own: a list of trades you really took, with entry, stop and exit, including the losses. Comparing them with the coded rules would show whether something in your judgement is missing from the written rules. That is your choice, not a step I have started.

## 12. Added later: trades in front of equal lows (RETROSPECTIVE ANALYSIS of a SUPERSEDED rule)

> The refusal rule behind this section was withdrawn by the user in version 2. The counts are kept as history. They are not a test.

You corrected the rules after these results were known: no entry against untouched equal lows (highs). The tested code did not have this rule. So I counted how many simulated trades broke it. This is a **look back, not a new test**: the data is already used, and "within 1R" is my number.

| Test | Trades | Untouched equal lows (highs) within 1R beyond the stop | Their average | All other trades | Their average |
|---|---|---|---|---|---|
| Forex, your targets | 400 | 99 | -0.27R (-0.61 to +0.13) | 301 | -0.44R (-0.64 to -0.21) |
| Forex, out at 3R | 823 | 232 | -0.23R (-0.43 to -0.01) | 591 | -0.27R (-0.41 to -0.11) |
| Gold, your targets | 34 | 7 | -0.74R (-1.03 to -0.02) | 27 | -0.04R (-0.75 to +0.89) |
| Gold, out at 3R | 73 | 13 | -0.10R (-1.02 to +0.98) | 60 | +0.14R (-0.33 to +0.64) |

- About one Forex trade in four would have been refused.
- **The remaining trades still lost.** At 2R, 3R and 10R beyond the stop the Forex picture is the same.
- The refused Forex trades did not do worse than the others. Gold has too few trades to say.
- Refusing a trade can free the pair for a later one. That is not included.
- Not covered: session opens and daily levels as a reason to refuse, and session opens as targets.

## 13. Sessions

Unchanged copy of Part B. Definitions and timing tables (Part A): [original](evidence/strategy_evidence_package/10_SESSIONS_AND_TIMING.md). No session filter belongs to the strategy.

With six windows, two directions and two target rules, some rows will look good by chance. The plan asked for three things before calling a window different: a 99.2% range that excludes the other windows' average, the same sign in both data sets, and enough trades.

### Forex, all signals, out at 3R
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

### Forex, your targets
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

### Gold, all signals, out at 3R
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

## 14. Better values for ten random-draw figures

The published tables keep the original figures. With 400,000 draws both programs agree within 0.003R on these:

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

None changes a conclusion. The last one makes the 30/5 row look less good than published.
