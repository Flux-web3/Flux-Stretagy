# Technical Architecture

## Principles
1. Event-driven state: detections create typed events/entities; rendering consumes state.
2. Shared identity: structure, legs, blocks and liquidity retain stable IDs and explicit relationships.
3. Confirmed and developing states are distinct.
4. Lifecycle-first zone management.
5. Visual toggles do not alter detection state.
6. Bounded arrays and drawing objects with deterministic cleanup.
7. No silent repaint; document pivot and HTF confirmation delay.

## Components
- Structure engine: internal/swing pivots, HH/HL/LH/LL, BOS and CHoCH; wick and close events independently.
- Leg engine: bullish/bearish two-leg sequences; either leg may break structure; first-leg retracement only.
- Momentum engine: first-leg FVG, imbalance, displacement and configurable momentum zones.
- Block engine: owner-defined breaker and mitigation blocks plus optional conventional block families. Breaker origin selection supports automatic full-range-first with wide-range fallback, full-only, last-opposing-only and both; qualifying structure breaks may be swing or internal.
- Liquidity engine: daily/weekly/monthly and session references; sweep events and persistent actionable sweep zones.
- MTF engine: user-selected timeframe requests and projections.
- Entry-context engine: lower-timeframe interaction with first-leg momentum zones and associated liquidity/structure.
- Confluence engine: transparent weighted conditions and score components.
- Annotation manager: independent styles, stable logical IDs, preservation workflow, object caps and cleanup.
- Alert engine: alert events tied to state transitions.

## Logical entities
StructurePoint: timeframe, side, price, pivot time, classification, confirmation.
StructureEvent: ID, BOS/CHoCH, direction, wick/close mode, broken level, time, confirmation.
Leg: ID, direction, first-leg start/end, second-leg pivots, first-leg retracement, BOS references.
MomentumZone: ID, parent leg, type, bounds, source timeframe, mitigation state.
Block: ID, type, direction, bounds, origin, qualification event, source/target block IDs, lifecycle.
LiquidityLevel: ID, source, timeframe/session/date, price, active/taken state.
SweepZone: ID, source level, sweep time/extreme, bounds, direction, related structure/block, lifecycle and resolution.
Annotation: logical ID, entity ID, type, text/style, automatic/preserved state.

## Lifecycles
Block: Detected -> Qualified -> Active -> Boundary Broken -> Awaiting Opposite Retest -> Retested -> Resolved / Expired / Invalidated. Active, retest-wait and post-retest states have separate configurable bar limits. Far-boundary reclaim invalidation is distinct from expiry.
A retest without BOS is an independent valid event. After retest, if no BOS in the new direction and the new opposing extreme is breached, flag potential original-direction continuation.

Liquidity reference: Active -> Swept/Consumed. The sweep creates a separate zone: Actionable -> Mitigated/Resolved/Invalidated/Expired. Consuming the reference must not delete the zone.

Momentum zone: Detected -> Active -> 50%-Mitigated -> Resolved/Invalidated/Expired. Preserve parent-leg linkage.

## Rendering and preservation
Automatic annotations derive from state. Preserved annotations are separate logical records and excluded from ordinary cleanup. Pine Script cannot receive clicks on individual script drawings or create native drawings from such clicks. Implement a manual preservation workflow and document it accurately.

## Repaint and execution policy
- Confirmed pivots become knowable only after right-side bars; back-plotted location must not imply earlier knowledge.
- Wick and close breaks are independent.
- Confirmed HTF events use completed HTF bars; developing HTF mode is explicitly provisional.
- Avoid lookahead leakage.
- Lower-timeframe intrabar history is bounded by TradingView availability and plan limits.

## Resource policy
Set maximum active objects per family, bound arrays, reuse/delete drawing handles deterministically, and never delete preserved annotations during routine cleanup. Disabling a visual module must not corrupt detection state.

## Implemented Pine scaffold (not platform-verified)
- Confirmed swing pivots and internal pivots.
- Swing and internal HH/HL/LH/LL labels, with independent swing/internal CHoCH/BOS state.
- Separate swing/internal wick and close break event flags; detection and alert conditions are independent of display toggles.
- Basic confirmed double-leg detector using the latest alternating swing-pivot sequence.
- Bullish low-high-higher-low-higher-high and bearish inverse qualification.
- Either-leg internal-or-swing break association, constrained to the two directional leg intervals; the intervening retracement is excluded.
- First-leg retracement calculation at the third pivot with configurable ratio (default 0.50).
- Bounded pivot and swing-break history arrays.
- First-leg bullish/bearish FVG scan with bounded history offsets, pre-confirmation mitigation check, active box cap and 50% mitigation cleanup.
- Breaker-origin scaffold: full swing-pivot candle range by default, configurable maximum width in percent or ticks, last-opposing-candle fallback, optional dual-origin display, swing/internal qualification, bounded block arrays, boundary-break/retest lifecycle, post-break extreme tracking, continuation-BOS and failed-retest reversal alerts.
- Breaker lifecycle controls: independent maximum chart-bar age for unbroken origins, broken blocks awaiting retest and post-retest setups; optional far-boundary reclaim invalidation; terminal state labels and alerts for expiry and invalidation. Terminal boxes stop extending and terminal states are excluded from further lifecycle processing.

The current implementation is a first pass. The double-leg detector now scans the first leg for bullish and bearish three-candle FVGs and tracks active zones to 50% mitigation. It does not yet classify broader imbalance/displacement zones or project zones to lower timeframes. The breaker implementation currently uses the latest confirmed swing pivot candle as its origin anchor, even when an internal break qualifies it. It does not yet implement causal source-target mitigation-block relationships or full independent block-type families. Expiry and invalidation are now implemented as first-pass configurable bar-based lifecycle controls, but still require replay validation and may need refinement for market/session-specific semantics. TradingView compilation and Bar Replay validation remain outstanding.

- Internal pivot classification and independent internal directional bias for CHoCH.

- Current implementation gates pivot confirmation, structure breaks, pattern confirmation and FVG mitigation transitions on confirmed chart bars. It deliberately does not yet render a developing/provisional event layer.

- Separate bounded internal break-event histories also feed double-leg qualification; display visibility does not affect the qualifying event stream.
