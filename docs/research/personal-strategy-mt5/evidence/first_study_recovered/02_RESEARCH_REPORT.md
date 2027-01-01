# LMS strategy: research report and decision

31 December 2026. Companion file: `01_STRATEGY_SPECIFICATION.md`. Supersedes the earlier `LMS_strategy_audit_report.md`, with corrections listed in section 20.

**R** = the amount risked on one trade. +3R means winning three times the risk. **PF** (profit factor) = money won ÷ money lost; 1.0 is break-even. **CI** = 95% confidence interval.

Statements this report keeps to: a valid synthetic signal is not a profitable strategy. A positive historical backtest is not proof of future profitability. A repaired copy is not the unchanged original. A proxy instrument is not the real instrument. A simulated order is not a broker-confirmed execution. A passing static test is not proof of native compilation.

## 1. Executive assessment

**Decision: NO-GO for building an MT5 EA from the current rules.**

1. **The unmodified script cannot produce an entry, on any market.** Two independent coding faults each prevent it. Its zero entries say nothing about whether the idea is good or bad.
2. **With those two faults repaired, the entry signal performed like a random entry.** Over 2021–2025 on EURUSD, GBPUSD and USDJPY, 766 filled signals reached +1R before the stop 47% of the time; random entries did so 46%. At +3R it was 23% against 24%. At +10R, 9% against 9%.
3. **After costs there is no demonstrated profit.** At your default settings: 69 trades in five years, +0.26R average, CI −0.43 to +1.01, and exactly 0.0R in the 2025 holdout (10 trades).
4. **Even that small profit comes from a third fault.** It depends on plans whose stop had already been hit before the signal appeared. Applying your own documented rule (T-07) leaves 15 trades, 1 winner and −16.2R.
5. **The choice of retest rule does not change the answer.** Variants A and B both match random entries.

This does not prove that the idea can never work. It shows that these rules, as coded and repaired, have no measurable edge in this data, so an EA would automate a signal with no demonstrated value.

## 2. Verified strategy specification

In full in `01_STRATEGY_SPECIFICATION.md`: every stage, with source lines, inputs, conditions, state variables, outputs and failure conditions, and each item tagged as documented, implemented, inferred, defect or unspecified.

Direct answers to your questions:

| Question | Answer |
|---|---|
| Is momentum necessary? | Yes, on the parent leg and again in the 1-minute pattern |
| Is it checked at the right time? | Yes. It uses only closed bars, once the fourth pivot is confirmed |
| Is a sweep seen live or only drawn later? | Live, at the close of the sweeping candle. Pivot labels are drawn back in time and look earlier than they were known |
| Can sweep, momentum and BOS share a candle? | Sweep and first pivot can. Momentum and BOS can |
| Is the liquidity anchor mandatory? | Yes, always, with no switch. Without one the pattern is dropped |
| Does higher-timeframe data leak from the future? | No |

## 3. Source and baseline integrity

| Item | Value |
|---|---|
| Repository | `Flux-web3/Flux-Stretagy`, `601bf8b7d3ab4d77d9170304b549f571bd6de7a4` (= `origin/main`) |
| Canonical script | `pine/liquidity_structure_engine.pine`, 3,978 lines, SHA-256 `3b0efa9b5e01d4149671d35d28b1d9522b15e48cc2039866685839aade9ac867` |
| Working tree | Unchanged. Nothing committed or pushed |
| Repository's own checks, re-run | 207 of 207 tests pass; static audit passes; TradingView export matches the source |

## 4. Complete signal lifecycle

Counts for repaired copies, 15m, three pairs, 2021–2025:

| Stage | Variant A | Variant B |
|---|---:|---:|
| Block touched while waiting | 1,316 | 719 |
| Block invalidated while waiting | 342 | 192 |
| Scanner armed | 1,191 | 676 |
| 1-minute pattern confirmed (one scan began before its scored window) | 1,192 | 676 |
| … of which the stop had already traded | 666 (56%) | 382 (57%) |
| Accepted at your default limits | 117 | 77 |
| … order already beyond its stop | 33 | 17 |
| … never filled within 24h | 15 | 12 |
| **Filled trades** | **69** | **48** |

Refusals at default limits are mostly the stop cap (8 pips and 2 × 1-minute ATR): 1,023 of 1,192 in Variant A. **On 60m EURUSD the defaults allowed no trade in five years. On BTC and ETH they allowed none in 2025**, because "8 units" means 8 ticks there, i.e. 8 cents.

## 5. Original source defects

| ID | Fault | Consequence |
|---|---|---|
| **D1** (L1623) | The scanner compares a block with "the last block scanned". That starts empty (`na`), and in Pine any comparison with `na` is false | The scanner never arms |
| **D2** (L3558–3570, L3675) | The search for an earlier retest starts on the candle right after the block, which nearly always overlaps it | Blocks are marked used as soon as they are created |
| **D3** (L1583–1596) | After a touch, nobody checks whether the block is later broken | Signals can appear after their stop has been hit |

On real data the unmodified script (20 EURUSD chunks spread over the five years) produced 219 setups, **0 waiting blocks and 0 entries**.

D1 is already described in ADR-043 on your unmerged PR #10 branch. I previously said it was not; that was wrong. D2 and D3 are not described there.

## 6. Diagnostic repair details

All in separate research copies; the canonical file is untouched.

| Copy | Change |
|---|---|
| `d1` / `d2post` | One fault repaired at a time. Each still gives zero entries |
| **Variant A** (`post`) | D1 repaired; earlier touches ignored, earlier invalidations still honoured |
| **Variant B** (`leave`) | D1 repaired; an earlier touch counts only after a candle has left the block |
| `postmon` | Variant A plus D3 repaired |
| 12 mutants | One rule deliberately broken in each, to prove the tests notice |

Backtests used copies with drawing options turned off for speed; events were identical on a real chunk (54 of 54).

## 7. Synthetic test results

**132 of 132 assertions pass.** Expected values were calculated by hand from the scenario design.

| Test | Expected | Result |
|---|---|---|
| Long, Option A | 1.1007 / stop 1.1002 / target 1.1093 | match |
| Short mirror | 1.0993 / 1.0998 / 1.0907 | match |
| Option B, both directions | stop at the protected low/high, not the block edge | match |
| USDJPY, both directions | 150.07 / 150.02 / 150.93 | match |
| Stop over 8 pips, JPY and non-JPY | no plan | match |
| Missing sweep, momentum, BOS or anchor | rejected **for that reason** | match |
| Early, invalid, expired, duplicate, same-bar duplicate | correct state | match |
| Price gaps through the block | invalidated | match |
| Return both before and after confirmation | A enters, B does not | match |
| Stop broken before confirmation | current code still signals; repaired copy does not | D3 confirmed |
| Unmodified script, every scenario | zero entries | match |
| Mutation tests | results must change | 16 of 16 detected |

Not covered: the countertrend "scalp-only" path and scanner slots 2 and 3.

## 8. Quant engine comparison and selection

| | FortaFlow | Spatium | Synodos | TickScalper |
|---|---|---|---|---|
| Real backtester? | Yes | Yes | No, order-book paper simulator | No research engine found (search only) |
| Tests I ran in a copy | 470 pass | 107 of 108 pass¹ | not run | not run |
| Bid and ask series | No | No | Order book | – |
| Limit orders | No, next-bar market only | No | Immediate orders only | – |
| 1-minute path inside a 15m bar | No | No | No | – |
| Multi-timeframe without lookahead | Yes | Limited | No | – |
| Partial exits | No | Yes | – | – |
| Financing | No | Perp funding | No | – |
| Walk-forward | None found | Yes | No | – |
| Stop/target ambiguity | Stop first | Candle-based | – | – |

¹ The failure is a "regenerated file must match exactly" test. I ran Node 22; the project requires Node 26. I did not establish the cause.

**Best candidate:** FortaFlow for general bar-based research; Spatium for walk-forward and record keeping. **Neither can test this strategy correctly**, because it needs a limit order filled on the right side of bid/ask, minute by minute. A separate harness was required. It has 22 hand-checked cases, all passing, and no product code was changed or imported.

## 9. Data provenance and quality

FXCM's public sample files (`candledata.fxcorporate.com`), 1-minute bid and ask, UTC, 3 January 2021 to 2 January 2026. SHA-256 of every file is in the package. FXCM documents this as a free sample for personal use under its EULA; I could not open the EULA page itself (HTTP 403), so check the terms before any commercial use. FXCM says these are its lowest, Active Trader spreads: **your broker's costs may be higher.**

| | EURUSD | GBPUSD | USDJPY |
|---|---:|---:|---:|
| 1-minute bars | 1,794,245 | 1,792,487 | 1,789,622 |
| Duplicates, wrong order, prices ≤ 0 | 0 | 0 | 0 |
| Ask below bid at close | 12,639 (0.70%) | 2,969 (0.17%) | 4,158 (0.23%) |
| Largest crossing, pips | 2.0 | 2.0 | 1.8 |
| Spread, median / 95% / 99%, pips | 0.2 / 0.6 / 3.6 | 0.5 / 1.6 / 8.9 | 0.4 / 1.1 / 5.5 |
| Median spread at 21:00 UTC | 1.4 | 3.0 | 2.1 |

- **Crossed quotes** are 90–99% in 2021. They are not treated as zero spread: each was rebuilt around its mid price using the normal spread for that pair, year and hour. Section 13 shows that raw, rebuilt and excluded data give the same conclusion.
- **Gaps:** nine days from 30 June 2023 and 23 August 2024, 30 days from 13 December 2024, 7 days from 20 June 2025, 16 days from 11 July 2025.
- Bars are joined (each opens at the previous close), so **real slippage inside a session cannot be measured here and is assumed.**
- 52-week highs and lows need more history than each chunk had, so those targets were absent.

**Other markets.** This FXCM source has no gold, silver, index, oil or crypto files (all HTTP 404). Binance has BTC, ETH, tokenised gold and a gold perpetual, but trades only, without historical bid/ask in these files. Gold and indices therefore remain **untested**, and I did not substitute the Binance gold proxies.

## 10. Full FX backtest methodology

The planned run finished: **860 of 860 chunks, no failures.** It was resumed, not duplicated. An extra 684 chunks covered Variant B on the other two pairs and the sensitivity tests, also with no failures; that batch hit a time limit once and was resumed from where it stopped.

- The main test, thresholds and data split were written down before any FXCM result was seen, along with an amendment on quote handling: development 2021–23, validation 2024, holdout 2025. Nothing was tuned. Caveat: 2025 had already been seen on crypto and EURUSDT.
- Signals use mid prices. Longs buy at ask and exit at bid; shorts the reverse.
- An order is placed one minute after the 15m bar closes. If price is already past the stop, it is rejected.
- If stop and target fall in the same minute, the stop counts. No target is credited in the fill minute. A stop that gaps fills at the next available price.
- Baseline cost: real spread + 0.7 pip commission + 0.2 pip stop slippage. Conservative: a further 0.3 pip of spread, 1.0 pip stop slippage and 0.5 pip per night of financing. **Spread is observed; everything else is assumed.**
- One position per pair. CIs resample whole calendar weeks, because trades cluster.

**The 24-hour expiry, half closed at 3R and fixed stop are my test assumptions, not your rules.**

Setting groups: **V1** = your defaults. **V2** = no ATR cap. **V3** = no stop caps. **V4** = no caps, targets 3–20R. V4 is the least restrictive and gives the largest sample.

## 11. Results by instrument, timeframe, year and direction

### Signal quality alone, no trade management

Share of filled signals reaching each level before the stop. "Random" = same pair, direction, risk and time of day, in a different week.

| | Filled | +1R | +2R | +3R | +5R | +10R |
|---|---:|---:|---:|---:|---:|---:|
| **Variant A, 15m** | 766 | 47% | 30% | 23% | 15% | 9% |
| Random | | 46% | 31% | 24% | 16% | 9% |
| **Variant B, 15m** | 429 | 47% | 33% | 25% | 16% | 10% |
| Random | | 46% | 31% | 24% | 16% | 9% |
| Variant A, 60m, EURUSD | 94 | 48% | 33% | 24% | 16% | 6% |
| Random | | 51% | 35% | 26% | 16% | 7% |
| Variant A, 5m, EURUSD | 662 | 44% | 30% | 21% | 15% | 9% |
| Random | | 46% | 31% | 23% | 15% | 8% |

**This is the most important table in the report.** It does not depend on commission, targets, expiry or partial closes.

### Trades, Variant A, baseline cost

| | Trades | Win | Net R | Avg R | CI | PF | Max drawdown |
|---|---:|---:|---:|---:|---|---:|---:|
| **V1 all** | 69 | 25% | +17.7 | +0.26 | −0.43 to +1.01 | 1.29 | 22R |
| V1 development | 48 | 25% | +9.7 | +0.20 | −0.59 to +1.12 | 1.23 | 21R |
| V1 validation | 11 | 18% | +7.9 | +0.72 | −1.10 to +3.32 | 1.85 | 4R |
| **V1 holdout 2025** | 10 | 30% | 0.0 | 0.00 | −1.11 to +1.81 | 1.00 | 5R |
| V2 all | 233 | 20% | −46.1 | −0.20 | −0.49 to +0.15 | 0.77 | 77R |
| V3 all | 367 | 23% | −27.8 | −0.08 | −0.33 to +0.18 | 0.90 | 75R |
| **V4 all** | 594 | 21% | −41.9 | −0.07 | −0.23 to +0.10 | 0.91 | 78R |
| V4 holdout 2025 | 108 | 17% | −24.8 | −0.23 | −0.60 to +0.23 | 0.72 | 31R |

### Breakdown, V4, baseline cost

| | A trades | A net R | A avg R | B trades | B net R | B avg R |
|---|---:|---:|---:|---:|---:|---:|
| EURUSD | 198 | −37.7 | −0.19 | 110 | −11.4 | −0.10 |
| GBPUSD | 195 | +0.4 | 0.00 | 115 | +8.0 | +0.07 |
| USDJPY | 201 | −4.6 | −0.02 | 128 | +6.3 | +0.05 |
| 2021 | 108 | +11.8 | +0.11 | 66 | +26.9 | +0.41 |
| 2022 | 108 | +16.4 | +0.15 | 62 | +21.3 | +0.34 |
| 2023 | 140 | −24.1 | −0.17 | 91 | −29.7 | −0.33 |
| 2024 | 129 | −21.1 | −0.16 | 77 | +0.5 | +0.01 |
| 2025 | 108 | −24.8 | −0.23 | 57 | −16.2 | −0.28 |
| Long | 307 | −15.2 | −0.05 | 177 | +25.3 | +0.14 |
| Short | 287 | −26.7 | −0.09 | 176 | −22.4 | −0.13 |
| Trending, high volatility | 96 | −20.1 | −0.21 | 52 | −10.5 | −0.20 |
| Trending, low volatility | 103 | +18.2 | +0.18 | 62 | +25.9 | +0.42 |
| Ranging, high volatility | 172 | −2.6 | −0.01 | 98 | +7.9 | +0.08 |
| Ranging, low volatility | 206 | −42.5 | −0.21 | 128 | −23.4 | −0.18 |

Every CI in this table includes zero. The best-looking cell, "trending, low volatility", is one of 28; a cell like that is expected by chance and is not a recommendation.

Trade shape (A, V4): average winner +3.4R, average loser −1.0R, longest losing run 28, median holding time 81 minutes, median worst move −1.00R, median best move +0.8R, median commission and slippage cost 0.07R, median risk 9.6 pips.

**Other timeframes, EURUSD, Variant A.** 60m: 66 trades at V4, −11.1R. 5m: 505 trades, −194.1R, CI −0.53 to −0.24, a clear loss.

## 12. Retest interpretation comparison

| | Variant A | Variant B |
|---|---|---|
| Rule | First return **after** confirmation | First return after price **leaves**, even before confirmation |
| V1 | 69 trades, +0.26R, CI −0.43 to +1.01 | 48 trades, +0.20R, CI −0.58 to +1.09 |
| V4 | 594 trades, −0.07R, CI −0.23 to +0.10 | 353 trades, +0.01R, CI −0.21 to +0.24 |
| V4 holdout | 108 trades, −0.23R | 57 trades, −0.28R |
| Better than random entry? | No | No |

The project history supports both readings (specification, section 5), so I have not chosen. **The results do not separate them.** Which one you meant is a question of intent only you can answer.

## 13. Execution-cost sensitivity

Average R per trade, with CI:

| | A, V1 | A, V4 | B, V1 | B, V4 |
|---|---|---|---|---|
| Spread only | +0.51 (−0.17 to +1.25) | +0.04 (−0.12 to +0.21) | +0.46 (−0.31 to +1.35) | +0.12 (−0.10 to +0.36) |
| Baseline | +0.26 (−0.43 to +1.01) | −0.07 (−0.23 to +0.10) | +0.20 (−0.58 to +1.09) | +0.01 (−0.21 to +0.24) |
| Conservative | −0.03 (−0.74 to +0.74) | **−0.21 (−0.37 to −0.03)** | −0.09 (−0.88 to +0.83) | −0.13 (−0.36 to +0.11) |

Default stops have a median of 4.1 pips, so commission and slippage alone cost 0.17R per trade.

**Crossed quotes** (net R; A V1 / A V4 / B V1 / B V4): rebuilt +17.7 / −41.9 / +9.8 / +2.9; raw +17.7 / −45.3 / +9.8 / −0.5; excluded +14.1 / −49.1 / +6.2 / −6.3. Conclusions do not change.

## 14. Statistical robustness and sample size

**Result against the thresholds set in advance:**

| Requirement | Result (A, V1) | |
|---|---|---|
| At least 200 holdout trades | 10 | Fail |
| Profit factor at least 1.25 in holdout | 1.00 | Fail |
| Lower CI bound above zero | −1.11 | Fail |
| Holdout positive under conservative costs | −0.27R | Fail |

- **Dependence on a few trades.** Remove the best 5% of trades and V1 goes from +17.7R to −8R. In V4, the best 10 of 594 trades contribute +69R.
- **Sample size.** Results vary by about 1.95R per trade. Detecting a real edge of +0.10R needs about 3,000 trades, or 25 years at V4's rate. Even +0.20R needs about 750. At default settings the strategy trades 14 times a year.
- **Multiple testing.** More than 100 combinations were examined. A few good-looking cells are expected by chance, and none is offered as a finding. The strongest scenario, Variant B with no partial close and a 120-hour expiry, is +0.18R with CI −0.09 to +0.45 before any correction.

**The third fault matters.** With plans removed when their stop had already traded:

| | Trades | Net R | Avg R |
|---|---:|---:|---:|
| A, V1 | 69 → **15** | +17.7 → **−16.2** | −1.08 |
| B, V1 | 48 → **12** | +9.8 → **−12.2** | −1.02 |
| A, V4 | 594 → 315 | −41.9 → −38.1 | −0.12 |
| B, V4 | 353 → 185 | +2.9 → −10.6 | −0.06 |

This was measured by filtering finished signals, not by re-running the scanner with D3 repaired. A scanner freed earlier might pick up a few other blocks.

### Unspecified rules, tested as labelled scenarios (V4, net R)

| Scenario | A | B |
|---|---:|---:|
| Close everything at 3R | −95.3 | −33.9 |
| Close half at 3R (baseline) | −41.9 | +2.9 |
| Half at 3R, then stop to break-even | −47.3 | −4.3 |
| No partial, hold to target | +9.4 | +43.4 |
| Order expiry 4h / 24h / 120h | −56.0 / −41.9 / −22.2 | −20.2 / +2.9 / +22.6 |
| Overlapping positions allowed | −72.8 | −7.1 |
| One position across all pairs | −3.5 | +7.5 |
| One re-entry after a stop | −160.1 | −97.7 |
| 07:00–17:00 UTC only | −24.5 | +14.1 |
| No Friday signals | −41.4 | +11.0 |
| Account drawdown at 0.25 / 0.5 / 1% risk | 18 / 33 / 57% | 14 / 27 / 48% |

No scenario has a CI wholly above zero. **None is recommended as your rule.** News filters were not tested, as I had no reliable historical news calendar.

### Parameter sensitivity, EURUSD 2021–2023 only (holdout untouched)

| Change | Trades (V4) | Avg R | CI | +1R, signal / random | +3R, signal / random |
|---|---:|---:|---|---:|---:|
| None (Variant A) | 118 | 0.00 | −0.35 to +0.42 | 52 / 49% | 26 / 25% |
| Higher-timeframe filter off | 139 | −0.09 | −0.39 to +0.25 | 52 / 49% | 24 / 26% |
| Swing length 2 | 129 | 0.00 | −0.31 to +0.34 | 43 / 45% | 24 / 22% |
| Swing length 5 | 84 | −0.02 | −0.42 to +0.43 | 53 / 48% | 26 / 23% |
| Stronger momentum (1.5 × ATR) | 98 | −0.06 | −0.44 to +0.39 | 51 / 49% | 23 / 25% |
| Scanner on 5m instead of 1m | 59 | −0.03 | −0.50 to +0.49 | 49 / 47% | 26 / 24% |
| No 1-minute momentum rule | 120 | −0.02 | −0.35 to +0.36 | 53 / 49% | 26 / 23% |

The result does not hinge on one setting: every version sits at break-even or slightly below, close to random entries. Removing the higher-timeframe filter or the 1-minute momentum rule makes no measurable difference, so neither shows added value here.

## 15. Repainting and lookahead

- Higher-timeframe values use the confirmed previous bar. No leakage found.
- **Truncation test:** two real chunks were re-run with the last 137 and 411 bars removed. All 52 and 56 earlier events were identical.
- Pivots are confirmed three bars late but drawn at their true position, so the chart looks better informed than it was. A signal appears at the close of the 15m bar, up to 14 minutes after the 1-minute pattern completes.
- **Chunking:** history was processed in overlapping pieces. In the first scored day of a piece, about 7% of setups were missed compared with a longer history, and those found were 99% identical. The effect fades with more history.
- Not tested: live bar-by-bar behaviour on TradingView itself.

## 16. Native TradingView compilation status

**UNVERIFIED.** I have no access to TradingView's compiler.

| | |
|---|---|
| Official limit | 100,256 compiled tokens per script |
| My estimate for the current script | about 131,000–132,000: **expected to be rejected** |
| Basis | My token counter reproduces both sizes recorded in the repository; those records have no screenshot |

Options: split into an indicator (about 75,000) plus a library (about 66,000) as PR #10 does; or separate the signal engine from the drawing script. Removing duplicates alone saves at most about 6,600 tokens, which is not enough. All results here come from PineTS, an independent interpreter, not from TradingView.

## 17. Cross-market generalisation

| Market | Data | Finding |
|---|---|---|
| EURUSD, GBPUSD, USDJPY | Real bid/ask, 5 years | No edge over random |
| BTCUSDT, ETHUSDT | Trades only, 2025, spread assumed | A: +1R 51% and 57% against 48% random. B: 48% and 54% against 44% and 48%. One year, before fees, not conclusive |
| EURUSDT | Proxy, not EURUSD | 13 filled signals: too few |
| Gold, silver, indices, oil | No suitable data | **Untested** |

ETH under Variant A is the most favourable single result (+2R 42% against 32%), but it does not repeat in BTC or in Variant B's trades (−1.2R before fees). A claim of "all markets" is not supported. The "8 units" stop cap must be defined per market before the script can trade anything but forex.

## 18. MT5 implementation feasibility

**Technically feasible, not justified now.** Research only; nothing was built.

| Topic | Finding |
|---|---|
| Logic | Portable. Everything is closed-bar arithmetic and state |
| Prices | MT5 forex charts are built from **Bid**. My tests used mid, TradingView uses its own feed. Swept levels can differ by a fraction of a pip |
| Session time | Daily and 240-minute bars depend on broker server time, which changes levels and bias |
| Small stops | A 4-pip stop may break a broker's minimum distance (`SYMBOL_TRADE_STOPS_LEVEL`). Must be read per symbol |
| Orders | Expiry support varies (`SYMBOL_EXPIRATION_MODE`). Swaps are per symbol, tripled on one weekday |
| Testing | Use "real ticks", not generated ticks or open prices |

**Parity plan, if ever approved:** (1) freeze one repaired reference and its event log; (2) feed the same exported bars to both versions; (3) compare every sweep, pivot, setup, block state, scan and plan, in that order; (4) require identical events and prices within one tick; (5) only then compare fills on real ticks; (6) repeat on a second broker's data to measure feed sensitivity. The synthetic scenarios here can be reused as the first acceptance test.

## 19. Outstanding strategy decisions

| # | Decision | Why it matters |
|---|---|---|
| 1 | First return: Variant A or B? | Changes which blocks are used |
| 2 | Should a scan stop when its stop level breaks? | Docs say yes, code does not. Removes over half of all signals |
| 3 | Order type and expiry | No rule exists |
| 4 | Partial size at 3R and what happens to the stop | No rule exists |
| 5 | Risk per trade, maximum positions, total exposure | No rule exists |
| 6 | Re-entry after a stop | No rule exists |
| 7 | Session, news and weekend rules | No rule exists |
| 8 | Stop cap for non-forex markets | "8 ticks" blocks all crypto trades |
| 9 | If a block is touched while the scanner is busy, is it lost? | Currently yes, silently |

## 20. Reproducible commands, files, hashes and evidence

Everything is in `LMS_research_package.tgz`; `README.md` has commands and `SHA256SUMS` lists every file.

**Corrections to what I told you earlier**
- PR #10 **does** document fault D1 (ADR-043). I had said it did not.
- The first report's results table counted orders already past their stop as −1R losses. They are now rejected as invalid, and that table is withdrawn.

**Limits of this work:** one FX data source; assumed commission, slippage and financing; an independent Pine interpreter; no live test; no metals or indices.

## 21. Decision

# NO-GO

Not for an EA, and not for demo or live trading of the current rules.

**What would reopen the question:**
1. You settle decisions 1 and 2 in section 19.
2. The rules change for a reason you can state in advance, not because a cell above looked good.
3. The changed signal beats random entries in the section 11 test, on data not used to design it. 2025 is now used, so this needs 2026 data onwards or new instruments.
4. Only then are costs, management rules and an EA worth examining.

The test harness is reusable, so a revised rule set can be checked the same way.
