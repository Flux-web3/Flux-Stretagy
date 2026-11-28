# Product Requirements

## Product
A Pine Script v6 overlay indicator for multi-market, multi-timeframe analysis. It connects structure, double-legged moves, first-leg momentum zones, block origins, liquidity sweeps and lower-timeframe context. It does not execute trades.

## Functional requirements

### Market structure
- Internal and swing structure; configurable pivot length, default 3.
- HH, HL, LH, LL, BOS and CHoCH.
- Wick BOS and candle-close BOS are distinct events and labels.
- Confirmed and developing events are visually distinguishable.

### Double-legged moves
- Detect bullish and bearish two-leg sequences.
- Either leg may break established structure.
- Measure retracement of the first leg only.
- Scan the first leg for FVGs, imbalances, displacement and configurable momentum zones.
- Project first-leg momentum zones onto user-selected lower timeframes as candidate entry context.

### Breaker blocks — owner definition
A breaker block is the origin zone of a move that actually breaks market structure. It is not qualified merely because it is the last opposing candle.
- Qualify only after the originating move achieves a structural break.
- Track source move, broken structure, block bounds and direction.
- Origin selection is configurable: full swing-origin candle range, last opposing candle, both, or automatic.
- Automatic is the default: use the full swing-origin candle range when it is within the configured maximum width; otherwise use the last opposing candle within the bounded impulse search.
- The width threshold is user-configurable in percent or ticks. Last-opposing-candle selection is direction-aware and searches back from the qualifying break.
- Swing or internal structure breaks can qualify the origin; the origin anchor remains the latest confirmed swing pivot candle.
- Track subsequent break of the relevant block boundary.
- Lifecycle windows are configurable: expiry of an unbroken origin, expiry while waiting for the opposite-side retest, and expiry after retest without resolution.
- Optional full-boundary reclaim invalidation ends the setup when price traverses back through the far side of the block; invalidation is distinct from expiry and from a failed-retest reversal.
- Detect opposite-side mitigation/retest as a potential continuation in the opposite direction.
- A retest without BOS remains a valid, separately labelled event.

### Failed breaker reversal
After a breaker boundary is broken and price returns to mitigate it:
- Monitor whether a qualifying BOS occurs in the new direction.
- If not, identify the newly formed opposing swing/extreme.
- If price takes that extreme, flag potential reversal/continuation in the original breaker direction.
- Keep this separate from ordinary breaker retest and define timeout/invalidation rules.

### Mitigation blocks — owner definition
A mitigation block is the origin block of a move that causes price to mitigate another block. Record the source block, target block and causal relationship. A last-opposing-candle heuristic alone is insufficient.

### Additional blocks
Optional, independently toggleable conventional order blocks, rejection blocks, reclaimed blocks and FVG-associated blocks. Each has a documented qualification rule and its own lifecycle.

### Block lifecycle
Display zones before retest. Track detected, qualified, active, broken, awaiting opposite-side retest, retested, resolved, expired and invalidated states. Broken blocks remain tracked while a valid retest opportunity exists.

### Liquidity
Support current/prior daily levels, weekly/monthly levels, Asian/London/New York sessions, opens, overlaps, custom sessions, equal highs/lows and custom references. Distinguish wick sweep/reclaim, wick break/hold, close breakout and sweep followed by displacement/BOS.

### Persistent actionable sweep zones
A sweep consumes the reference liquidity level but creates a separate actionable sweep zone. Do not delete that zone merely because the reference was swept. Keep recent sweep zones visible until their configured tradeability lifecycle ends. Track sweep time, extreme, bounds, direction, related structure/block, mitigation, resolution, invalidation and expiry.

### Prior highs/lows
Track previous daily highs and lows independently. Taking PDH does not remove PDL. Once taken, remove the reference from untouched-liquidity display while retaining its actionable sweep zone as required.

### Multi-timeframe
User selects one or more timeframes. Each timeframe has independent controls for structure, double legs, momentum zones, blocks and liquidity. Calculate from the selected timeframe's own data; distinguish confirmed and developing HTF events.

### Confluence
Transparent configurable component weights and score breakdown. Distinguish developing, potential and confirmed setups. A score is not a guarantee.

### Annotation controls and preservation
Every annotation family has independent toggles. Where supported, edit text, colour, size, style, width, extension, placement and transparency. Automatic cleanup must not delete preserved annotations.
Platform constraint: Pine Script has no per-object mouse-click callback and cannot convert a script drawing into a native user-owned drawing on click. Provide the closest honest preservation workflow (stable IDs and user-controlled keep list or native TradingView recreation); do not promise literal click-to-clone.

### Sessions and alerts
Standard timezone-aware sessions enabled by default, custom sessions supported, with a reset-to-default checkbox. Provide individually configurable alerts for structure, sweeps, zone interactions, block qualification/break/retest, failed breaker reversal, mitigation, invalidation and score thresholds.

## Non-functional requirements
- Pine Script v6; no live execution.
- Confirmed historical events must not repaint; no future leakage.
- Developing events explicitly provisional.
- Bounded arrays/drawings and efficient MTF requests.
- Deterministic lifecycle transitions, test scenarios and readable modular code.

## Defaults
All markets; internal and swing; wick and close BOS separately; pivot length 3; active/valid-only display except recent actionable sweep zones; FVG 50% mitigation; standard automatic sessions with reset; user-selected MTF; confluence enabled.

## Acceptance
A feature is complete only with a qualification rule, lifecycle/invalidation rule, confirmation policy, deterministic test scenario, toggle/style control, alert where relevant, object-budget behaviour and documented platform limitations.

## Implementation status (2026-11-28)
- Implemented in the Pine scaffold: confirmed swing/internal pivots, swing/internal wick and close break events, swing and internal HH/HL/LH/LL classification, independent swing/internal CHoCH classification, and a basic confirmed double-leg sequence detector.
- The double-leg detector requires alternating confirmed swing pivots, recognizes bullish low-high-higher-low-higher-high and bearish inverse sequences, and associates an internal or swing structure break occurring inside either directional leg (first pivot to second pivot, or third pivot to fourth pivot); a break confined to the intervening retracement does not qualify.
- First-leg retracement is calculated at the third pivot; the default reference is 50% and configurable.
- Implemented in the current scaffold: configurable breaker-origin selection (automatic full-range-first with wide-range fallback, full-only, last-opposing-only, or both), swing/internal break qualification, bounded block storage, wick/close boundary-break selection, opposite-side retest tracking, post-break extreme tracking, continuation-BOS and failed-retest reversal alerts, configurable origin/retest/post-retest expiry windows, and optional far-boundary reclaim invalidation.
- Not implemented yet: first-leg imbalance/displacement classification beyond FVG detection, MTF projection, causal mitigation-block relationships, liquidity lifecycle, confluence, preservation workflow and full annotation controls.
- The script has not been compiled or replay-tested in TradingView. Static code review is not a substitute for platform validation.

- First-leg FVG detection is now implemented for bullish and bearish three-candle gaps. Candidate zones are drawn only when not already 50%-mitigated within the configured validation window; active zones are removed and an alert is emitted when the midpoint is reached. Scan length, validation age and active-zone cap are bounded inputs.

- Internal pivots now receive independent HH/HL/LH/LL labels, and internal BOS/CHoCH uses its own directional state. Structure detection and alerts continue when the corresponding visual family is hidden; display toggles only control rendering.

- Display-only controls for swing/internal structure, double-leg labels and first-leg FVG boxes do not disable the underlying detection or applicable alerts.

- First-leg FVG creation and 50% mitigation have separate alert conditions.
- Breaker origins now support four user-selectable modes. The default automatic mode keeps the full swing-origin candle range when within the configured width threshold and falls back to the last opposing candle when too wide. Both mode tracks both candidate ranges independently.
- Breaker lifecycle now has separate configurable chart-bar expiry windows for unbroken origins, broken blocks awaiting retest, and retested setups awaiting resolution. Optional full-boundary reclaim invalidation has its own event and alert. Terminal states stop extending and are not processed again.

- The current scaffold emits pivot, BOS/CHoCH, double-leg and FVG lifecycle events only on confirmed chart bars. A developing/provisional visual layer is still pending; current output should not be described as showing developing signals.
- Separate swing and internal CHoCH alert conditions are available in addition to wick/close break alerts.

- Double-leg qualification accepts either internal or swing BOS events, provided the event occurs inside the first or second directional leg.
