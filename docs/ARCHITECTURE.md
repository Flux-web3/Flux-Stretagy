# Technical Architecture

## Design principles
1. Detection and rendering are separate concerns.
2. Structure events, legs, blocks and liquidity levels should have stable logical identities and explicit relationships.
3. Confirmed and developing states must remain distinct.
4. Zones are managed through deterministic lifecycles.
5. Visibility settings must not change detection, state transitions or alert generation.
6. When one confirmed candle wicks through both current reference extremes in one structure family, OHLC does not reveal intrabar order; do not invent a directional sequence or bias.
7. Arrays, history offsets and drawing objects must be bounded.
8. No silent repaint or misleading historical signal timing.

## Target components
- **Structure engine:** internal/swing pivots, HH/HL/LH/LL, BOS/CHoCH and separate wick/close events.
- **Leg engine:** liquidity-anchored bullish/bearish double-leg sequences with distinct Option A (first-leg momentum + BOS in either leg, first-leg entry OB) and Option B (no first-leg momentum/BOS + second-leg momentum/BOS + protected second-leg extreme, second-leg entry OB), qualifying swing/internal BOS events and first-leg-only retracement.
- **Momentum engine:** Option A first-leg and Option B second-leg FVG/displacement evidence, with separately bounded and mitigated directional zone sets; broader imbalance classification remains a distinct extension.
- **Block engine:** owner-defined breaker and mitigation blocks plus optional conventional block families.
- **Liquidity engine:** daily/weekly/monthly and session references, sweep events and persistent actionable sweep zones.
- **MTF engine:** three shared HTF slots provide confirmed liquidity references, source-context swing/internal structure and source-context three-candle FVGs, alongside one LTF entry-confirmation stream. Tracking and visibility are independently controlled by module within each slot. General per-module timeframe overlays and parent-leg momentum-zone projection to multiple independent LTFs remain target capabilities. The first source-ledger milestone is now implemented: three independent seven-field LTF streams, strict lower-than-host validation, per-slot chronological deduplication, strict three-candle FVG detection, bounded candidate retention and pre-association midpoint-mitigation state. Parent-leg association, time-anchored projected-zone drawing, shared run-scoped IDs and creation/mitigation alerts are now implemented; TradingView compile and replay validation remain outstanding.
- **Entry-context engine:** lower-timeframe interaction with the selected parent entry OB, its originating leg's momentum context, related liquidity and short-term structure.
- **Confluence engine:** transparent configurable conditions and weighted score components.
- **Annotation manager:** independent styles, visibility, logical identity, preservation workflow, object caps and cleanup.
- **Alert engine:** `alertcondition()` provides 63 distinct selectable structure and lifecycle triggers. Ten textual dynamic `alert()` call sites cover confirmed HTF structure/FVG context, LTF entry confirmation and projected LTF FVG creation/mitigation. The projection alerts include slot/timeframe, direction, projected zone ID, parent setup ID, bounds and source timestamps. Both appear under TradingView's **Any alert() function call** condition; HTF context and LTF messages are emitted on confirmed host-chart bars.

## Target logical entities
- `StructurePoint`: timeframe, side, price, pivot time, classification and confirmation state.
- `StructureEvent`: ID, BOS/CHoCH, direction, wick/close mode, broken level, event time and confirmation.
- `Leg`: ID, direction, first-leg start/end, second-leg pivots, retracement and qualifying BOS-event references.
- `MomentumZone`: ID, parent leg, type, bounds, source timeframe and mitigation state.
- `HtfFvgZone`: run-scoped ID, slot/timeframe, direction, bounds, source first-candle time, source confirmation time and midpoint lifecycle.
- `Block`: stable ID, type, direction, bounds, origin, qualification event, source/target block IDs and lifecycle.
- `LiquidityLevel`: ID, source, timeframe/session/date, price and active/taken state.
- `SweepZone`: ID, source level, sweep time/extreme, bounds, direction, related structure/block and lifecycle.
- `Annotation`: logical ID, entity ID, type, text/style and automatic/preserved state.

These are target data contracts. The present Pine scaffold uses parallel arrays and drawing handles. Run-scoped, module-scoped IDs are assigned to parent setups, breaker blocks, selected entry OBs, mitigation source blocks, liquidity references, actionable sweep zones and FVG zones; IDs remain aligned with their parallel records during bounded eviction. A selected entry OB and its first-leg/Option B second-leg FVG zones carry the same parent setup ID. First-leg and Option B second-leg FVG zones share one monotonic run-scoped FVG ID counter. The pending mitigation queue carries an optional parent setup ID for entry-OB/FVG targets, and mitigation source records retain it alongside target type/ID; generic breaker/sweep targets store no parent setup ID. Relationships never depend on mutable array positions. IDs are not durable across script restarts or changes in loaded chart history. Parent lineage for future non-FVG momentum-zone types and stable IDs for individual structure pivots/events and future block families remain unimplemented.

## Lifecycle contracts

### Breaker
`Origin detected/qualified → Active → Boundary broken → Awaiting opposite-side retest → Retested → Continuation BOS / Failed-retest reversal / Invalidated / Expired`.

- Current source stores a state code, origin direction, block bounds, creation bar, last state-transition bar, break bar and post-break extremes.
- Automatic origin fallback excludes the swing-pivot candle that supplied the full-range candidate. It searches only the bounded impulse candles strictly after that pivot and before the structural break; if no distinct opposing candle exists, the oversized origin is rejected.
- Expiry windows independently govern active origins, retest waiting and post-retest resolution. They count chart bars, not elapsed clock time or exchange sessions.
- Far-boundary reclaim invalidation is a separate terminal outcome and takes priority over other post-retest outcomes if conditions coincide on one chart bar.
- A retest without BOS emits its own event. Post-retest continuation requires a new-direction BOS, not a CHoCH. When no invalidation or BOS occurs, the failed-retest extreme break is evaluated.
- Terminal boxes stop extending and terminal states are not processed again.

### Mitigation block (implemented first pass)
The generic target queue accepts the first valid retest of a selected Option A first-leg or Option B second-leg entry OB, a breaker retest, first-leg FVG midpoint mitigation, Option B second-leg FVG midpoint mitigation or actionable sweep-zone mitigation. Each queued event retains target ID, target type, target start/creation/break bar, target interaction bar and approach direction; source-to-target links use IDs rather than array indices.

After the relevant swing-pivot confirmation wait, the engine selects the most recent eligible confirmed source pivot strictly between target start and target interaction: a swing low for an upward approach, or a swing high for a downward approach. Price must have departed the complete pivot-candle range in the approach direction and must not have re-entered it before reaching the target. If one OHLC candle crosses both the exit and re-entry boundaries before departure is established, the candidate is rejected because intrabar order is unknowable. The full pivot candle OHLC range becomes the source block. No generic last-opposing-candle fallback is allowed. If no eligible pivot is present, no source block is created and a source-unavailable event is emitted.

The source stores its own ID and target ID/type, not a mutable target-array index. It follows Active → Mitigated / Invalidated / Expired. A return into the near boundary is mitigation; a break beyond the far boundary is invalidation and has priority if both occur on one bar. Active-source expiry is measured in chart bars. Source creation and alerting occur after the confirmation wait, although the box is anchored to the earlier pivot candle.

This is a deterministic first-pass attribution rule rather than proof of exclusive causation. Simultaneous confirmed swing-high/swing-low pivots are excluded because OHLC does not establish their order.

### Liquidity (implemented first pass)
The engine stores confirmed intermediate/long-term swing highs/lows, prior D/W/M highs/lows, rolling 52-week extremes, session opens, completed Asia/London/New York highs/lows, dynamic London–New York overlap references, confirmed equal-high/low pools and four user-positioned custom references. Each level stores an ID, price, direction, source type, term class, lifecycle state and optional line. Equal pools compare confirmed same-side swing pivots inside a configurable lookback with ATR-fraction or tick tolerance, and deduplicate against an existing active pool. Custom references choose High/Low/Open and Context/Intermediate/Long-term classification. Both default to Context only; only an explicit Intermediate/Long-term classification can make an equal/custom high or low eligible as a parent setup anchor.

A level distinguishes wick sweep/reclaim, wick break/hold, close breakout and two-sided open-reference ambiguity. A reclaimed sweep consumes the reference and creates a distinct actionable zone with its own ID, source reference ID/type, direction, bounds and lifecycle. That zone remains active after the reference is consumed and resolves by configurable mitigation depth, far-boundary invalidation or chart-bar expiry. Displacement or matching BOS follow-through inside the configured window is a separate event. Reference and sweep-box arrays are bounded and aligned.

Parent setup initiation accepts fresh sweeps of intermediate/long-term swing references, completed prior-period references and any equal/custom high or low explicitly promoted to Intermediate or Long-term. Context-only equal/custom pools, session opens, completed session extremes and overlap references do not independently qualify as the parent liquidity anchor.

### Momentum zone
Option A first-leg FVGs and Option B second-leg FVGs move independently from Detected → Active → 50%-Mitigated. Their parent setup path, direction and separate bounded storage are retained. The additional three-slot LTF projection layer now associates same-direction FVG candidates to the corresponding parent leg, with source-time boxes, parent lineage and midpoint lifecycle. Broader imbalance/displacement zone classes and generalized per-module MTF overlays remain pending.

### Higher-timeframe context (implemented first pass)

Three configurable HTF slots share a selected source timeframe between liquidity, structure and FVG modules. Each request evaluates `f_confirmed_htf_context()` within its own source-timeframe context and returns 22 values: 17 structure/liquidity context values plus five FVG fields. There are three request call sites, one per slot; invalid/equal/lower timeframe selections are mapped to the chart timeframe for request safety, but their values are not consumed while the slot is not a valid HTF.

The structure portion maintains independent swing and derived internal pivot streams, prior pivot values, timestamps, directional biases and wick/close break flags. It emits BOS, CHoCH and two-sided-wick ambiguity masks. Pivot timestamps and event source timestamps deduplicate repeated chart-bar values. Structure labels are placed on the first confirmed chart bar where the confirmed source data is available; they are not back-plotted to the original pivot candle. Per-pivot/event durable IDs are not implemented.

The FVG portion uses only the source-timeframe three-candle definitions: bullish when `low > high[2]`, bearish when `low[2] > high`. The tuple carries zone bounds, direction, first gap-candle time and third-candle confirmation time. Each field is offset by one source bar and requested with `barmerge.lookahead_on`. A confirmed source event is consumed once per slot. The zone is drawn from its first gap candle only after its confirmation is available on a confirmed host-chart bar. A host candle that opens before the source confirmation time is not used to decide whether the gap was already midpoint-mitigated.

HTF FVG zones have one shared monotonically increasing run-scoped ID sequence across slots, one combined bounded store (default 30, maximum 60), independent per-slot tracking/show controls, transparent hidden boxes, and 50% midpoint mitigation. Mitigation removes the box and all eight companion-array entries in reverse-index order. HTF FVG context is deliberately not assigned a parent setup ID, does not qualify Option A/Option B, and is not queued as a causal mitigation-block target. Repeated same-timeframe selections in different slots remain separate slot records.

### Independent lower-timeframe parent-leg FVG projection — next implementation increment

The module now has three independent `request.security_lower_tf()` projection streams. Each requests ordered LTF time, time_close, OHLC and ATR arrays and runs its own three-candle FVG detection in the source timeframe. Only strict LTF selections (timeframe < chart timeframe) are valid. Each stream deduplicates intrabars by source timestamp and processes them chronologically; equal/higher selections do not fall back to chart-timeframe data. A bounded per-slot candidate ledger retains source FVGs and pre-association midpoint-mitigation state until a confirmed parent setup can associate them. Provider feeds can still be revised after realtime execution; replay/reload comparisons and history-limit caveats remain mandatory.

The projection association layer matches confirmed LTF FVG source intervals against the qualifying parent momentum leg after the parent setup is confirmed: Option A first leg, Option B second leg. The full three-candle FVG interval must be contained in the leg's time interval. The zone receives the parent setup ID only at that point and does not participate in parent qualification. Already midpoint-mitigated FVGs are excluded at association time. Active projected zones use time-based boxes and the existing 50% midpoint lifecycle.

The implementation stores aligned projected records for box handle, run-scoped zone ID, slot, selected source timeframe, direction, top/bottom/midpoint, parent setup ID, source creation/confirmation timestamps and creation host bar. A candidate can be associated with multiple distinct parent setups, preserving separate lineage. The active projected store has a combined cap of 30 (default 15) and shifts all companion arrays together on eviction. Three seven-field lower-timeframe tuples raise the aggregate tuple-element budget from 80 to 101; current source has 11 `request.security()` and four `request.security_lower_tf()` call sites. The configured box worst case is 390/400.

Do not classify the existing displacement body/ATR test as a drawable zone. Its geometry is not defined. Displacement-zone projection is deferred until bounds and mitigation/invalidation semantics are specified. This module is context-only and must not change Option A/Option B rules, LTF entry scanner behavior or causal mitigation attribution.

## Rendering and preservation
Automatic annotations derive from engine state. Preserved annotations must be represented separately and excluded from routine cleanup. Pine Script does not expose per-object clicks or native-drawing conversion from script drawings; a manual preservation workflow is required.

## Repaint and timeframe policy
- A pivot is only confirmed after its right-side bars complete. Its marker may be back-plotted at the pivot candle, but its detection/alert time is later.
- Current structure events and lifecycle changes are gated on confirmed chart bars. Developing/provisional output is not implemented.
- A candle that wicks through both swing or both internal references is directionally ambiguous. It emits an ambiguity event, does not update that structure family's bias, and is excluded from BOS histories and breaker wick triggers. A separate confirmed close-break on the same candle can still be processed.
- Option A first-leg FVGs and Option B second-leg FVGs are discovered only when the completed four-pivot pattern confirms. Each set is anchored to its historical gap candles, while creation alerts occur on the later pattern-confirmation bar.
- Current code uses confirmed prior D/W/M references, three shared HTF slots for liquidity, swing/internal structure and FVG context, plus `request.security_lower_tf()` for one configurable LTF entry-confirmation pass after the parent order block is reached. Each HTF slot's 22-value tuple is offset by one source bar inside the requested expression and paired with `barmerge.lookahead_on`; selected HTFs must be strictly greater than the chart timeframe. HTF pivots/events are deduplicated by source timestamps. HTF FVG creation is likewise deduplicated per slot by its source close time; its box can be anchored to the first gap candle, but the creation label/alert occurs only after the confirmed tuple reaches a confirmed host-chart bar. The three source ledgers, confirmed-parent association, time-anchored projected drawings, run-scoped IDs and 50% midpoint lifecycle are implemented. TradingView compilation and Bar Replay validation remain outstanding. Lower-timeframe arrays can differ between historical and realtime execution and provider feeds can be revised; the source-time deduplication and confirmed-host-bar processing do not promise immutable intrabar history. The HTF pattern follows TradingView's non-repainting request guidance: [Other timeframes and data](https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data/) and [FAQ: avoiding repainting with `request.security()`](https://www.tradingview.com/pine-script-docs/faq/other-data-and-timeframes/).
- The parent-setup ID is stored in parallel with each selected entry OB and first-/second-leg FVG zone; it is forwarded through pending mitigation-target metadata and retained in causal mitigation-source records for lifecycle labels.
- The LTF entry engine requests up to 100,000 intrabars through `calc_bars_count`, processes available intrabars in timestamp order and deduplicates by timestamp. A short-term pivot is eligible for one sweep only and cannot be reused after a close-break. Sweep history is associated with the two-leg sequence using the most recent eligible sweep at/before its first pivot; later sweeps do not overwrite that earlier association. Momentum is checked in the first LTF leg, BOS may occur in either directional leg, and the latest matching FVG from that first leg is retained for entry selection. Sweep/FVG histories are bounded and reset for each newly armed parent entry OB. LTF confirmation is alertable through a dynamic `alert()` call only when the host chart bar confirms; the message distinguishes a passed entry candidate from a structure confirmation with no accepted entry price. Actual available history may be lower depending on the TradingView plan and dataset; this must be replay-tested for historical/realtime consistency.

## Resource policy
- Current declaration: `max_bars_back=5000`, `max_labels_count=300`, `max_lines_count=300`, `max_boxes_count=400`.
- Source-candle indexing is guarded to a conservative 4,997-bar offset; older breaker origins are rejected instead of indexed.
- Managed labels, breaker arrays, pivot histories, break-event histories and FVG arrays are bounded.
- The worst-case configured box budget is 360: 80 breaker + 60 first-leg FVG + 60 Option B second-leg FVG + 20 causal mitigation source + 50 actionable sweep + 30 entry-OB + 60 HTF FVG boxes. The declaration is 400, leaving 40 boxes of headroom. The FVG input is capped at 60 **per leg** because the two arrays can be active simultaneously. LTF sweep histories are capped at 200 per direction; LTF FVG sequence/top/bottom histories are capped at 200 per direction and shifted in lockstep. These arrays do not consume drawing IDs. Label input is capped at 280 under the 300-label declaration; liquidity lines are capped at 200 under the 300-line declaration.
- Transparent drawings still consume object IDs. Hidden FVG zones are retained transparently so lifecycle detection and mitigation alerts continue to work.
- The current implementation is index-based parallel arrays; every push, shift, removal and state transition must preserve array alignment. The breaker ID array is part of that aligned set.

## TradingView v6 reference checks

Reviewed against the official TradingView Pine Script v6 documentation on 2026-11-28:

- [Execution model](https://www.tradingview.com/pine-script-docs/language/execution-model/): indicators execute repeatedly while a realtime bar is open and roll back unconfirmed state between updates. The current engine gates committed events on `barstate.isconfirmed`, so it acts on historical bars and the realtime bar's closing update; a developing layer remains a separate, unimplemented feature.
- [Limitations](https://www.tradingview.com/pine-script-docs/writing/limitations/): most series have a 5,000-bar historical buffer; drawing IDs are capped by type, and transparent or `na` drawings still consume IDs. The source uses `max_bars_back=5000`, a conservative 4,997-bar guard for its breaker source offsets, and declared box/line/label limits. The worst-case configured box budget is 300 and must not be raised without reducing another category or increasing the declaration within TradingView's platform cap.
- The same limitations page documents a 64 plot-count ceiling and counts each `alertcondition()` call as one plot count. The current source has 63 `alertcondition()` calls and no other plot-count-generating calls. Ten textual dynamic `alert()` call sites report HTF context events, LTF confirmation and projected LTF FVG lifecycle events; TradingView documents that `alert()` calls do not add plot counts and appear under the single **Any alert() function call** alert option. The source therefore remains at 63/64 plot counts, with one plot-count slot unused. Future `alertcondition()` or plot additions must not be added casually.
- The source currently has 11 `request.security()` call sites and four `request.security_lower_tf()` call sites. The three HTF context tuples return 22 values each (66 total), the eight prior-period scalar requests return eight values, the entry LTF tuple returns six, and three projection LTF tuples return seven each, for 101 combined tuple elements. This stays below TradingView's 40-unique-request and 127-tuple-element limits; new request contexts must be budgeted before adding them.
- [Other timeframes and data](https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data/): the source uses confirmed prior D/W/M liquidity references, three 22-field confirmed HTF context requests, one six-field `request.security_lower_tf()` entry-confirmation pass and three seven-field LTF projection requests. Parent-leg FVG projection is implemented; generalized per-module overlays remain unimplemented. Future HTF logic must use confirmed source values and avoid lookahead leakage.
- [Arrays](https://www.tradingview.com/pine-script-docs/language/arrays/): the current implementation uses bounded parallel arrays, so all mutations must maintain exact positional alignment. Breaker IDs are part of the breaker array set.

These references inform the architecture and static guardrails; they do not substitute for compiling this source in TradingView or replay-testing actual charts.

## Implemented Pine scaffold (not platform-verified)
- Confirmed swing/internal pivots and HH/HL/LH/LL classification.
- Independent swing/internal direction state and wick/close break events.
- CHoCH visibility suppresses only CHoCH labels; event classification and alerts remain intact.
- Two-sided wick breaches for swing and internal structures are ambiguous, separately alerted and excluded from directional bias/BOS logic; confirmed close-breaks are processed independently.
- Confirmed alternating-pivot double-leg detector; the third pivot must retrace inside the first-leg range. Option A requires first-leg momentum and a matching swing/internal BOS in either directional leg. Option B requires the first leg to have no momentum and no BOS, then second-leg momentum and a second-leg BOS while the second-leg extreme remains protected. The entry OB is sourced from the first leg for A and the second leg for B. CHoCH-only events and pullback-only breaks are excluded.
- First-leg retracement and bounded direction-matched three-candle FVG scans: first-leg zones for Option A / parent context and a separate second-leg FVG set for Option B (bullish gaps for bullish setups; bearish gaps for bearish setups).
- FVGs already midpoint-mitigated before pattern confirmation are filtered. Active FVGs are tracked to midpoint mitigation even when drawings are hidden.
- Breaker origin selection with distinct impulse-candle fallback and run-scoped unique block IDs, boundary break, retest, continuation BOS, failed-retest reversal, expiry and invalidation.
- Causal mitigation source blocks with full swing-pivot candle ranges, target type/ID links for selected entry OB, breaker, FVG and actionable sweep targets, delayed confirmed-pivot resolution, independent lifecycle and bounded storage.
- Three confirmed HTF slots for liquidity, swing/internal structure and source-timeframe FVG context, with per-module tracking/visibility, timestamp deduplication, 50% HTF FVG mitigation, bounded run-scoped FVG IDs and dynamic alerts.
- Conservative guard for breaker origins older than the configured history buffer.

The implementation remains a first pass. It does not include provisional signals, generalized per-module timeframe overlays, parent-leg momentum-zone projection to multiple lower timeframes, broader imbalance/displacement zone families, confluence, durable IDs across script reloads, stable IDs for individual structure pivots/events and future block families, preservation workflow or complete annotation controls. It does include run-scoped IDs for currently tracked entity families and parent setup lineage across selected entry OBs, FVGs and causal mitigation source records, plus confirmed equal-high/low pools, custom references, prior-period/session liquidity references, actionable sweep zones, first-pass causal mitigation targets and one configurable LTF entry-confirmation pass. TradingView compilation and Bar Replay validation remain outstanding.
