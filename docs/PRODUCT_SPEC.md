# Product Requirements

## Product

A Pine Script v6 overlay indicator for multi-market analysis. It connects market structure, Option A/Option B two-leg setups, leg-specific momentum zones, owner-defined breaker and causal mitigation blocks, liquidity references and actionable sweeps, and lower-timeframe entry confirmation. It does not execute trades.

## Functional requirements

### Market structure
- Internal and swing structure with configurable sensitivity; swing pivot length defaults to 3.
- HH, HL, LH, LL, BOS and CHoCH.
- Wick and close breaks are separate event types and annotations, with dedicated alerts for swing/internal, bullish/bearish, wick/close BOS and CHoCH events. When one confirmed candle wicks through both latest swing reference extremes, suppress both directional swing-wick classifications and emit a two-sided ambiguity event; mirror this for internal references. Such an ambiguous wick must not change the relevant directional bias or qualify BOS-dependent logic. Any confirmed close-break on the same candle is processed independently.
- Confirmed and developing events are visually distinct. Confirmed signals must not repaint; provisional signals must be labelled as such.
- Hiding any annotation family must not disable the underlying detection or its alerts.

### Double-legged moves
- Bullish low → high → higher low → higher high; bearish inverse. The third pivot must be inside the first-leg range: bullish higher low above the first low and below the first high; bearish lower high below the first high and above the first low.
- The parent two-leg sequence must be anchored to a qualifying intermediate- or long-term liquidity sweep in the opposite direction. Eligible references include intermediate/long-term swing pivots, PDH/PDL, PWH/PWL, PMH/PML and rolling 52-week highs/lows. Session opens, completed session extremes and overlaps remain contextual references and cannot initiate this parent setup by themselves.
- **Option A — first-leg momentum:** the first directional leg must contain qualifying momentum (currently a directional three-candle FVG or configured displacement candle). At least one matching internal or swing BOS must occur in either the first leg or the second leg; BOS in both legs is not required. A CHoCH alone does not satisfy the BOS requirement, and a break confined to the intervening pullback does not qualify. The entry order block is selected from the first leg.
- **Option B — second-leg momentum:** the first leg must contain neither qualifying momentum nor a matching BOS. The second leg must contain both qualifying momentum and a matching internal or swing BOS. The second-leg higher low (bullish) or lower high (bearish) must remain unbroken through confirmation and during the active entry-block lifecycle. The entry order block is selected from the second leg. A break in the first leg disqualifies Option B even if the second leg also breaks structure.
- The two qualification paths are independently selectable; the default enables both. Option A and Option B are mirrored for bullish and bearish setups.
- Measure only the first-leg retracement; default 50%, configurable.
- Scan the first leg for Option A momentum, including FVGs and displacement. For Option B, scan the second leg for its required momentum, including a separately tracked direction-matched FVG/displacement context. Broader imbalance classification remains distinct from the three-candle FVG rule.
- Project selected parent-leg momentum zones to user-selected lower timeframes as context, not guaranteed entries. The current source implements three isolated LTF entry scanner states through one shared processor and three parent-leg LTF FVG projection slots. Separately, three shared HTF context slots provide confirmed liquidity, swing/internal structure and source-timeframe three-candle FVG context. These HTF FVGs are not parent-leg momentum zones and do not qualify Option A or Option B.

### Breaker blocks — owner definition
A breaker is the origin zone of a move that actually breaks market structure. A last opposing candle alone does not qualify a block.
- Qualify the block only after the originating move achieves a structural break.
- Track origin, break event, bounds, direction and lifecycle.
- Origin selection: full swing-origin candle range, last opposing candle, both, or automatic.
- Automatic default: use the full swing-origin candle range when within the configurable maximum width; otherwise use the nearest eligible opposing candle strictly after the swing pivot and before the structural break. The fallback must be a distinct candle from the swing-origin candle; if none exists within the bounded search, reject the oversized origin.
- Width threshold is configurable in percent or ticks. Last-opposing-candle search is direction-aware.
- Swing or internal structure breaks may qualify the move. The current scaffold anchors the source at the latest confirmed swing pivot candle, including when an internal break qualifies it.
- Track the relevant block-boundary break, opposite-side mitigation/retest, continuation BOS, failed-retest reversal, invalidation and expiry.
- A retest without BOS is a valid separately labelled event.
- Unbroken-origin, retest-wait and post-retest timeouts are independent and measured in chart bars. Expiry is distinct from far-boundary reclaim invalidation and failed-retest reversal.
- After retest, only a BOS in the new direction qualifies as continuation; CHoCH alone does not. If full-boundary reclaim and another post-retest outcome occur on the same chart bar, invalidation takes precedence.

### Failed breaker reversal
After a breaker boundary is broken and price returns to retest it:
- Monitor for a qualifying BOS in the new direction.
- If no such BOS occurs, track the post-break opposing extreme.
- If price takes that opposing extreme, flag a potential resumption in the original breaker direction.
- Do not conflate this with an ordinary retest, continuation BOS, expiry or invalidation.

### Mitigation blocks — owner definition
A mitigation block is the origin block of the move that causes price to mitigate another order block or zone. The source and target must have independent IDs and an explicit source-to-target link. A generic last-opposing-candle heuristic is insufficient.

**First implementation attribution rule:** When a tracked target is mitigated, queue its ID, target type, origin/creation bar, mitigation/retest bar and approach direction. Supported target events in this pass are: the selected Option A first-leg or Option B second-leg entry order block on its first valid retest; a qualified breaker after boundary break and opposite-side retest; a first-leg or Option B second-leg FVG at midpoint mitigation; and an actionable sweep zone at its configured mitigation depth. Wait until the right-side confirmation window for candidate swing pivots preceding the target interaction has completed. Select the most recent confirmed swing low strictly between target start and mitigation for an upward approach, or the most recent confirmed swing high in that interval for a downward approach. The full OHLC range of that pivot candle is the source mitigation block. The candidate must have been departed in the approach direction and not revisited before price reaches the target. A single OHLC candle that both crosses out of and back into the source range is ambiguous and is rejected rather than assigned an invented intrabar order. If no eligible confirmed pivot exists, create no mitigation block and emit a source-unavailable alert. Simultaneous high/low pivot confirmations are excluded because OHLC does not establish their order.

This is a deterministic first-pass attribution model. The temporal/price-path relationship is recorded explicitly, but it is not a claim of mathematical proof that the pivot alone caused the target interaction. Creation is delayed until the pivot confirmation window completes; the source box is back-anchored to the pivot candle, while its alert occurs on the later confirmation bar.

Source-block lifecycle: Active → Mitigated / Invalidated / Expired. A return into the near boundary marks mitigation. A break beyond the far boundary invalidates the source first if both conditions occur on the same bar. A configured chart-bar timeout expires an otherwise active source. Target-zone and source mitigation lifecycles remain independent.

### Additional block families
Conventional order, rejection, reclaimed and FVG-associated blocks are optional, separately classified modules. Each requires its own qualification rule, lifecycle, invalidation and alerts.

### Liquidity
Support intermediate/long-term swing levels, previous daily/weekly/monthly and rolling 52-week extremes, Asian/London/New York sessions, opens, completed extremes, overlaps, equal highs/lows and user-positioned custom references. Equal pools use a configurable lookback and ATR-fraction or tick tolerance, comparing confirmed same-side swing pivots and deduplicating active pools. Four custom refs select High/Low/Open direction, user label and Context/Intermediate/Long-term class. Equal/custom references default to Context only; explicitly promoted highs/lows may qualify as parent anchors. Distinguish wick sweep/reclaim, wick break/hold, close breakout and sweep followed by displacement/BOS.

### Persistent actionable sweep zones
A sweep consumes the reference liquidity level and creates a separate actionable zone. Do not delete that zone merely because the reference was swept. Track sweep time, extreme, bounds, direction, related structure/block, mitigation, resolution, invalidation and expiry. Keep the zone visible while it remains tradeable.

### Prior highs/lows
Track previous daily highs and lows independently. Taking PDH must not remove an untouched PDL. Once taken, a reference leaves the untouched-liquidity display while its actionable sweep zone remains tracked as required.

### Multi-timeframe
The target architecture supports multiple timeframe contexts with independent module controls. **Current first pass:** three HTF context slots each select a timeframe independently and provide separate tracking/visibility for liquidity, swing/internal structure and FVG context. Three HTF bias slots are independently configurable; every enabled valid bias slot must have returned data, and all directions must agree and be non-neutral, to establish a strong global direction. A missing UDT result or `na` direction holds the global bias neutral until all enabled slots are ready. Three independent LTF entry scanner instances use one shared processor with separate persistent UDT state; three independent LTF FVG projection ledgers are also implemented. Each module exposes three pre-built slots in Pine Settings because Pine cannot dynamically add a new input row at runtime. The HTF context helper returns an `HtfContext` UDT per slot, and the bias helper returns an `HtfBiasResult` UDT per slot; confirmed fields are offset by one source bar and requested with `barmerge.lookahead_on`. Enabled HTFs must be strictly higher than the chart; enabled LTFs must be strictly lower. HTF swing/internal structure reports HH/HL/LH/LL, wick/close BOS/CHoCH and two-sided-wick ambiguity. HTF/LTF FVGs use the source timeframe's three-candle rule and are tracked to 50% midpoint mitigation. LTF projection ledgers retain bounded pre-association mitigation state, full-leg containment, time-based projected boxes and shared run-scoped IDs. Generalized per-module overlays beyond these implemented modules remain pending.

### Setup identity and lineage
Every confirmed bullish or bearish parent setup receives one monotonically increasing run-scoped setup ID. The selected Option A/Option B entry OB and its associated first-leg/Option B second-leg FVG zones retain that parent ID. A queued entry-OB or FVG mitigation target carries the parent ID into the resolved causal source-block record; generic breaker and sweep targets without a parent setup store no parent ID. All parallel identity arrays remain aligned through insertion, mitigation removal and oldest-record eviction. IDs are references within the current indicator run, not durable identifiers across reloads or changed loaded chart history.

### Confluence
Provide transparent configurable component weights and score breakdown. Distinguish developing, potential and confirmed setups. A score is not a guarantee.

### Annotation controls and preservation
- Independent visibility and style controls for each annotation family.
- Where supported, edit text, colour, size, style, width, extension, placement and transparency.
- Routine cleanup must not delete preserved annotations.
- Pine Script cannot receive a per-object click callback or convert a script drawing into a native user-owned drawing on click. Use an honest manual preservation workflow; do not promise literal click-to-clone.

### Sessions and alerts
Standard timezone-aware sessions enabled by default, custom settings and a reset-to-default control. Provide individually configurable alerts for swing/internal BOS and CHoCH by direction and wick/close mode, sweeps, zone interactions, block qualification/break/retest, failed breaker reversal, mitigation, invalidation, expiry and score thresholds.

## Non-functional requirements
- Pine Script v6; indicator only, no live execution.
- Confirmed historical events must not repaint. No future leakage.
- Developing events must be explicitly provisional.
- Bounded arrays, drawing objects, history offsets and efficient MTF requests.
- Deterministic lifecycle transitions, reproducible reference scenarios and readable modular code.

## Defaults
All supported markets; swing/internal structure; wick/close breaks separately; swing pivot length 3; active/valid-only display except actionable sweep zones; FVG midpoint mitigation 50%; automatic breaker origin; percent or tick width threshold; standard timezone-aware sessions; three HTF bias slots, three shared HTF liquidity/structure/FVG context slots, three isolated LTF entry scanner states using one shared engine and three independent LTF parent-leg FVG projection slots (first-pass implementations; non-FVG displacement-zone projection remains deferred); generalized per-module MTF overlays remain planned; transparent configurable confluence.

## Acceptance criteria
A feature is not release-complete until it has a qualification rule, lifecycle/invalidation rule, confirmation policy, deterministic test scenario, visibility/style control, relevant alert, bounded object behaviour, platform-limit handling and evidence from the applicable validation lanes. Premium Bar Replay is optional.

## Implementation status — 2026-12-03

### Implemented in source (not TradingView-validated)
- Parent setup qualification has distinct Option A and Option B rules: Option A requires first-leg momentum plus a BOS in either leg; Option B requires no first-leg momentum/BOS, then second-leg momentum plus second-leg BOS and an intact protected second-leg extreme. Entry OB origin is selected from leg one for A and leg two for B.
- **Current defect (ADR-043): this scanner never arms in the shipped source, so none of its labels, trade plans or alerts appear.** The intended contract follows. Three independent LTF entry scanner states use `request.security_lower_tf()` and one shared processor after a selected parent entry OB is reached. Each scanner has its own timeframe, processed-time cursor, pivots, sweep/BOS/momentum/FVG histories, armed-parent state and last-confirmed-parent-OB ID. Enabled entry timeframes must be unique and strictly lower than the chart timeframe; duplicates/equal/higher selections are diagnosed and that slot does not run. Each scanner applies the same four-pivot sequence contract: a short-term pivot sweep must precede or coincide with the first pivot; first-leg momentum is required; short-term BOS may occur in either directional leg, not only the intervening pullback. It selects the most recent eligible sweep before the first pivot and the latest direction-matched, untouched FVG inside the first LTF leg. A later touch of the bullish upper boundary or bearish lower boundary retires that candidate; the parent entry-OB boundary remains the fallback. If neither candidate passes the stop-distance filter, the sequence is reported without an entry price. Dynamic alerts identify scanner slot/timeframe, parent setup ID, parent path/entry-OB ID and parent sweep ID, and execute at host-chart-bar close.
- Liquidity first pass: intermediate/long-term swing references, previous day/week/month and 52-week high/low references, timezone-aware Asia/London/New York sessions, session opens/extremes, dynamic London–New York overlap, confirmed equal-high/low pools and four user-defined references. Equal-pool tolerance is ATR-fraction or tick based with configurable lookback. Equal/custom term classification defaults to Context only and is user-promotable to Intermediate/Long-term. Wick sweep/reclaim, wick break/hold and close breakout are distinct; consumed references are separated from persistent actionable sweep zones with mitigation, follow-through, invalidation and expiry alerts.
- Three shared HTF context slots project the latest confirmed swing high/low from each selected source timeframe. Each slot has independent liquidity, structure and FVG tracking/visibility; liquidity term classification defaults to Context only. Confirmed swing/internal structure is calculated separately inside each slot's own HTF context: swing/internal pivot classifications, directional bias, wick/close BOS/CHoCH and two-sided-wick ambiguity. Source timestamps prevent repeated labels. Each context request returns an `HtfContext` UDT with fields offset by one source bar and requested with `barmerge.lookahead_on`. Enabled HTFs must be strictly higher than the chart timeframe. Labels/lines begin on the first confirmed chart bar where the source values become available; they are not back-plotted.
- Confirmed HTF FVG context is detected independently in each selected source timeframe using only the directional three-candle rule (`low > high[2]` for bullish, `low[2] > high` for bearish). Each confirmed zone retains direction, bounds, first-candle time and source confirmation time; a shared run-scoped counter gives zones unique IDs across all three HTF slots. Zones are tracked in a combined bounded store, can be hidden without disabling midpoint tracking, and resolve at 50% mitigation. The creation label/alert is emitted only when confirmed source data becomes available on a confirmed chart bar. HTF FVGs are context-only; they do not inherit a parent setup ID, alter the parent Option A/Option B qualification rules or enter the causal mitigation-target queue.
- Confirmed chart-timeframe swing pivots and derived internal pivots. Internal pivot length is `max(1, floor(swingPivotLength / 2))`; it is 1 when the swing default is 3.
- Separate swing/internal HH/HL/LH/LL classification and independent directional state for BOS/CHoCH.
- Wick and close break conditions are independently recorded. Two-sided swing/internal wick breaches are held as ambiguous, separately alerted, and excluded from bias changes and BOS-dependent logic; close-break events on the same candle remain independently eligible. Hiding swing/internal annotations does not stop detection or alerts. The CHoCH label toggle now hides CHoCH labels only; it does not relabel CHoCH events as BOS or suppress their alert conditions.
- Confirmed bullish/bearish parent setup detector based on the latest four alternating confirmed swing pivots, anchored to a fresh intermediate/long-term liquidity sweep and a real retracement inside the first-leg range. Option A requires first-leg momentum and a matching internal or swing BOS in either directional leg. Option B requires no first-leg momentum or BOS, then requires both second-leg momentum and a matching BOS in the second leg, with the second-leg extreme protected. CHoCH-only events and pullback-only breaks do not qualify either path.
- First-leg retracement is calculated from the first impulse range to the third pivot; default ratio 0.50.
- Direction-matched three-candle FVG scans: first-leg zones for the parent pattern and a separate second-leg zone set for Option B. Bullish setups retain bullish gaps; bearish setups retain bearish gaps. Gaps already midpoint-mitigated before parent confirmation are not retained. Active zones are tracked to 50% mitigation in bounded, independent arrays. Zone state and mitigation alerts continue when drawings are hidden; hidden boxes use transparent styling.
- FVG boxes are created retrospectively when the fourth pivot confirms the pattern, then anchored to the historical gap candles. The FVG creation alert occurs at pattern confirmation, not at the gap candle.
- Breaker origin modes: Automatic (full range if within threshold, otherwise a distinct opposing impulse candle after the pivot and before the break), Full range only, Last opposing candle only, Both. Width is configurable in percent or ticks. Swing or internal breaks qualify the move; the origin is the latest confirmed swing pivot candle.
- Breaker blocks receive monotonically assigned integer IDs within the current indicator run; the ID is included in origin and lifecycle labels and remains aligned with the block record during array eviction. IDs are not guaranteed across script restarts or changes in loaded chart history.
- Breaker boundary-break, opposite-side retest, continuation-BOS, failed-retest, expiry and invalidation state transitions. Post-retest continuation requires a BOS, not a CHoCH. Full-boundary reclaim invalidation takes precedence over continuation and failed-retest outcomes when they coincide on one bar. Three separate timeouts are chart-bar based. Expiry and invalidation stop the block's extension and further lifecycle processing.
- Run-scoped, module-scoped IDs are assigned to parent setups, selected entry OBs, breaker blocks, mitigation source blocks, liquidity references, actionable sweep zones and FVG zones; these IDs remain aligned with their parallel data arrays through bounded eviction. First-leg and Option B second-leg FVGs share one monotonic ID counter, preventing cross-family collisions. Selected entry OBs and FVG zones retain their parent setup ID. The pending mitigation queue carries an optional parent setup ID for entry-OB/FVG targets, and resolved mitigation source records retain it alongside target type/ID. Pending-target and source-pivot histories and active boxes are bounded; source blocks have independent mitigation/invalidation/expiry events and use the full source pivot-candle range.
- Historical breaker-origin indexing is rejected with its own alert when the pivot anchor exceeds the conservative 4,997-bar history window, preventing an out-of-buffer source-candle reference.
- Managed label, pivot, break-event, breaker and FVG collections are bounded.

### Implemented MTF projection increment: independent lower-timeframe parent-leg FVGs

Three independently configurable lower-timeframe projection slots

The supported projected zone family is the existing three-candle FVG definition only. Bullish: LTF current low > high two LTF candles earlier. Bearish: LTF low two LTF candles earlier > current high. Generic displacement-zone projection remains deferred because the current ATR/body-share displacement test defines momentum evidence, not zone bounds or a lifecycle.

The source processes ordered `request.security_lower_tf()` arrays, consumes source timestamps chronologically, and retains bounded per-slot candidates until parent association or eviction. Option A associates only to the first-leg interval; Option B associates only to the second-leg interval. Direction must match, and the complete source interval from first-candle open through third-candle close must fit inside the selected parent leg. Association occurs only after the parent setup confirms. A candidate already midpoint-mitigated before parent confirmation is excluded. Projected zones retain parent setup lineage, use source-time `xloc.bar_time` coordinates, share a run-scoped ID sequence across all slots, and remain tracked to 50% midpoint mitigation even when hidden. The duplicate key is slot + source confirmation time + parent setup ID; repeated timeframe selections in different slots remain separate records. The same source candidate may retain separate lineage for distinct parent setups.

The combined projected-zone cap is 30 (default 15), preserving the 390/400 configured box budget. Creation and mitigation alerts are context annotations only, not entry signals or execution instructions. Lower-timeframe history remains subject to TradingView plan/data availability and provider-feed revisions; timestamp deduplication does not guarantee immutable intrabar history after reload.

Pure Python reference models cover candidate-mitigation equivalence (P-51–P-55), parent-leg association/identity (P-56–P-65), Option A/Option B qualification contracts (D-series), LTF projection-slot invariants (P-66–P-73), and chronological synthetic OHLC stream scenarios (P-74–P-84). These tests do not compile or execute Pine and do not prove the production helper functions behave identically. GitHub Actions runs the reference suites and conservative static audit. TradingView compilation, ordinary historical chart inspection, realtime/reload comparison and execution/object stress testing remain outstanding; Premium Bar Replay is optional.
### Not implemented
Developing/provisional events;

### Validation status
The canonical source has repository-side static/source checks, independent Python reference-contract tests, a PineTS 0.13.1 synthetic-data smoke test in CI, and a Vela compact-export round-trip check. These checks do **not** establish TradingView compiler acceptance or Vela editor/runtime acceptance. Do not treat PineTS execution as proof of TradingView equivalence, real-feed behaviour, alert delivery or non-repainting behaviour under live data.

### Cross-runtime compatibility implementation — 2026-12-03
The branch `fix/cross-runtime-pine-compatibility` makes the canonical source more compatible with PineTS, which is the runtime family used by Vela-PineTS, while preserving the indicator's strategy rules:
- The 29 Pine `while` loops are replaced by bounded `for` loops with equivalent array trimming and bounded binary-search behaviour.
- The six lower-timeframe tuple requests cast `time` and `time_close` to integer values.
- Three HTF bias requests are top-level calls; disabled or invalid slots use neutral chart-timeframe fallbacks and remain excluded by the existing validity gates.
- 161 persistent arrays and three scanner UDTs are allocated once on the first chart bar.

The generated Vela export is 185,526 characters, below the reported 200,000-character limit. The readable canonical source is 318,279 characters and must not be pasted into Vela. Use the generated `pine/liquidity_structure_engine_vela.pine` export there.

Automated PineTS smoke testing is a compatibility check only. TradingView Pine Editor compilation and Vela save/run/chart inspection remain separate acceptance gates.


### Premium-independent validation policy

TradingView Premium Bar Replay is not required. Use the repository's Python reference tests and static audit locally or through GitHub Actions; use Foresight only as an optional independent Pine debugger/replay environment after verifying compatibility and matching source data; and use TradingView Free for authoritative Pine Editor compilation, ordinary chart execution, historical chart inspection, live-bar alert observation and post-reload comparison. Label evidence by its actual lane. A passing Python or Foresight run is not a TradingView compile/runtime pass.


### Higher-timeframe directional regime and countertrend classification

- Three dedicated HTF bias slots are separate from the three HTF context slots. Enabled bias timeframes must be unique and strictly higher than the chart. Every enabled slot must be valid; a duplicate or invalid slot fails the configuration closed with a diagnostic. Every enabled valid slot must have returned data; missing results or `na` directions hold the global bias neutral. All returned directions must agree and be non-neutral before the engine declares a strong global direction. Neutral or conflicting readings create no strong directional bias. Countertrend scalp permission and HTF acceptance/rejection diagnostics have independent controls.
- Strong bullish bias requires confirmed HTF swing structure with higher high and higher low, bullish swing bias, a recent bullish BOS, and recent bullish displacement. Strong bearish bias is the inverse (lower low, lower high, bearish swing bias, recent bearish BOS and displacement). Pivot length, evidence lookback, displacement ATR multiple and minimum body/range share are configurable. Once established, the strong regime persists through an opposing CHoCH while its original structure, BOS and displacement evidence remain within the configured lookback; a CHoCH alone must not erase the regime.
- A valid Option A or Option B setup aligned with strong HTF bias is classified as an HTF continuation.
- A valid Option A or Option B setup against strong HTF bias is rejected unless HTF evidence occurs in this order within the configured HTF-bar lookback: (1) sweep of the latest confirmed opposing swing liquidity level with a close back through that level; (2) a subsequent opposing BOS or CHoCH; (3) subsequent directional displacement meeting the configured ATR and candle-body-share thresholds.
- An accepted countertrend setup is labelled and alerted as **scalp-only**. A separate permission switch can disable all countertrend setups even when reversal evidence passes. When diagnostics are enabled, accepted continuation, neutral acceptance, scalp-only acceptance and HTF-gate rejection are annotated with the relevant reason.
- For a countertrend LTF setup, the stop is placed beyond the immediate protected pivot of its confirmed four-pivot LTF sequence: below p2 (the higher low) for a bullish setup, or above p2 (the lower high) for a bearish setup. The default buffer is 1.5 pips on Forex symbols (a configurable 1–2 pip starting range for major pairs) and 1.5 minimum ticks on non-Forex symbols; stop prices are rounded outward to the next valid tick.
- The countertrend first target is fixed at 3R, calculated from the selected entry candidate to the buffered p2 stop. The final target must be an active, unconsumed opposing liquidity reference (high for longs, low for shorts) beyond both current LTF price and the 3R target. The nearest qualifying liquidity reference beyond 3R is selected. A structure pivot alone is not accepted as the final target.
- If the p2 stop is invalid relative to the candidate entry, or there is no active opposing liquidity reference beyond the 3R target, the sequence is still reported but no scalp entry price is accepted. Dynamic alerts report entry, stop, 3R target and final liquidity target when the plan is complete.
- A shared hard stop-distance cap applies to every LTF entry, including countertrend and non-countertrend setups. It defaults to 8 pips for Forex symbols and is configurable; non-Forex symbols measure the same input in minimum ticks. The existing maximum LTF-ATR distance remains an additional filter. Forex pip sizing follows the quoted currency: JPY-quoted pairs use 0.01 and other quote currencies use 0.0001, irrespective of the base currency. Non-Forex symbols use `syminfo.mintick`; users should verify unusual broker-specific symbol conventions.
- Both entry classes use TP1 at exactly 3R, calculated from the selected entry candidate and its accepted stop. For non-countertrend entries, the final exit is the nearest active opposing liquidity reference whose reward/risk is between the configurable minimum and maximum R multiples (defaults 10R and 20R). For countertrend entries, the final objective remains the nearest active opposing liquidity reference beyond TP1; the continuation 10R–20R band does not constrain the scalp final target.
- If the selected stop exceeds the hard cap, the stop side is invalid, or no qualifying active final liquidity reference exists, the pattern can still be reported as structurally confirmed but no entry price is accepted. Valid plans can draw entry, stop, TP1 and final-target levels; dynamic LTF alerts report all plan prices and the final target's liquidity ID/type.
- The indicator does not submit orders, partially close positions, set broker stops or enforce holding time. Displayed stops/targets are analytical levels, not guaranteed fills; spread, slippage, gaps and broker execution can cause realized loss to exceed the calculated price-distance risk.
- If no strong HTF bias is established (including structurally ambiguous conditions), the existing Option A / Option B qualification rules operate without a directional HTF gate.
- The HTF regime gate is applied after the existing parent Option A / Option B predicates are calculated. It cannot supply a missing parent liquidity sweep, momentum, BOS or protected second-leg extreme, and does not change which leg supplies the entry OB.
