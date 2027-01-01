# Source and baseline

## Canonical script

| Item | Value |
|---|---|
| Repository | https://github.com/Flux-web3/Flux-Stretagy (public) |
| File | [`pine/liquidity_structure_engine.pine`](../../../pine/liquidity_structure_engine.pine), Pine v6 indicator, 3,978 lines |
| Baseline commit | `601bf8b7d3ab4d77d9170304b549f571bd6de7a4` (`main`) |
| Last commit that touched the script | `9bd8bf5`, 7 December 2026 |
| SHA-256 | `3b0efa9b5e01d4149671d35d28b1d9522b15e48cc2039866685839aade9ac867` |
| Changed by this research? | **No.** Line numbers in this archive refer to this version |

Check it with `sha256sum pine/liquidity_structure_engine.pine`.

**It is an indicator, not a trading system.** It draws structure, liquidity and zones, and is meant to publish an entry plan (entry, stop, 3R mark, final target). It sends no order and manages no trade.

## Related repository documents

[Architecture](../../ARCHITECTURE.md) · [Decision records ADR-001 to ADR-041](../../DECISIONS.md) · [Product specification](../../PRODUCT_SPEC.md) · [Test plan](../../TEST_PLAN.md)

Most used: ADR-004, 005, 017 (breaker), 021 (which levels may start a setup), 022 (equal levels), 023 (higher timeframes), 026 (when a plan is issued), 033, 035 (countertrend scalp), 036 (3R mark and 10R–20R target), 037, 039, 041 (block life).

## Where things are in the script

| Topic | Lines |
|---|---|
| Pip size | 106–109 |
| Pivots, 3 candles each side | 84, 874–875 |
| Structure, BOS and CHoCH | 874–1019 (leg-2 break: 989–992) |
| Higher-timeframe bias | 210–310, 328–410, 1203, 2004–2009 |
| Momentum | 794–815 |
| Entry-block finder | 840–871 |
| Liquidity store, 150 records | 655–683, 1132 |
| 20- and 50-candle swings | 1119, 1121, 1331–1334 |
| Equal highs and lows, average price | 1133–1138, 2227–2261 (average: 2246) |
| Level kinds | 2482–2654 |
| Taking a level, anchors | 2664–2773 (anchors: 2696–2726) |
| Strong-candle settings | 1163–1164 |
| Timeframe settings | 1166–1172, 1254–1259 |
| 10R and 20R limits | 1199–1200 |
| Entry scanner | 1580–1999 (`na` defect: **1623**) |
| Entry zone, stop, 8-pip and ATR caps | 1900–1933 |
| Target choice | 1934–1960, 1964 |
| Setup rules | 3336–3425 |
| BOS requirement, option A and B | 3467–3507 |
| Trend filter | 3511–3526 |
| Block history check (early-consumption defect) | 3558–3575, short 3675 |
| Block lifecycle | 3762–3833 |
| Breaker | 2931–2979 |

## Pull requests

| PR | State on 31 Dec 2026 | Content |
|---|---|---|
| #1, #2, #3, #5, #6 | Merged 28 Nov 2026 | Lower-timeframe gaps, label fix, validation without premium, trend regime, risk plans |
| #7 | Merged 3 Dec 2026 | Three timeframe slots |
| #8 | Merged 7 Dec 2026 | Pine v6 cross-runtime fixes |
| #4, #11 | Closed, not merged | – |
| #9 | **Open** (`d1a836f`) | Hardens lower-timeframe timestamps |
| #10 | **Open draft** (`d88ba7b`) | Compiler recovery. Reports TradingView error **CE10117** and documents the `na` defect as ADR-043 |

This research merged, changed and commented on none of them.

## TradingView compile status: UNVERIFIED

- TradingView's documented limit is 100,256 compiled tokens per script.
- PR #10 reports CE10117 with 134,860 tokens, later 127,953. This archive did not check those numbers.
- All runs in this archive used **PineTS 0.13.1**, an offline Pine runtime. That is not a TradingView compile.
- File sizes in the README of the repository: TradingView file 318,279 characters, Vela file 185,526 (Vela limit 200,000).
