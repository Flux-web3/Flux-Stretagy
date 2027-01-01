# Test evidence

All numbers are from the final research copy, frozen before the market run (`research/frozen_v3.sha`).

| Check | Result |
|---|---|
| Rule tests on drawn candles, long and mirrored short | 307 runs, 559 checks, **0 failed** (251 / 429 at first; 56 runs were added for the leg-2 case and the exact 70% and 75% limits) |
| Older documented examples, expected values taken from the rules | 35 runs, 54 checks, **0 failed** |
| Entry, stop and targets computed twice (Pine and Python), drawn cases | 249 runs, **0 different** |
| The same on real prices | 973 comparisons, **0 different** |
| 10R and 20R limits: inside, exactly on, one step outside; long and short | 36,000 checks passed |
| Session clock, both daylight saving changes | 21 checks passed |
| Faults planted in the results | 11 planted, **all found** |
| Order simulator: fills, gaps, costs, stop first | 15 checks passed |
| Deliberately wrong copies | 24 copies, **all caught** |

## Does each rule have a test that can fail?

Each wrong copy removes or bends one rule. A test only counts if the wrong copy gives a different answer.

| Rule | Wrong copy | What it does wrong |
|---|---|---|
| S3 | `x_wickgrab`, `x_littlebreak`, `x_deepcancel` | Ignores real breaks. Accepts one little candle. Cancels on a deeper low |
| S5 | `x_wicktwoleg`, `x_anybreak` | Accepts a wick. Accepts any small close |
| S6 | `x_bosonly` | Ignores the break of the old high |
| S9 | `x_no75` | Ignores the 75% limit |
| S10 | `x_onlyone`, `x_not12`, `x_not13`, `x_fvgok`, `x_legonedisp` | Accepts one condition. Drops 1+2. Drops 1+3. Ignores the imbalance. Treats a strong candle as an imbalance |
| E1 | `x_noconsume`, `x_gapnoconsume`, `x_nodepart` | Revives a used zone. Counts a return before price left |
| E3 | `x_gapstart`, `x_nopref` | Enters at the beginning of the imbalance. Ignores the block |
| E5 | `x_ltfwick`, `x_ltfanybreak` | Accepts a 1-minute wick or a tiny break |
| O1 | `x_nomonitor`, `x_nolate`, `x_bufsign` | Plans after the stop level traded. Buffer on the wrong side |
| O6 | `x_noguard` | Two plans for one setup |
| S12 | `x_htfbypass` | Skips the trend filter |

## What the older tests prove

**Not these rules.** You asked for this to be checked.

- The 75 synthetic checks of the earlier study tested a different version: wick breaks, no buffer, another entry price.
- The Python tests in the repository (207 run and pass today) check separate Python models or search the source for lines of text. They do not run the Pine code. None of them covers rules S3, S5, S9, S10, E1, E3, E4 or O2 as you described them.

## Limits

- Trades, tables and planted faults: see `12_RECONCILIATION_REPORT.md`.
- **Rule E6, no entry against equal lows, has no test.** You gave it after the tests; it is not in the code yet.
- PineTS is an offline Pine runtime. TradingView itself was not used, and neither was MT5.
- Drawn candles prove that a rule is followed. They say nothing about profit.
- Not run one by one: week, month and 52-week levels; an anchor older than 500 candles; the three separate missing parts of a trend-filter reversal.
- The full list of the 385 documented scenarios, with one verdict each, is in `6_SCENARIO_REGISTER.md`.
