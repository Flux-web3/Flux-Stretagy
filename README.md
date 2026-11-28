# Liquidity & Market Structure Engine

TradingView indicator project built in Pine Script v6.

**Repository:** https://github.com/Flux-web3/Flux-Stretagy  
**Status:** Early implementation scaffold; not TradingView-verified  
**Scope:** Multi-market, multi-timeframe market structure, liquidity, momentum zones, breaker/mitigation blocks, retests and configurable annotations.

## Product objective

Build a configurable TradingView indicator that connects structural events, the origins of price moves, first-leg momentum zones, liquidity events and lower-timeframe opportunities. It is an analytical indicator, not an execution system and not a guarantee of profitable trades.

## Core product rules

1. Both internal and swing structure are supported. Pivot sensitivity is configurable and defaults to 3.
2. BOS is detected using both wick penetration and candle-close confirmation, with distinct labels.
3. Double-legged moves are analysed in either direction. **Either leg may break established structure. Only the first leg's retracement is measured.** First-leg FVGs, imbalances and displacement/momentum zones are candidate lower-timeframe entry areas.
4. Higher-timeframe context is calculated on user-selected timeframes and projected onto the chart. Each timeframe has independent visibility controls.
5. The user's breaker-block definition is authoritative: a breaker is the origin zone of a move that actually breaks structure. Its subsequent boundary break and opposite-side mitigation/retest are tracked as a potential continuation in the opposite direction.
6. If price returns to mitigate a broken breaker but fails to break structure in the new direction, then takes the newly created opposing extreme, flag a potential reversal/continuation in the original breaker direction.
7. A mitigation block is the origin block of a move that causes price to mitigate another block. The relationship between the source block and target block must be recorded; a generic last-opposing-candle heuristic alone is insufficient.
8. Other block types (including conventional order, rejection, reclaimed and FVG-associated blocks) may be displayed as separately classified optional modules.
9. Blocks are displayed when detected/qualified, before retest. Broken/invalidated blocks remain tracked so opposite-side mitigation can be detected.
10. Liquidity grabs include configurable session opens/overlaps, daily/weekly/monthly highs and lows, prior-day levels and user-defined reference levels.
11. Recently swept liquidity-grab zones remain visible while still tradeable. A sweep does not itself cause immediate deletion. Each zone has an explicit lifecycle and configurable expiry/invalidation/exhaustion rules.
12. Previous daily highs/lows remain annotated while untouched; taken levels leave the active-liquidity display, subject to user settings.
13. Default display is active/valid indications only. Recent actionable liquidity zones are an explicit exception and persist until no longer tradeable.
14. All annotation families have independent visibility and style controls. Text, colours, line/box style, width, size, labels and extension behaviour are configurable where supported.
15. Users can preserve an annotation by cloning it into a permanent chart drawing. Pine Script cannot receive a click event on an individual script-drawn object or create an independently managed native drawing from that click. The implementation must provide the closest honest workflow (for example, stable annotation IDs plus a user-controlled preservation list/inputs) and document the TradingView limitation. Automatic cleanup must never remove preserved annotations.
16. Confluence scoring is transparent, configurable and decomposable into its contributing conditions. A score is not an entry guarantee.
17. Non-repainting behaviour is a design requirement for confirmed signals. Developing/unconfirmed structures must be visually distinguished. No future data may be used to backfill historical signals.

## Current implementation

Committed in the Pine scaffold: confirmed swing/internal pivots; swing and internal HH/HL/LH/LL labels; independent swing/internal BOS/CHoCH classification; separate swing/internal wick and close break flags, with detection independent of visual toggles; basic bullish/bearish double-leg detection from alternating confirmed swing pivots; either-leg internal-or-swing BOS association within the two directional leg intervals, excluding the intervening pullback; and configurable first-leg retracement (default 50%). The first-leg scan also detects bullish/bearish three-candle FVGs, filters gaps already mitigated to 50% within its validation window, and retains active zones until midpoint mitigation, with separate FVG creation and 50% mitigation alerts.

Implemented in the current scaffold: breaker-origin selection with automatic full-range-first behaviour and last-opposing-candle fallback for an oversized origin range; user-selectable full-only, last-opposing-only and both modes; percent/tick width threshold; swing/internal break qualification; bounded block storage; boundary-break and opposite-side retest tracking; post-break extreme monitoring; continuation-BOS and failed-retest reversal alerts; separate configurable chart-bar expiry windows for unbroken origins, retest waits and post-retest setups; optional far-boundary reclaim invalidation. Expiry and invalidation are terminal states and stop further lifecycle processing.

Not yet implemented: broader imbalance/displacement classification beyond FVGs, MTF projection, causal source-target mitigation-block relationships, liquidity lifecycle, confluence, preservation workflow and full annotation controls.

**Signal policy:** Current pivot, BOS/CHoCH, double-leg and FVG lifecycle events are gated on confirmed chart bars. A separate developing/provisional signal layer is not implemented yet.

**Validation status:** The Pine source has been committed and statically reviewed, but has not been compiled or replay-tested in TradingView. The scaffold is not release-ready.

## Architecture

- Structure engine: pivots, HH/HL/LH/LL, internal/swing BOS and CHoCH.
- Double-leg engine: leg sequencing, first-leg momentum zones and first-leg retracement.
- Block engine: breaker, mitigation, order, rejection, reclaimed and FVG-associated block lifecycles and relationships.
- Liquidity engine: sessions, overlaps, reference highs/lows, sweeps and actionable sweep-zone lifecycle.
- MTF engine: user-selected timeframe requests and projection.
- Entry-context engine: lower-timeframe interaction with higher-timeframe momentum zones.
- Confluence engine: configurable component weights and transparent score output.
- Annotation manager: independent styles, object budgets, active-zone cleanup and preservation workflow.
- Alert engine: user-selectable event alerts.

## Defaults

- Markets: all TradingView-supported markets (symbol/session semantics must be configurable).
- Structure: internal and swing.
- BOS: wick and close, separately labelled.
- Pivot length: 3 (configurable).
- Historical display: active/valid only.
- FVG mitigation: 50% penetration.
- Breaker origin: automatic (recommended) — full swing-pivot candle range unless wider than the configured maximum, then last opposing candle.
- Breaker maximum origin width: 0.35% of the originating candle close by default; user can switch to ticks and adjust the threshold.
- Sessions: standard defaults with automatic timezone-aware behaviour; custom sessions supported; one-click reset-to-default control.
- MTF: user selects one or more timeframes.
- Confluence scoring: enabled.

## Important platform constraints

Pine Script drawings are script-managed and subject to TradingView object/runtime limits. Pine Script does not expose per-object mouse-click callbacks. True click-to-clone into a native, independently managed TradingView drawing is therefore not directly implementable in Pine Script; a documented preservation workflow must be used instead. Historical lower-timeframe/intrabar data is also bounded by TradingView plan and platform limits.

## Development sequence

1. Requirements and architecture contract.
2. Structure engine and deterministic test scenarios.
3. Double-leg and first-leg momentum engine.
4. Breaker/mitigation block relationship and lifecycle engine.
5. Liquidity and persistent tradeable sweep zones.
6. Multi-timeframe projection.
7. Lower-timeframe context and confluence.
8. Annotation controls, preservation workflow, alerts and object-budget management.
9. Integration, replay/repaint audit and release validation.

## Repository status

This repository was supplied by the project owner and was initially empty when development began. The specification and first implementation stages are now committed. Feature status is recorded above; TradingView compilation and replay validation are still outstanding.
