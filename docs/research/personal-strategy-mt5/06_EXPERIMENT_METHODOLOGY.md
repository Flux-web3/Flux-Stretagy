# The 817-part experiment: methodology

**Frozen on 31 December 2026, 17:10:13 UTC** (`final_results_2`). Do not change or rerun it. Results: [document 7](07_EXPERIMENT_RESULTS.md). Plan with all amendments, written before results were seen: [RESEARCH_PLAN.md](evidence/strategy_evidence_package/research/RESEARCH_PLAN.md).

| Identity | Value |
|---|---|
| Snapshot | [SNAPSHOT.json](evidence/strategy_evidence_package/research/results/SNAPSHOT.json), with a hash for each result file |
| Manifest of all parts | [manifest_817.csv](evidence/strategy_evidence_package/research/results/manifest_817.csv), SHA-256 `56458e4dbf4bc6e30229dda8a2a42e628f84ba8866085b156b0f3186d3e0a02a` |
| Rule code | [research.pine](evidence/strategy_evidence_package/research/research.pine), SHA-256 `d4e56ac27c805318ffbca1aee280da3f02f1e2e28c3fd17d858311db6ede49a3` |
| Code as run (same rules, drawing off, requests moved up) | [research_s.pine](evidence/strategy_evidence_package/research/research_s.pine), SHA-256 `a1ea8993eeddaae3ab651aedacd32da9206b5b3b5645a00bf77ebbf00adc947c` |
| Runtime | PineTS 0.13.1. **Not TradingView** |
| Label | HISTORICAL DATA TEST of the **research copy**. Not of the canonical script, which produces no entry |

## 1. What was tested

The rules confirmed **before** the run: sections 5 to 9 of the [specification](02_STRATEGY_SPECIFICATION.md), with the assumed numbers listed there.

**Not in this test:** every version 4 liquidity rule (structural break, visit count, whole zone, triple rule, target by strength). Also missing by fault: 52-week levels. Also limited: 30 days of higher-timeframe history per part, 150 level records, session opens used up at once.

## 2. Parts

| Setup / entry | Trend filter | Parts |
|---|---|---|
| 15m / 1m | 4h | 329 |
| 30m / 1m | 4h | 113 |
| 30m / 5m | 4h | 113 |
| 1h / 1m | 4h | 167 |
| 1h / 5m | 4h | 62 |
| 4h / 15m | Daily | 11 |
| 4h / 30m | Daily | 11 |
| 4h / 15m | 4h (the source's default; expected to reject everything) | 11 |
| **Total** | | **817** |

By market: 80 parts for each of the 8 new pairs, 53 for EURUSD, GBPUSD and USDJPY, 18 for gold. 817 of 817 finished, 0 failed, 3,304,646 setup candles counted twice.

## 3. Data

| Set | Markets and dates | Use |
|---|---|---|
| New pairs | USDCAD, GBPNZD, AUDUSD, NZDUSD, USDCHF, EURJPY, GBPJPY, EURGBP, 2023–2025 | **Main test** |
| New time | All 11 pairs, 2026 to 25 December | **Main test** |
| Seen before | EURUSD, GBPUSD, USDJPY, 2021–2025 | Comparison only |
| Gold | XAUUSD, 1 January 2024 to 30 December 2026 | Separate |

| | Forex | Gold |
|---|---|---|
| Source | FXCM public files, 1-minute bid and ask | Exness public tick archive, turned into bid/ask minutes |
| Address | `https://candledata.fxcorporate.com/m1/{PAIR}/{YEAR}/{WEEK}.csv.gz` | `https://ticks.ex2archive.com/ticks/XAUUSD/{Y}/{M}/Exness_XAUUSD_{Y}_{M}.zip` |
| Files | 3,774 weekly files | 36 monthly files |
| Quote step | – | $0.001 |
| Redistribution rights | **Not verified. Not published here** | **Not verified. Not published here** |

Hashes of the files used: [raw_price_files_not_published.sha256](manifest/raw_price_files_not_published.sha256). Scripts: [dl.sh](evidence/strategy_evidence_package/research/dl.sh), [gold_dl.sh](evidence/strategy_evidence_package/research/gold_dl.sh), [prep.py](evidence/strategy_evidence_package/research/prep.py), [gprep.py](evidence/strategy_evidence_package/research/gprep.py).

**Gaps, the same for all 11 pairs:** about 9 days from 30 June 2023; 9 from 23 August 2024; 30 from 13 December 2024; 7 from 20 June 2025; 16 from 11 July 2025; **100 from 1 May to 9 August 2026**. Gold had none. Exact times: [res_cov.json](evidence/strategy_evidence_package/research/results/res_cov.json).

**Cleaning.** Duplicates and wrong order removed; prices at or below zero dropped. **Crossed quotes** (ask below bid) were never treated as zero spread: each was rebuilt around its middle price with the normal spread of that pair, year and hour. Signals use middle prices, fills use bid and ask. A day starts at 00:00 UTC; with a 17:00 New York day the previous-day high or low differs by more than half a pip on 29 to 53% of days.

**Limits.** The pairs share currencies and dates, so they are not 11 independent tests. Prices were not checked against a second provider.

## 4. Orders and costs

| Point | Used | Kind |
|---|---|---|
| Order | Limit order, one minute after the setup candle closes, lives 24 hours | ASSUMPTION |
| Long / short | Buys at ask, exits at bid / the reverse | Recorded prices |
| Level already traded beyond before the order | Refused | User's rule |
| Stop and target in one minute | The stop counts first | ASSUMPTION, cautious |
| Gap through the stop | Filled at the next available price | Recorded prices |
| Commission | 0.7 pip round trip; gold $0.07 | ASSUMPTION |
| Stop slippage | 0.2 pip; gold $0.05 | ASSUMPTION |
| Higher-cost test | +0.3 pip spread, 1.0 pip slippage; gold +$0.10 and $0.20 | ASSUMPTION |
| Overnight financing | **Not in the main result.** Shown apart at 0.5, 1 and 2 pips a night | ASSUMPTION |
| Positions | One at a time per pair | ASSUMPTION |
| Exit "targets" | **Half** at 3R, rest at the nearest untaken level 10R–20R, fixed stop | 3R and range: source. **Half: ASSUMPTION** |
| Exit "3R" | Everything at 3R | Comparison |

Entry modes A to E, buffers 0 to 3 pips (gold 1, 5, 10), and timeframe pairs were a fixed list. Nothing was selected by result.

## 5. Statistics

- **Main question, fixed in advance:** mode D, 1-pip buffer, 15m/1m, both new data sets together.
- **Range:** 95% interval from resampling whole calendar weeks, because trades in one week move together.
- **Random entries:** same pair, direction, risk and hour, in another week.
- **Gate for another cycle of this kind:** main range above zero, or +3R clearly more often than random, and not from one pair or one year. **Not met.**
- **Too few:** below 100 trades counts as inconclusive.
- Session windows needed a 99.2% range, because six were compared.

## 6. Reconciliation

Full report: [12_RECONCILIATION_REPORT](evidence/strategy_evidence_package/12_RECONCILIATION_REPORT.md). Label: REPRODUCED by a separate program.

| Check | Comparisons | Differences |
|---|---|---|
| Parts and candle counts | 817 | 0 |
| Trade level: signals, prices, fills, exits, sessions, gaps, spread stops | **46,304** | **0** |
| Table rows: trades, wins, totals, drawdown | **394** | **0** |
| Side groups, costs, stop sizes, funnel | **223** | **0** |
| Averages, factors, rates, sessions | 3,780 | 0 |
| Values that use random draws, within a tolerance | 720 | 10, each resolved (C9) |
| Planted faults | 11 | All 11 found |

Results were opened only after the trade-level check and the 394 table rows had passed.

**The checker and the study share no code, but the same author wrote both. No independent person has checked this.** C4 below shows that two programs can share a wrong assumption.

| # | Error found | Effect on results | Fix |
|---|---|---|---|
| C1 | Fill price of every short had a minus sign in the exported list | None; the simulator used the right value | Export fixed |
| C2 | The checker matched plans by zone number | None | Matches by time and direction |
| C3 | A target at exactly 10R was read as 9.9999R (2 cases) | Two targets | Tolerance of 0.000001R in both programs |
| C4 | Spread test used the end of leg 2 as the zone's origin candle, in **both** programs | Spread tables invalid | Origin found from exact logged prices. Tables rebuilt |
| C5 | Same cause in the session tables (zone origin) | Those tables invalid | Rebuilt |
| C6 | One analysis run stopped for lack of memory | None | Repeated |
| C7 | Trades per week divided by 347 instead of 190 weeks | Two fields | Fixed |
| C8 | Wrong label of one side group | None | Label fixed |
| C9 | Ten random-draw values outside tolerance | None; better values are listed | Explained one by one |

INVALID, never quote: "37,393 comparisons, 0 differences". It included 7,767 comparisons that proved nothing (C4).

## 7. Rule tests

SYNTHETIC TEST ONLY: [test evidence](evidence/strategy_evidence_package/4_TEST_EVIDENCE.md), raw output in [rule_tests](evidence/strategy_evidence_package/research/rule_tests). 307 runs with 559 checks, 0 failed; 24 deliberately wrong copies, all caught; 35 older runs with 54 checks; 973 plans computed twice on real prices; 36,000 checks of the 10R and 20R limits; 21 session-clock checks; 15 simulator checks. The repository's 207 Python tests also pass, but they do not run Pine code.

They show that the copy follows the rules as written. They say nothing about profit.

## 8. Reproducing it

**From this archive alone** you can check: every hash; the event logs in [raw_events.zip](evidence/strategy_evidence_package/research/raw_events.zip) (817 files, recorded signals without candles) against the manifest; the trade lists against the tables.

**With prices** you need the two sources above, Python 3 with numpy, Node 22 and `pinets@0.13.1`.

| Step | Script in [research/](evidence/strategy_evidence_package/research) |
|---|---|
| 1. Build the research copy | `mk.py`, then `speed.py` (writes `research_f.pine` and `research_s.pine`) |
| 2. Rule tests, wrong copies | `tests.py`, `acheck.py`, `mut.py`, `runs.mjs` |
| 3. Download and prepare prices | `dl.sh`, `gold_dl.sh`, `prep.py`, `gprep.py`, `gmerge.py` |
| 4. Run the parts | job list `mjobs2`, `wrun*.sh`, `mone23.sh` |
| 5. Results | `evalr.py`, `ses.py`, `gapsp.py`, `spread.py`, `finance.py` |
| 6. Second program | `recon2.py` to `recon5.py`, `resolve10.py`, `faults.py` |
| 7. Snapshot | `manifest.py`, `snap.py` |

The scripts contain folder names of the machine they ran on (`/tmp/...`). Replace them first. This is for **checking** only. A rerun of the same rules answers nothing new.
