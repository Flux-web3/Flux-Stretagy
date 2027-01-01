# MT5 EA preparation specification

**This is a specification only. No EA code exists. The real-price test ended in NO-GO: see `5_RESULTS_AND_RECOMMENDATION.md`.** The rules come from `1_STRATEGY_SPECIFICATION.md` and `8_DEFINITIONS_AND_STATES.md`. The Pine Script is a reference, not a requirement: its limits (one entry timeframe, VELA file size) do not apply here.

Labels: **YOU** = your rule. **SOURCE** = in your documents. **ASSUMED** = a value the study needed. **PROPOSED** = my engineering suggestion. **DECIDE** = the EA cannot trade without your answer.

MT5 facts marked with a letter link to the documentation at the end. How closely I read each page is stated there. I did not test any of it on a terminal.

## 1. Inputs and defaults

| Input | Default | Label |
|---|---|---|
| Setup / entry timeframe | M15 / M1. Allowed: M15, M30, H1 with M1 to M5; H4 with M15 or M30 | YOU |
| Trend filter timeframe | H4; D1 for H4 setups | SOURCE; D1 is DECIDE |
| Swing length setup / entry | 3 / 2 | SOURCE |
| Important levels | 20- and 50-candle swings, previous day, week, month, 52 weeks | SOURCE |
| Significant candle: body × ATR(14) / share of range | 1.0 / 65% | ASSUMED |
| Closes in a row beyond the level | 3 | ASSUMED |
| Clear break of leg 1 | 15% | YOU (15 to 25%) |
| Pullback that ends leg 1 | 75% | YOU |
| Deep pullback, condition 2 | above 70% | YOU |
| Entry preference | Block first, else imbalance end, midpoint if narrow | YOU |
| Narrow imbalance | up to 0.5 × ATR(14) | ASSUMED |
| No entry against untouched equal lows (highs) | on; distance has no preset | YOU for the rule; the distance is DECIDE |
| Equal lows (highs): tolerance / lookback | 0.10 × ATR(14) / 500 setup candles | SOURCE |
| Liquidity used as targets | equal highs and lows, session highs, lows and **opens**, daily highs and lows, swings | YOU |
| Stop buffer | none preset; Forex 0.5 to 3 pips, gold 1, 5 or 10 pips | YOU for the range; the size is DECIDE |
| Pip size per symbol | Forex 0.0001, JPY pairs 0.01, gold 0.10 | Gold is DECIDE |
| First target, share closed | 3R; no preset share | 3R SOURCE; share is DECIDE (study: half) |
| Final target | nearest untouched opposite level from 10R to 20R | SOURCE |
| Lifetimes | grab 500 setup candles, zone 300, entry scan 1,200 entry candles, entry grab 200 | SOURCE |
| Order lifetime | no preset | DECIDE (study: 24 hours) |
| Risk per trade; limits per day, pair, currency | no preset; the EA refuses to start without them | DECIDE |
| **Session windows** | list of name, time zone, start, end, days, on/off, applies to *confirmation*, *entry signal* or *order*. All **off** | DECIDE |
| Server time zone | must be entered and is checked, see section 7 | PROPOSED |
| Mode | *Signals only* by default. Trading needs a second, separate switch | PROPOSED |

## 2. State machine

One record per setup, with a fixed identity: symbol, direction, setup timeframe, time of the grab candle, time of the leg 1 low.

| State | Leaves when | Next state |
|---|---|---|
| WAIT_GRAB | Level taken (S3) | GRABBED |
| GRABBED | Swing low and leg 1 high known | LEG1 |
| | 500 setup candles pass | CLOSED: expired |
| LEG1 | Higher low known, pullback measured | LEG2 |
| | Price below the leg 1 low | GRABBED: the search continues |
| LEG2 | Clear break, structure, momentum, filter, entry source found | CONFIRMED |
| | Any of them fails when leg 2 is known | CLOSED: with the reason |
| CONFIRMED | No usable zone left (used up, invalid) | CLOSED: with the reason |
| | At least one zone left and not touched | ZONE_LIVE |
| ZONE_LIVE | First return | SCANNING |
| | Far edge broken, protected low broken, 300 candles | CLOSED: with the reason |
| SCANNING | Entry timeframe confirms | SIGNAL |
| | Structural level broken; 1,200 candles | CLOSED: with the reason |
| SIGNAL | Stop, target and size are valid | ORDER_SENT |
| | Any check fails | CLOSED: with the reason |
| ORDER_SENT | Server accepts | PENDING |
| | Server refuses | CLOSED or one retry, section 6 |
| | No clear answer | UNKNOWN |
| UNKNOWN | Order or deal found by comment and magic number | PENDING or OPEN |
| | Proven absent | CLOSED: never sent again blindly |
| PENDING | Filled, fully or partly | OPEN |
| | Lifetime over, structural level broken, or window closed (if you choose that) | CLOSED: cancelled |
| OPEN | 3R reached | RUNNER, or CLOSED if you choose to close all |
| | Stop | CLOSED |
| RUNNER | Final target or stop | CLOSED |

Block and imbalance zones form while the legs form. Their *left* and *used up* flags are therefore kept from the first candle on, not from CONFIRMED on. This is the rule that a late confirmation cannot revive a zone.

### Which setup, which entry

Validity and entry source are two separate checks, made once, when leg 2 is known.

| Step | Check | Result |
|---|---|---|
| 1 | Low (high) taken, clear break by leg 2, momentum, trend filter; one leg closed beyond the old high (low) or broke structure | If not: no setup |
| 2 | Leg 1 has an imbalance | Source is leg 1, never leg 2 |
| 3 | Leg 1 has no imbalance, **and** pullback above 70% **or** only leg 2 broke the old high (low) | Source is leg 2 |
| 4 | Leg 1 has no imbalance, neither of the two holds | Source is leg 1 if it has a strong candle; otherwise no setup |
| 5 | Pullback of 75% or more | Leg 1 zones end. Without step 3: no setup |
| 6 | Inside the source leg | Unused block first; else end of the imbalance; else its midpoint when it is narrow. Never its beginning |

Decisions use closed candles only. If several candles close together, the order is: trend filter, setup, entry timeframe, oldest candle first.

## 3. Order types

| Option | Good | Bad | Status |
|---|---|---|---|
| Limit order at the zone price | Exact entry and risk. This is what was measured | May never fill | Used in the study. DECIDE |
| Market order at the signal | Always in | Entry can be far from the zone; the risk in pips changes. Not measured | DECIDE |
| Limit, with its price already passed | – | The broker refuses it, or it fills at once | PROPOSED: skip and log. The study filled it at the better price if the stop had not traded |

The stop loss is sent **with** the order, never afterwards.

## 4. Prices, bid and ask

| Point | Consequence |
|---|---|
| MT5 candles come from bid or last prices [a]. The study built its candles from the middle of bid and ask | Swing points, gaps and breaks can differ by part of the spread. Signals will not match one for one |
| A buy fills at ask | The bid has to go below the zone edge by one spread before a long is filled |
| A sell is stopped at ask | See "What spread does to the buffer" below |
| Targets | A long exits at bid, a short at ask |

### What spread does to the buffer

The buffer is **your** number and is never changed by the EA. What changes is how much of it is left before the broker closes the trade.

| | Long | Short |
|---|---|---|
| Structural level, read on the bid chart | 1.10000 (low) | 1.10000 (high) |
| Your buffer | 1.0 pip | 1.0 pip |
| Stop sent to the broker | 1.09990 | 1.10010 |
| Price that triggers it [g] | **bid** at 1.09990 | **ask** at 1.10010 |
| Spread at that moment | 0.8 pip | 0.8 pip |
| Chart price (bid) at that moment | 1.09990 | 1.10002 |
| **Buffer really left on the chart** | **1.0 pip** | **0.2 pip** |

For a short: buffer left = your buffer − spread. If the spread is larger than the buffer, the stop is hit although the chart never reached the old high.

| Buffer left for a short | Spread 0.2 | 0.4 | 0.8 | 1.5 | 3.0 |
|---|---|---|---|---|---|
| Buffer 0.5 pip | 0.3 | 0.1 | −0.3 | −1.0 | −2.5 |
| 1 pip | 0.8 | 0.6 | 0.2 | −0.5 | −2.0 |
| 2 pips | 1.8 | 1.6 | 1.2 | 0.5 | −1.0 |
| 3 pips | 2.8 | 2.6 | 2.2 | 1.5 | 0.0 |

A long has the mirror effect at the **entry**: a buy limit fills at ask, so the chart must go one spread below the zone edge first.

Two ways to handle it, both DECIDE:
- **Leave the stop exactly at structure + buffer.** Simple; shorts have less room than longs.
- **Add the spread for shorts as its own, visible line in the log.** Your buffer stays the same number; the stop distance and risk grow.

The study did the first. Its candles are midpoints, so there **both** directions lose half a spread. An EA on bid candles will therefore stop shorts a little more often and longs a little less often than the study.

A last check before the order: untouched equal lows (long) or equal highs (short) within the set distance beyond the stop mean **no order**. Log the price of the pool as the reason.

### Formulas

| Value | Long | Short |
|---|---|---|
| Structural level | Far edge of the entry zone; protected low for a leg-2 entry; the scalp rule O5 | Mirror |
| Stop | level − buffer × pip, rounded **down** to a tick | level + buffer × pip, rounded **up** |
| Risk | entry − stop | stop − entry |
| First target | entry + 3 × risk | entry − 3 × risk |
| Final target | Nearest untouched level with 10 ≤ distance ÷ risk ≤ 20. Both limits count | Mirror |

Compare distances with a small tolerance (the study used 0.000001R). Without it, an exact 10R can be read as 9.9999R. This happened twice in the study.

Real worked examples: charts R15A (long) and R15B (short), and R14 for gold.

**Precision.** `point` is the last digit, `tick size` is the smallest price step [a], `pip` is a trading habit. They are three numbers:

| Symbol type | Digits | Point | One pip |
|---|---|---|---|
| EURUSD type | 5 | 0.00001 | 10 points |
| USDJPY type | 3 | 0.001 | 10 points |
| Gold, 2 digits | 2 | 0.01 | $0.10 = 10 points |
| Gold, 3 digits | 3 | 0.001 | $0.10 = 100 points |

The EA must never derive gold's pip from its digits. Every price is rounded to the tick size: long stops down, short stops up.

## 5. Broker limits, size and risk

Read at start and again before every order: stop level and freeze level in points [a], tick size, volume minimum, maximum, step and limit [a], filling and expiry modes [a], account type, session state of the symbol.

| Check | If it fails |
|---|---|
| Entry to market, entry to stop, entry to target against the stop level | Skip the setup and log it. **Never** move the stop to please the broker without your rule |
| Price inside the freeze level | Do not change the order; wait and log |
| Order expiry not offered by the broker | The EA cancels by itself. If the terminal is off, the order stays: PROPOSED to require server expiry |

**Size.** Risk money = your percentage × the chosen base (balance or equity: DECIDE).
Loss of one lot = result of `OrderCalcProfit` from entry to stop [c], plus commission and a slippage allowance.
Lots = risk money ÷ loss of one lot, **rounded down** to the volume step.

- Below the minimum lot: skip. Never round up.
- Closing half needs two parts that are each at least the minimum lot. If not possible: DECIDE between closing all at 3R and holding all.
- `OrderCalcMargin` ignores other open orders and positions [d], so free margin must also be checked for all of them together.
- An unusually wide stop is reported, not refused (YOU). Size simply becomes smaller.
- Netting accounts merge trades on one symbol. PROPOSED: hedging account, or one trade per symbol.

## 6. Execution, errors and recovery

| Answer from the server [b] | Action (PROPOSED) |
|---|---|
| Done / placed | Store ticket, price, volume |
| Done partly | Manage the real filled volume; recompute risk |
| Requote, price changed or off | New check of all rules, then at most 3 tries |
| Invalid stops, volume, price | No retry. Log every broker value used |
| No money, trading disabled, market closed | No retry. Alert |
| Timeout or lost connection | State UNKNOWN. Look for the order first; send again only if it is proven absent |

- The arrival order of trade events is not guaranteed [e]. The EA must read the real state of orders and positions, not count events.
- Every order carries a magic number and the setup identity. Before sending, the EA checks that no order, position or deal has that identity. This prevents double entries after a restart.
- After a start or a reconnection: load history, rebuild every state from candles, match against real orders. A real order without a setup is reported and not touched.
- A signal that happened while the EA was off is logged as missed, not traded late (PROPOSED).
- Missing candles: wait and reload. If the history has a hole inside a live setup, close that setup with a reason.
- Emergency stop: one switch that blocks new orders. Whether it also closes open trades: DECIDE.

### Changing and cancelling orders

| Event | Action | Label |
|---|---|---|
| Structural level broken before the fill | Cancel | SOURCE |
| Order lifetime over | Cancel; the zone stays used | YOU for "used"; lifetime is DECIDE |
| Second signal of the same setup | Ignore | YOU |
| New signal while a trade is open on the symbol | Study: skipped (18 of 616 orders, 38 of 1,239) | DECIDE |
| 3R reached | Close the chosen share, then check the volume left | DECIDE |
| Move the stop to break-even or trail it | Not in your rules. The EA must **not** do it | DECIDE if wanted |
| Open trade before the weekend | Study: held. Three trades jumped far over the stop, up to −5.9R | DECIDE |
| Partly filled order | Stop and targets for the filled part; rest stays or is cancelled | DECIDE |
| Order change refused | Read the real order again, log, one more try. The old stop stays valid | PROPOSED |

**Financing.** Read the symbol's swap values and the triple-swap day at start. Log them with every trade held overnight. The study did not include them.

### Several symbols and timeframes

- One independent state record per symbol, direction and setup timeframe. No shared variables.
- The chart's own ticks are not enough for other symbols. Use a timer and check every symbol for new closed candles (PROPOSED).
- Load all history first. A symbol whose data is not complete stays off and says so.
- A setup candle is processed only after its last entry-timeframe candle has arrived. The trend filter uses the last **closed** higher candle only.
- Process several events of the same moment in a fixed order, so that two runs give the same result.
- Limits that belong to the account, not to one symbol: total open risk, risk per currency (EURUSD and GBPUSD are partly the same bet), number of trades. All DECIDE.
- One symbol on two setup timeframes can give opposite trades. DECIDE: allow both, first one only, or higher timeframe only.

## 7. Time, sessions and daylight saving

- Candle times in MT5 are **server time**. Server midnight defines daily and H4 candles, and so the previous-day levels and the trend filter. In this study a day started at 00:00 UTC.
- In the Strategy Tester, `TimeGMT()` equals the simulated server time [f]. A session filter built on it would work live and be wrong in the tester. The server zone must be an input.
- PROPOSED check: Forex opens on Sunday at 17:00 New York. The EA compares that with the first candle of each week and stops with an error if the entered server zone does not fit. The same check passed on this study's data.
- Session windows are stored in local time with their own zone, for example 08:00 to 17:00 in London. Start is included, end is excluded. They are converted for each date.
- The USA and Europe change clocks on different dates. For two to three weeks in March and one week in autumn the London–New York overlap is five hours, not four.
- Conventional session hours are not your trading windows until you say so. See `10_SESSIONS_AND_TIMING.md`.

## 8. Log

One line per state change: server time, UTC, session, symbol, setup identity, old and new state, rule number, the numbers compared (for example pullback 72.4% against 75%), bid, ask, spread.
One line per order: request, answer code, ticket, wanted and real price, slippage, time taken.
A refused setup is logged as carefully as a trade. Otherwise nobody can prove why the EA did nothing.

## 9. Tests before any real order

Tests 1, 2, 6 and 7 are unit tests. 3, 4, 5 and 8 are integration tests. 9 is the broker demo and 10 the forward validation. A step starts only when the one before has passed.

| # | Test | Passes when |
|---|---|---|
| 1 | All drawn cases from `research/tests.py`, long and short | Same zone, entry, stop and targets as the research copy |
| 2 | The same 24 deliberate mistakes | Every one is caught |
| 3 | Identical real candles through EA and research copy | Every difference explained |
| 4 | Restart in each state of section 2 | Same state, no second order |
| 5 | Fake server: each answer in section 6, partial fill, timeout after acceptance | No double order, no order without a stop |
| 6 | Size: 5- and 3-digit pairs, gold with 2 and 3 digits, several account currencies | Loss at the stop is never above the chosen risk plus costs |
| 7 | Time: both clock-change periods, year end, week open | Correct window for every candle |
| 8 | Strategy Tester with real ticks of your broker | Agrees with test 3; differences from spread explained |
| 9 | Broker demo: order placement, changes, expiry, restart, weekend, swap | No order without a stop, no double order; every answer code logged |
| 10 | Forward validation on demo, rules frozen | Length, number of trades and pass limits are written down **before** it starts. To see an advantage of 0.20R, about 750 trades are needed; for 0.10R about 3,000 |

**No test in this list has been run.** They need an EA, which does not exist.

## Sources

[a] [MQL5: symbol properties](https://www.mql5.com/en/docs/constants/environment_state/marketinfoconstants) ·
[b] [MQL5: trade server return codes](https://www.mql5.com/en/docs/constants/errorswarnings/enum_trade_return_codes) ·
[c] [MQL5: OrderCalcProfit](https://www.mql5.com/en/docs/trading/ordercalcprofit) ·
[d] [MQL5: OrderCalcMargin](https://www.mql5.com/en/docs/trading/ordercalcmargin) ·
[e] [MQL5: OnTradeTransaction](https://www.mql5.com/en/docs/event_handlers/ontradetransaction) ·
[f] [MQL5: TimeGMT](https://www.mql5.com/en/docs/dateandtime/timegmt) ·
[g] [MetaTrader 5 help: order types](https://www.metatrader5.com/en/mobile-trading/iphone/help/trade/general_concept/order_types)

For [b], [c], [d], [f] and [g] I read search extracts, not the full pages. For exchange-traded symbols stops can trigger on the last price instead [g]; this does not concern Forex or gold CFDs.
