# Architecture Decision Records

## ADR-001 — Pine Script version
Decision: Pine Script v6. TradingView is the target platform.

## ADR-002 — Market structure
Decision: Provide internal and swing structure with configurable swing pivot length (default 3). Wick and close breaks are distinct event types. Internal pivot length is currently derived as max(1, floor(swing pivot length / 2)).

## ADR-003 — Double legs
Decision: Bullish and bearish double legs require a genuine first-leg retracement, with the third pivot inside the first-leg price range. The BOS location depends on the qualification path: Option A requires first-leg momentum and accepts a matching internal or swing BOS in either directional leg; Option B requires no first-leg momentum or BOS and requires both momentum and BOS in the second leg. A CHoCH alone does not satisfy the BOS requirement, and a break confined to the intervening pullback does not qualify. Only first-leg retracement is measured. The applicable leg's FVG/displacement context is retained for lower-timeframe analysis; broader imbalance classes remain a separate extension.

## ADR-004 — Owner-defined breaker
Decision: A breaker is the origin zone of a move that demonstrably breaks structure; a last opposing candle alone does not qualify it. Origin selection is configurable: (1) full range of the confirmed swing-origin candle, (2) last opposing candle, (3) both, or (4) automatic. Automatic is the default: use the full pivot-candle range when within a configurable maximum width, otherwise fall back to the nearest eligible opposing candle strictly after the pivot and before the structural break. Do not reuse the pivot candle as its own fallback; reject the oversized origin if no distinct opposing candle exists in the bounded search. Width is configurable in percent or ticks. Swing or internal breaks may qualify the move; the current source anchor remains the latest confirmed swing pivot candle. Track boundary break, opposite-side retest, continuation BOS or failed-retest break of the post-break extreme.

## ADR-005 — Failed breaker reversal
Decision: After boundary break and retest, if no BOS occurs in the new direction and price takes the newly created opposing extreme, flag potential continuation in the original breaker direction.

## ADR-006 — Mitigation block
Decision: A mitigation block is the origin block of the move that causes price to mitigate another order block or zone. Store an explicit source-target relationship and do not substitute a generic last-opposing-candle heuristic. Targets in the current first pass are the selected Option A first-leg or Option B second-leg entry OB on its first valid retest, a qualified breaker retest, a first/second-leg FVG midpoint mitigation, or an actionable sweep-zone mitigation. The source is attributed to the most recent confirmed swing pivot of the approach direction strictly between target creation/break and target mitigation/retest, uses that pivot candle's full range, and is rejected if no eligible pivot exists. This is deterministic first-pass attribution, not proof of exclusive causation.

## ADR-007 — Actionable liquidity zones
Decision: A sweep consumes the reference level but creates a separate actionable sweep zone that remains visible until its tradeability lifecycle ends.

## ADR-008 — Annotation preservation
Decision: Editable annotations and a preservation workflow are required. Literal click-to-clone is not promised because Pine Script lacks per-object click callbacks and native-drawing conversion.

## ADR-009 — MTF
Decision: Users select one or more timeframes, with independent module controls.

## ADR-010 — Sessions
Decision: Standard timezone-aware defaults, custom settings and reset-to-default control.

## ADR-011 — Historical visibility
Decision: Active/valid-only by default, except actionable sweep zones remain until resolved.

## ADR-012 — Confluence
Decision: Confluence is configurable and transparent. Never present a score as a guarantee. The module is not implemented in the current scaffold.

## ADR-013 — CHoCH label visibility
Decision: The CHoCH toggle controls only whether CHoCH labels are drawn. It must not change the event's BOS/CHoCH classification, directional state, structure histories or alert conditions.

## ADR-014 — Hidden FVG lifecycle
Decision: FVG visibility controls rendering only. Hidden FVG zones must remain in bounded lifecycle storage so midpoint mitigation and related alerts continue. Transparent drawing handles are used in the current implementation to preserve aligned box/state arrays.

## ADR-015 — Safe historical indexing
Decision: Never index a breaker source candle beyond the configured history buffer. The current source rejects anchors older than the conservative 4,997-bar window and emits a separate alert rather than risking a runtime history-offset error.

## ADR-016 — Direction-matched first-leg FVGs
Decision: A bullish double-leg pattern retains bullish first-leg FVGs; a bearish pattern retains bearish first-leg FVGs. Direction-specific FVG alerts must be driven by the gap direction, not merely by the direction of the parent pattern.

## ADR-017 — Breaker post-retest outcome priority
Decision: A post-retest continuation is counted only when the swing or internal structure engine registers a BOS in the flipped direction; CHoCH alone is insufficient. A full far-boundary reclaim invalidates the setup and takes precedence over continuation or failed-retest reversal when those conditions coincide on one chart bar. If no invalidation or BOS occurs, evaluate the failed-retest extreme.

## ADR-018 — Breaker identity
Decision: Each stored breaker receives a monotonically increasing integer ID within the current indicator run. The ID is stored with the block data and included in origin/lifecycle labels. It must shift and remain aligned with every other breaker array. This is a run-scoped reference, not a durable ID across script restarts or changes in available chart history. Source-target relationships will reference IDs, never mutable array indexes.
## ADR-019 — Two-sided wick ambiguity
Decision: If one confirmed candle wicks through both current swing reference extremes, or both current internal reference extremes, OHLC does not reveal which boundary was hit first. Do not process the two wick directions sequentially or choose an arbitrary directional bias. Emit one ambiguity event for that structure family, suppress directional wick alerts/BOS-history entries/breaker wick triggers, and leave that family's bias unchanged. A confirmed close-break on the same candle is processed independently.

## ADR-020 — Dedicated BOS alerts
Decision: BOS alerts are independently selectable from generic directional break alerts and CHoCH alerts. Provide swing/internal, bullish/bearish and wick/close BOS alert conditions. Use the pre-event directional bias for BOS-versus-CHoCH classification and the same validated event predicates used by the drawing and pattern engines.

## ADR-021 — Parent two-leg setup paths
Decision: Both paths require a fresh intermediate/long-term liquidity sweep and the confirmed four-pivot two-leg structure. Eligible parent anchors include intermediate/long-term swing pivots, PDH/PDL, PWH/PWL, PMH/PML and rolling 52-week highs/lows. Session opens, completed session extremes and overlaps are contextual only and cannot initiate the parent setup alone. Option A requires qualifying first-leg momentum and at least one matching swing/internal BOS in either directional leg; it does not require a BOS in both legs, and its entry OB is taken from the first leg. Option B requires no qualifying first-leg momentum and no first-leg BOS; the second leg must provide both momentum and BOS, and its higher-low/lower-high must remain protected. Its entry OB is taken from the second leg. A first-leg BOS disqualifies Option B even when the second leg also contains BOS and momentum. The two paths are mirrored for bullish and bearish setups.

## ADR-022 — Equal and custom liquidity classification
Decision: Confirmed same-side swing pivots may form an equal-high/low liquidity pool when their separation is within a user-configured lookback and ATR-fraction or tick tolerance. Active equal pools are deduplicated by type and price. Equal pools default to Context only; users may explicitly promote them to Intermediate or Long-term. Four custom price references support High/Low/Open direction and Context/Intermediate/Long-term classification. Context-only references cannot initiate parent setups. Session opens/overlaps remain context-only parent anchors.

## ADR-023 — Confirmed higher-timeframe liquidity contexts (original three-slot liquidity baseline; current five-slot scope in ADR-038)
Decision: Provide three independently configurable HTF liquidity slots, each with its own source timeframe, visibility and Context/Intermediate/Long-term class. Request only the most recently confirmed source-timeframe swing high/low and its origin timestamp, offset by one HTF bar and paired with `barmerge.lookahead_on`. Reject any selected HTF that is equal to or lower than the chart timeframe. Deduplicate each pivot by its source timestamp. Register and draw the level only when the confirmed value becomes available on a confirmed chart bar; do not back-plot it to imply knowledge at the earlier pivot candle. HTF levels default to Context only and require explicit Intermediate/Long-term promotion before they can anchor a parent two-leg setup. This ADR records the original liquidity-only scope; its HTF structure and FVG context coverage was subsequently extended by ADR-028 and ADR-029. Generalized per-module timeframe overlays and parent-leg momentum-zone projection remain separate work.

## ADR-024 — Lower-timeframe sweep and confluence association
Decision: A lower-timeframe entry confirmation is associated with the most recent eligible short-term sweep at or before the first pivot of that same four-pivot sequence, subject to the configured sweep-age limit. A later sweep after the first pivot cannot overwrite that association. Each confirmed short-term pivot can be swept once, and a close-broken pivot cannot later be reused as an unconsumed liquidity reference. Momentum is required in the first LTF directional leg and a short-term BOS may occur in either directional leg; a pullback-only break is excluded. For entry selection, retain the latest direction-matched FVG inside that first leg; an FVG from the second leg must not overwrite it. The FVG end boundary is preferred only when the configured stop-distance filter accepts it; otherwise the parent entry-OB boundary is used only if it passes the same filter.

## ADR-025 — Run-scoped entity identity
Decision: Use run-scoped, module-scoped IDs for parent setups, breaker blocks, selected entry OBs, mitigation source blocks, liquidity references, actionable sweep zones and FVG zones. Keep IDs aligned with each entity's parallel arrays through eviction. First-leg and Option B second-leg FVGs share one monotonic counter, while other entity families retain their own ID sequences. Entry OBs and associated FVG zones retain their parent setup ID. The pending mitigation queue carries an optional parent ID for entry-OB/FVG targets, and mitigation source records retain target type/ID plus optional parent setup ID. Never store a mutable array index as a relationship. These IDs are not durable across script restarts or changes in loaded chart history. Parent lineage for future non-FVG momentum-zone types and stable IDs for structure pivots/events or future block families remain separate work.

## ADR-026 — Dynamic LTF confirmation alert
Decision: Emit a dynamic alert() only after an LTF four-pivot sequence passes its liquidity-sweep, first-leg-momentum and either-leg BOS checks. Include direction, parent qualification path and entry-OB ID, parent sweep ID, selected candidate boundary/price or an explicit no-entry outcome. Because the current LTF scan runs only on confirmed host chart bars, the alert fires at host-chart-bar close, not at the exact lower-timeframe intrabar timestamp. Use alert.freq_all so distinct qualifying parent OB confirmations processed within one host bar are not silently collapsed. Users must create an alert using TradingView's **Any alert() function call** condition; script code only exposes the trigger and does not create a server alert automatically. Prefer alert() here because its dynamic series-string message does not consume plot count, unlike another alertcondition().

## ADR-027 — Parent setup identity and target lineage
Decision: Assign one monotonically increasing run-scoped parent setup ID to each newly confirmed bullish or bearish Option A/Option B setup. Store that ID with the selected entry OB and each associated first-leg/Option B second-leg FVG zone. If an entry OB or FVG queues as a mitigation target, carry its parent setup ID through the pending-target queue into the resolved mitigation source record and its lifecycle labels. Targets without a parent setup relationship, such as generic breaker and actionable sweep targets, store na. Keep all parent-ID arrays aligned with their entity records through insertion, mitigation removal, queue overflow and eviction. Do not claim durability across script reloads or changes in loaded chart history.

## ADR-028 — Confirmed HTF structure context (original three-slot scope; slot count superseded by ADR-038)
Decision: Extend the three shared HTF slots to calculate structure in each selected source timeframe's own request context. Each slot uses the shared HTF swing-pivot input and derives internal pivot length as max(1, floor(swing length / 2)). Maintain separate swing/internal pivot references, directional bias and wick/close break state. Classify BOS/CHoCH from pre-event bias; a two-sided wick breach is ambiguous and must not force direction, while a confirmed close break is evaluated independently. Use a one-source-bar offset with `barmerge.lookahead_on`, consume only on confirmed chart bars, deduplicate pivots/events by source timestamp, and do not back-plot HTF labels to imply earlier availability. This is confirmed HTF context, not a developing layer or generalized per-module MTF overlay.

## ADR-029 — Confirmed HTF FVG context (original three-slot scope; slot count superseded by ADR-038)
Decision: Each of the three shared HTF slots may independently track and display source-timeframe three-candle FVGs using the existing definitions: bullish when current `low > high[2]`, bearish when `low[2] > high`. Return zone top/bottom, direction, first gap-candle time and source confirmation time in the same 22-value HTF tuple used for structure. Offset the complete tuple by one source bar and request it with `barmerge.lookahead_on`. Deduplicate each slot by source confirmation timestamp; use one monotonic run-scoped ID counter shared across slots; maintain one combined bounded active-zone store; and resolve zones at 50% midpoint mitigation. Drawing visibility must not disable tracking. The box can be anchored to the first gap candle, but its creation label/alert is emitted only after confirmed source data becomes available on a confirmed host-chart bar. A host chart candle that opens before the source close is not used to infer same-candle mitigation. These HTF zones are context-only: they do not carry parent setup IDs, alter Option A/Option B rules or enter the causal mitigation-target queue.

## ADR-030 — HTF resource budget and alert routing (historical pre-five-slot budget; current counts superseded by ADR-038)
Decision: Keep the configured worst-case box total at or below 390 against a 400-box declaration: breaker 80, first-leg FVG 60, Option B second-leg FVG 60, mitigation source 20, actionable sweep 50, entry OB 30, combined HTF FVG 60 and projected LTF FVG 30. Keep 64 `alertcondition()` calls and account for dynamic `alert()` calls separately because they do not consume plot counts. Current source has 6 dynamic `alert()` call sites. Budget request tuples explicitly: three 22-value HTF context tuples (66), eight prior-period scalar values (8), one six-value entry-LTF tuple (6) and three seven-value projection-LTF tuples (21), 104 total tuple elements.

## ADR-031 — Independent lower-timeframe parent-leg FVG projection (original three-slot scope; slot count superseded by ADR-038)

Decision: Add three independent lower-timeframe projection slots. Each slot has its own enabled flag, timeframe, visibility and tracking controls. A selected projection timeframe must be strictly lower than the host chart timeframe; an equal or higher selection is invalid for this module and must produce a visible diagnostic without consuming or misclassifying chart-timeframe bars. Repeated timeframe selections in different slots remain separate slot records.

The first implementation projects only the existing, explicitly defined three-candle FVG zone family. Bullish FVG: source LTF current low is strictly above the high two LTF candles earlier; bearish FVG: source LTF low two candles earlier is strictly above current high. Do not invent a generic displacement-zone boundary: displacement currently qualifies momentum using candle-body/ATR and body-share tests, but its zone geometry has not been specified. A later decision may add displacement-zone projection after the bounds and lifecycle are defined.

Each slot uses `request.security_lower_tf()` to obtain ordered intrabar time, time_close, OHLC and ATR arrays. Process each newly available intrabar chronologically and once by source timestamp. Detect FVGs in the requested LTF context; do not use `request.security()` to sample a single intrabar. The source arrays are processed in timestamp order, but lower-timeframe provider feeds can still be revised after realtime execution; timestamp deduplication does not guarantee immutable historical intrabars after a reload. The feature must disclose the available-intrabar/history limitation and be checked through historical chart inspection plus realtime/reload comparison; an independent replay tool may supplement this, but TradingView Premium Bar Replay is optional. A source FVG is eligible for a parent setup only when all three source candles fall within the setup's qualifying momentum leg: Option A first leg, or Option B second leg. The full FVG creation/confirmation interval must lie inside the leg interval; partial overlap is insufficient. Parent setup identity is assigned only after the parent setup itself confirms. The projection must not qualify, reject, or alter Option A/Option B.

Keep source-timeframe creation time, confirmation time, zone bounds, direction, slot, parent setup ID and lifecycle state in aligned bounded records. This association/drawing milestone is now implemented: candidates are matched only to the same-direction parent leg after parent confirmation, using the full source interval. Option A associates to leg one; Option B associates to leg two. Projected boxes use source-time xloc.bar_time coordinates, carry parent setup IDs, and are tracked to 50% midpoint mitigation on later confirmed host bars; the creation host bar is deliberately excluded from post-association mitigation. A zone already midpoint-mitigated before parent setup confirmation is not projected, matching the existing parent-chart FVG rule. Once associated and drawn, it remains tracked to the same 50% midpoint mitigation rule. A hidden zone remains tracked transparently. Use time-based box coordinates so a zone's source interval remains anchored correctly when displayed on the host chart.

Use one monotonic run-scoped ID sequence for projected LTF FVG records across all three slots; IDs are not durable across reloads. Deduplicate by slot + source FVG confirmation timestamp + parent setup ID, allowing the same source timeframe to be selected in more than one slot without accidental cross-slot merging. If multiple confirmed parent setups legitimately include the same source FVG interval, retain distinct parent-linked records rather than overwriting lineage.

Resource decision: add at most 30 projected LTF FVG boxes across all slots (default 15), bringing the configured worst-case box budget from 360 to 390 against the existing 400 declaration. Each of the three new LTF requests returns seven fields (time, time_close, open, high, low, close, ATR); combined tuple elements rise from 80 to 101. Current static source counts are 12 `request.security()` and four `request.security_lower_tf()` call sites. Reassess request uniqueness, intrabar-history limits, execution time and object counts in TradingView before implementation is considered runtime-validated.

Creation and midpoint-mitigation alerts are dynamic and report slot, selected timeframe, direction, zone ID, parent setup ID, bounds and source timestamps on confirmed host-chart bars. They are context/annotation events only, not entry alerts or trade instructions.


### Implementation refinement — source-time candidate ledger
Implemented source-ledger milestone: three independent `request.security_lower_tf()` streams return seven aligned fields and retain confirmed source-timeframe FVG candidates before a parent setup is known. Each slot has its own timeframe validation, processed-time cursor, two-candle rolling context and bounded candidate ledger. Implemented parent-association milestone: confirmed parent setups associate only same-direction candidates fully contained in the correct momentum leg, create source-time-anchored projected boxes with one shared run-scoped ID sequence, and track the projected zones to 50% mitigation. Parent setup confirmation occurs only after the fourth parent pivot is confirmed, so reading only the current host bar's LTF arrays at that later moment would miss the earlier source candles. Each of the three independent streams therefore needs a bounded candidate ledger containing direction, top/bottom, first-candle timestamp, third-candle confirmation timestamp, and whether 50% mitigation occurred after confirmation but before parent association. Candidate retention is bounded per slot; eviction must be explicit and must not be presented as complete history.

Each source request returns seven aligned fields: source time, time_close, open, high, low, close, and ATR(14). time_close is required to test full three-candle containment against the parent leg's actual time interval; do not infer it by adding a nominal timeframe duration because session boundaries and non-time-based chart contexts can make that inference unsafe. The three projection requests add 3 × 7 = 21 tuple elements. With the pre-projection baseline of 80 elements and the later dedicated HTF regime tuple of three elements, the current total is 80 + 21 + 3 = 104 combined tuple elements, alongside 12 `request.security()` and four `request.security_lower_tf()` call sites. This is below Pine's documented 127 combined tuple-element limit, but still requires TradingView compilation.

Association is evaluated only after a parent setup confirms. Option A uses the first-leg interval; Option B uses the second-leg interval. All three source candle intervals must fit wholly within the selected leg interval, and candidates mitigated before parent confirmation are excluded. The bounded candidate ledger is processed with suffix minimum-low and maximum-high arrays plus a lower-bound timestamp search. This replaces the previous per-intrabar scan across every candidate with O(intrabars + candidates × log(intrabars)) mitigation work while preserving the first eligible post-confirmation candle rule. The association helper also rejects a duplicate active record with the same slot, source confirmation timestamp and parent setup ID. Neither change alters parent qualification or the existing entry-confirmation scanner.

### Reference-model test coverage added after implementation

Pure Python reference-model tests now exercise the association contract: Option A/Option B leg selection, direction matching, full source-interval containment, inclusive exact boundaries, pre-parent-confirmation mitigation exclusion, invalid intervals, multiple parent lineage, slot isolation, duplicate active identity, shared monotonic IDs and bounded oldest eviction. These are independent contract tests, not Pine integration tests; they do not prove that the production Pine helper executes or behaves identically. The separate candidate-mitigation reference suite continues to compare suffix-extrema queries with a naive chronological oracle. TradingView compilation, ordinary chart-runtime inspection and runtime stress testing remain release gates; Premium Bar Replay is optional.


**Historical baseline note:** ADR-030's original 104 tuple elements and 12/4 request call-site counts described the then-current three-slot design. ADR-038 recorded the historical five-slot resource envelope of 28 request call sites and 65 lower-timeframe tuple fields. ADR-039 now governs the current three-slot resource budget.

## ADR-032 — Premium-independent validation workflow

Decision: Do not make TradingView Premium Bar Replay a prerequisite for development or release validation. Use three complementary lanes: (1) deterministic Python reference-contract tests and a conservative source-integrity/resource audit, run locally and through GitHub Actions; (2) an independent Pine-compatible environment such as Foresight for optional compile/debug/step-through checks, only after confirming compatibility and data availability for this script; and (3) TradingView itself for authoritative Pine Editor compilation, ordinary chart execution, historical chart inspection, live-bar alerts and post-reload comparisons. Python models and independent Pine runtimes are supporting evidence, not substitutes for TradingView compilation or runtime. Any discovered discrepancy must be fixed and the full audit restarted. Premium Bar Replay remains optional.


## ADR-033 — HTF trend alignment and countertrend scalp classification

**Regime persistence clarification:** Once a strong direction is established, retain it through an opposing CHoCH while the original directional swing structure, BOS and displacement remain fresh within the evidence lookback. The latest swing-break bias may flip on CHoCH, but that event alone does not erase the prevailing strong regime. Clear the stored regime when its supporting structure or BOS/displacement recency expires; replace it only when the opposite direction independently meets the strong-regime criteria.

**Status:** Accepted and implemented as a first pass; TradingView compilation/runtime validation remains outstanding.

**Decision:** Add a dedicated HTF directional regime filter above, not inside, the Option A / Option B pattern predicates. A strong HTF direction requires confirmed HH+HL or LL+LH swing structure, matching swing bias, a recent same-direction BOS and recent directional displacement. A valid LTF setup aligned with that bias is a continuation. A countertrend setup is rejected unless the HTF first sweeps/reclaims the latest confirmed swing liquidity level, then prints an opposing BOS or CHoCH, then prints qualifying displacement, all within the configured HTF evidence window. An accepted countertrend setup is labelled and alerted scalp-only.

**Configuration:** Dedicated HTF timeframe, pivot length, evidence lookback, displacement ATR multiple and minimum body/range share. The bias timeframe must be strictly higher than the chart timeframe; when the filter is enabled, an invalid timeframe fails closed with a visible diagnostic. Add a separate `Allow exceptional countertrend scalp setups` switch, default on, so users can reject all countertrend candidates regardless of evidence; this switch does not affect aligned continuation or neutral acceptance. Add `Show HTF acceptance / rejection diagnostics`, default on, to annotate aligned continuation, neutral acceptance, scalp-only countertrend acceptance and otherwise-qualified candidates rejected by the HTF gate.

**Consequences:** The three HTF context slots remain independent. The regime filter cannot manufacture parent sweep, Option A/B momentum/BOS, or protected-extreme evidence, and it does not change the selected entry-OB leg. Neutral/ambiguous HTF conditions do not impose a directional countertrend gate. A countertrend LTF entry must satisfy the separate risk/target contract in ADR-035. “Scalp-only” and its target are analytical classifications; orders, stops, holding duration and exits are not enforced by this indicator.

**Validation:** Independent Python contract tests cover aligned, neutral, countertrend accepted/rejected, missing evidence, sequence order, invalid timeframe, countertrend permission on/off and diagnostic source wiring. These tests do not establish Pine compiler or TradingView runtime correctness.

## ADR-034 — LTF entry event ordering around pivot confirmation

**Status:** Corrected in the LTF entry scanner; reference-model and source-order tests added. TradingView compilation and chart-runtime validation remain outstanding.

**Decision:** On each confirmed LTF source candle, evaluate liquidity-sweep and close-BOS conditions against the short-term pivots that were already confirmed before that candle. Only after those current-candle events have been processed may the scanner install a pivot whose right-side confirmation completes on that candle. The newly installed pivot is eligible for sweep/BOS events beginning with the next LTF source candle.

**Rationale:** A source candle can confirm an older pivot while also sweeping or closing through the previously active reference. Replacing the prior reference before processing that candle can erase a valid sweep or BOS event. The scanner must preserve causal event ordering without allowing a pivot to be acted on before its confirmation.

**Consequences:** LTF pivot history, sequence numbers, Option A/Option B parent qualification, entry-OB selection, FVG matching, and the host-chart-close alert boundary remain unchanged. The Python suite models the state transition and checks source-code ordering, but it does not execute Pine. TradingView Pine Editor and chart validation remain the authoritative runtime checks.

## ADR-035 — Countertrend scalp stop and two-stage target plan

**Status:** Implemented in the LTF entry scanner and covered by independent Python reference tests. TradingView compilation and chart-runtime validation remain outstanding.

**Decision:** For a bullish countertrend LTF sequence, use the immediate protected p2 higher-low as the structural stop reference and place the stop below it by a configurable buffer. For a bearish sequence, use the immediate p2 lower-high and place the stop above it. The default buffer is 1.5 price units interpreted as pips for Forex symbols and minimum ticks for non-Forex symbols; users may adjust it. For Forex, size a pip from the quoted currency: JPY-quoted pairs use 0.01; all other quote currencies use 0.0001. The base currency does not change the pip size. Non-Forex instruments use the symbol's minimum tick. Round long stops down and short stops up to the next valid symbol tick so rounding never reduces the requested buffer.

The selected LTF FVG/parent-OB entry candidate and buffered p2 stop define initial risk. TP1 is exactly 3R from that entry. The final target is the nearest still-active/unconsumed opposing liquidity reference beyond both current LTF price and TP1 (buy-side high for longs, sell-side low for shorts). A swing/internal pivot by itself is not a final liquidity target. If the stop is not on the correct side of the selected entry, or no active opposing liquidity reference exists beyond TP1, the sequence may be reported as structurally confirmed but no scalp entry price is accepted.

**Consequences:** This plan applies only when the parent setup has been accepted as countertrend scalp-only. HTF-aligned continuation and neutral setups retain their existing LTF entry rules. The 3R level and final liquidity level are analytical annotations/alert fields; the indicator does not execute orders, partially close, set broker stops, trail positions, or enforce holding duration.

**Validation:** tests/test_countertrend_scalp_targets.py exercises Forex pip conventions, outward tick rounding, mirrored bullish/bearish p2 stops, positive risk, exact 3R calculation, active opposing liquidity filtering, target ordering, nearest target selection and fail-closed behaviour when no final liquidity target exists. The suite is a reference model and source-presence guard, not Pine execution.

## ADR-036 — Shared LTF risk cap and continuation liquidity exits

**Status:** Implemented in the LTF entry scanner and documented with independent Python reference coverage. TradingView compilation and chart-runtime validation remain outstanding.

**Decision:** Apply a configurable maximum entry-to-stop price distance to every LTF entry plan. The default is 8 Forex pips; non-Forex instruments interpret the same setting in minimum ticks. This hard cap is combined with the existing maximum LTF-ATR stop-distance filter. The countertrend plan retains its immediate-p2 stop plus configurable 1.5-pip/tick buffer. Other LTF setups retain the parent-protected stop reference stored with the selected entry OB.

Both classes calculate TP1 at exactly 3R from selected entry and accepted stop. Countertrend final exit remains the nearest active, unconsumed opposing liquidity reference beyond TP1. For non-countertrend setups, the final exit must be an active opposing liquidity reference producing a configurable reward/risk multiple in the 10R–20R band by default. Search all active opposing references; ignore those below the minimum or above the maximum, and select the nearest qualifying level. No eligible final liquidity reference means the sequence remains structurally reportable but no entry price is accepted.

Valid plans may draw four retained horizontal levels (entry, stop, TP1, final liquidity). The bounded store retains at most 15 plans (60 lines); combined with up to 200 liquidity-reference lines, the planned line budget is 260/300. All four handles are deleted together during oldest-plan eviction.

**Consequences:** The plan is analytical and does not submit orders or enforce partial close, stop execution, trailing, time-based exits or guaranteed fill. The stated pip/tick cap constrains chart-price distance, not account-currency loss; spread, commissions, slippage and gaps may increase realized loss. The FX pip helper uses the quote-currency convention (JPY quote: 0.01; otherwise: 0.0001), while non-FX instruments use `syminfo.mintick`; symbol/provider conventions should be verified for unusual feeds.

**Validation:** tests/test_countertrend_scalp_targets.py covers countertrend p2 stops, outward tick rounding, Forex pip/tick sizing, configurable 8-pip risk cap for both entry classes, common 3R TP1, continuation 10R–20R liquidity selection, countertrend liquidity targeting beyond TP1, no-target rejection, and line-budget source guards. It is a Python reference model/source guard, not Pine execution.

## ADR-037 — Retire touched LTF FVG entry boundaries

**Status:** Implemented in the LTF entry scanner; reference-model and source-order tests added. TradingView compilation and chart-runtime validation remain outstanding.

**Decision:** An LTF first-leg FVG can supply the preferred entry candidate only while its entry-side boundary remains untouched after its own three-candle confirmation. For a bullish FVG, retire the candidate when a later source candle's low is at or below the FVG upper boundary. For a bearish FVG, retire it when a later source candle's high is at or above the FVG lower boundary. The creation candle cannot consume its own candidate. Remove the FVG's sequence, top and bottom from their parallel arrays together, newest-first, before detecting a new FVG and before evaluating a newly confirmed four-pivot pattern.

**Rationale:** The previous scanner retained every FVG boundary until bounded-history eviction. It could therefore report a boundary as a fresh entry price after price had already returned to and touched that boundary before the LTF two-leg confirmation. This is a stale candidate, not a fresh unfilled entry reference.

**Consequences:** This changes only preferred entry-candidate freshness. It does not change the sweep requirement, first-leg momentum, BOS-in-either-leg rule, four-pivot sequence, parent Option A/Option B qualification or selected parent entry-OB leg. If no untouched first-leg FVG remains or its stop distance fails, the existing parent entry-OB boundary fallback is unchanged; if that also fails, no entry price is reported.

**Validation:** `tests/test_ltf_fvg_entry_freshness.py` covers bullish/bearish boundary touch, exact-touch inclusion, creation-bar exclusion, preserving older untouched candidates, direction separation, parallel-array removal and source-order placement. These are reference-model/source guards, not Pine execution.

## ADR-038 — Five-slot configurable multi-timeframe modules (superseded by ADR-039 on 2026-12-02)

**Status:** Implemented in the Pine source on branch audit/multi-timeframe-slots; covered by independent Python contract tests and source guards. TradingView compilation and chart-runtime validation remain outstanding.

**Decision:** Provide five pre-built enable/timeframe slots for each supported MTF module rather than a single timeframe field. The modules are (1) HTF directional bias, (2) shared HTF liquidity/structure/FVG context, (3) LTF entry confirmation, and (4) LTF parent-leg FVG projection. Pine inputs cannot dynamically create additional settings rows, so this version exposes a fixed maximum of five slots; users enable each numbered slot and select its timeframe in Settings.

**HTF bias:** The five bias slots are independent confirmed requests. Every enabled slot must be valid, unique and strictly higher than the host chart. Duplicate comparison uses normalized timeframe seconds, not the input string, so aliases for the same duration are duplicates. A configuration with no enabled slot or any enabled invalid/duplicate slot fails closed. Strong global bias exists only when all enabled valid slots report the same non-neutral direction. Neutral, conflicting or unavailable (`na`) direction readings produce no strong directional bias. A complete ordered countertrend sweep/reclaim → opposing BOS/CHoCH → displacement sequence may be supplied by any one enabled HTF bias slot, but it can only be evaluated against an established global strong bias.

**HTF context:** Five slots share the selected source timeframe among liquidity, swing/internal structure and FVG context. Each slot has independent tracking and visibility by module. Repeated timeframe selections are allowed and preserve separate slot identities. The context request returns an HtfContext UDT instead of a large tuple.

**LTF entry confirmation:** Five scanners process the same qualified parent entry OB independently, each with its own source-time cursor, pivots, sweep/BOS/momentum/FVG histories, armed-parent state and last-confirmed-parent-OB ID. Enabled scanner timeframes must be unique and strictly lower than the host chart. Duplicate/equal/higher selections are diagnosed and that slot does not run. A signal from one scanner must not consume or overwrite another scanner's state. Dynamic alerts identify the slot and selected timeframe.

**LTF FVG projection:** Five independent source candidate ledgers each retain their own timeframe cursor, candidate arrays, mitigation state and slot identity. Enabled timeframes must be strictly lower than the host. Repeating a timeframe in more than one projection slot is allowed; the same source FVG remains separate slot records and uses the existing combined 30-zone cap and shared run-scoped projected-zone ID sequence.

**Resource budget:** The source has 18 request.security() and 10 request.security_lower_tf() call sites (28 maximum call sites/contexts before identical-context deduplication). The five HTF bias and five HTF context requests return HtfBiasResult/HtfContext UDT objects. The five entry tuples return six fields each and the five projection tuples return seven each: 65 tuple elements total. Eight prior-period reference requests remain scalar. The source retains 64 alertcondition() calls and 10 dynamic alert() call sites. The existing 390/400 box and 260/300 line budgets remain unchanged.

**Consequences:** A neutral or conflicting HTF bias consensus does not impose a directional countertrend gate; base Option A/Option B rules remain in force. A five-slot maximum is intentional in this version. Additional slots would require another explicit source change, a revised request-context budget and renewed validation. All enabled LTF scanners can confirm the same parent OB independently; duplicate entry timeframes are rejected to reduce duplicate confirmations. Projection slots may share a timeframe while retaining distinct lineage.

**Validation:** tests/test_multi_timeframe_slots.py covers strict LTF/HTF ordering, duplicate entry timeframe rejection, disabled-slot behaviour, HTF bias consensus, neutral/conflicting HTF readings, repeated projection timeframe slot identity and source wiring for all four five-slot modules. These are reference-model/source checks, not Pine execution. TradingView compilation, actual timeframe settings inspection, multi-scanner chart inspection, alert checks, realtime/reload comparison and request/execution-time stress testing remain required.

## ADR-039 — Three-slot MTF ceiling and shared LTF scanner engine

**Date:** 2026-12-02  
**Status:** Three-slot source and compact export implemented on `audit/multi-timeframe-slots` and merged into `main` by commit `34f904a`. GitHub Actions run [#47032892519](https://github.com/Flux-web3/Flux-Stretagy/actions/runs/47032892519) passed on commit `34f904a` (161 Python tests, static/resource audit and compact-export reproducibility check). These are repository-side checks, not Pine compilation. TradingView compilation and Vela save/compile validation remain outstanding.  
**Supersedes:** ADR-038's five-slot maximum. ADR-038 is retained as the historical implementation decision.

**Context:** Vela reports a 200,000-character maximum for one saved script. The original five-slot source was 478,306 characters. The updated three-slot/shared-scanner readable canonical source is 304,185 characters, a 174,121-character reduction (36.4%). The regenerated compact export is 180,058 characters, 19,942 below the stated Vela limit. It uses shortened internal identifiers and removes comments/blank lines; it preserves the `//@version=6` directive, string literals and built-in namespace members such as `ta.atr()` and `input.price()`. The builder also recognizes single-line function declarations and verifies a reverse-mapping round trip against the canonical source with comments/blank lines excluded.

**Decision:** Set the fixed maximum to three slots for all four configurable MTF modules:
1. HTF directional bias.
2. Shared HTF liquidity, swing/internal structure and FVG context.
3. LTF entry confirmation.
4. LTF parent-leg FVG projection.

Keep the existing per-slot enable switches, timeframe selection, strict HTF/LTF ordering, normalized-duration duplicate checks for bias/entry slots, neutral fail-closed HTF consensus, independent context/projection ledgers, repeated projection timeframe identity, parent-leg association, and alert attribution.

Refactor the three LTF entry scanners to use one shared `f_process_entry_scanner()` engine. Move the 12 shared first-leg parent-OB arrays used by that function before its definition; Pine functions cannot reference globals declared later. `tests/test_declaration_order.py` guards this declaration-order contract. Each slot has its own `LtfEntryScanner` UDT instance containing its own source cursor, pivots, sweep/BOS/momentum/FVG histories, armed-parent state, selected entry OB, and last-confirmed-parent-OB identity. Arrays are instantiated separately for each object. A slot's processing cannot mutate another slot's state. The scanner alert reports the runtime slot number and timeframe.

**Defaults:** HTF bias slot 1 remains enabled at 4h; slots 2–3 remain disabled at D/W. LTF entry slot 1 remains enabled at 1m; slots 2–3 remain disabled at 2m/3m. Existing default tracking choices for HTF context and LTF projection are retained for slots 1–3.

**Resource budget after refactor:** 14 `request.security()` call sites; 6 `request.security_lower_tf()` call sites; 39 lower-timeframe tuple elements (3 × 6 entry fields + 3 × 7 projection fields); 3 HTF bias UDT requests; 3 HTF context UDT requests; 64 `alertcondition()` calls; 6 dynamic `alert()` call sites. The configured drawing budgets remain 390/400 boxes and 260/300 lines.

**Compression and platform boundary:** The shared LTF processor is a structural code reduction, not a removal of LTF setup rules. The readable canonical Pine source remains the maintenance source. `pine/liquidity_structure_engine_vela.pine` is a generated, identifier-minified export for Vela; it is under the 200,000-character limit but must not be edited manually. Run `python scripts/build_vela_compact.py` after changing the canonical source and `python scripts/build_vela_compact.py --check` to verify the committed export. The round-trip check verifies token-level source preservation after alias expansion and comment/blank-line removal; it does not compile Pine or prove platform runtime equivalence.

**Validation:** Three-slot Python reference contracts, UDT state-isolation/source guards, static request/tuple/alert counts, lexical/delimiter checks, compact-export round-trip/reproducibility tests, and the full regression suite. GitHub Actions run [#47032892519](https://github.com/Flux-web3/Flux-Stretagy/actions/runs/47032892519) passed on commit `34f904a`: all 161 Python tests, static/resource guards and compact-export reproducibility checks passed. These checks do not compile Pine or prove runtime parity. TradingView Pine Editor compilation, Vela save/compile acceptance, chart inspection, alert delivery, history sufficiency, and historical/realtime/reload comparison remain required.

## ADR-040 — Vela/PineTS cross-runtime compatibility hardening

**Date:** 2026-12-03  
**Status:** Implemented on `fix/cross-runtime-pine-compatibility`; amended by ADR-041 (two further PineTS defects, current array/size figures). The branch includes static source guards and an offline PineTS 0.13.1 runtime smoke test. CI and platform results must be recorded separately; TradingView compilation and Vela chart execution are not yet verified.

**Context:** Vela's Pine addon executes Pine Script through PineTS, not TradingView's Pine runtime. PineTS's published language-coverage table currently marks `while` as unsupported. Its open issues also document tuple `request.security_lower_tf()` timestamp handling, repeated evaluation of `var` initializer expressions, and a failure case for `request.security()` calls inside timeframe-dependent `if` blocks. These differences can make a script fail in Vela even when the source is valid Pine v6. References: [Vela scripting engines](https://docs.luxalgo.com/vela/user/scripting-engines), [PineTS language coverage](https://docs.luxalgo.com/developers/pinets/language-coverage), [issue #337](https://github.com/LuxAlgo/PineTS/issues/337), [issue #425](https://github.com/LuxAlgo/PineTS/issues/425), [issue #503](https://github.com/LuxAlgo/PineTS/issues/503).

**Decision:** Keep TradingView Pine v6 as the canonical language and preserve the full strategy. Apply only the following runtime-compatibility transformations:

1. Replace all 29 `while` loops with bounded `for` loops. Array eviction still removes the exact number of excess records; the FVG range search uses a logarithmic iteration bound.
2. Cast `time` and `time_close` to integers in all six lower-timeframe request tuples.
3. Move the three HTF regime `request.security()` calls to top-level declarations. A disabled or invalid slot requests the chart timeframe as a neutral fallback; the existing enable, ordering, duplicate and consensus gates still prevent that fallback from contributing to HTF bias.
4. Declare 195 persistent arrays and three scanner UDTs with typed `na` values, then allocate them once under four `barstate.isfirst` blocks. This prevents repeated array construction while preserving persistent state and per-slot isolation.

No Option A/Option B predicate, sweep/BOS/momentum sequence, HTF regime/reversal gate, LTF entry qualification, stop/target rule, liquidity/FVG/breaker/mitigation lifecycle, timeframe setting, alert condition, dynamic alert or drawing budget is intentionally removed or relaxed.

**Build and test rules:** The readable source remains authoritative. Regenerate `pine/liquidity_structure_engine_vela.pine` with `python scripts/build_vela_compact.py`; verify it with `--check`. The export is 186,450 characters (13,550 below the reported 200,000-character Vela limit). The static audit and compatibility regression suite guard the loop count, array initialization, scanner state, timestamp tuple casts, HTF request scope, request footprint and alert footprint. GitHub Actions additionally runs the canonical source on deterministic synthetic data with PineTS 0.13.1.

**Validation boundary:** A successful PineTS smoke test proves only that the tested source executes on that PineTS version and synthetic fixture. It does not prove Vela renderer/addon integration, TradingView compiler acceptance, broker-feed parity, alert delivery, historical/realtime equivalence, non-repainting behaviour or performance across the full chart history. Those remain separate release gates. If a runtime discrepancy appears, fix it without changing strategy rules and restart the complete source, export, regression and platform audit.

## ADR-041 — Branch reconciliation, PineTS runtime defects and two platform deliverables

> The TradingView deliverable described here (a copy of the canonical file) and the sizes quoted here were superseded by ADR-042.

**Date:** 2026-12-07  
**Status:** Implemented on `ccr-70b24faf-om38p3`. Static audit, 207 Python tests and offline PineTS 0.13.1 runs pass locally. **TradingView compilation and Vela chart execution are not verified.**

**Context:** The scripts did not run on TradingView or Vela, and fixes were spread across unmerged branches. A branch audit found: `fix/cross-runtime-pine-compatibility` (ADR-040) unmerged; the timestamp-cast branch already contained in it; and `audit/full-pinescript-review` holding lifecycle and retention corrections absent from the three-slot source. Running the ADR-040 source on PineTS 0.13.1 also failed. Two defects were found (they are not in PineTS's published coverage table):

1. A UDT-returning `request.security()` whose requested timeframe equals the chart timeframe (the neutral fallback used for disabled HTF slots) returns `na` in PineTS. Reading a field of that `na` object raises a runtime error.
2. An explicit negative loop step (`for i = a to b by -1`) is mis-transpiled: the loop increments, giving out-of-bounds indices or non-termination; `0 to 0 by -1` also never ends. An implicit descending loop (`for i = a to b` with `a > b`) works and is equivalent Pine.

A third difference was found while porting: PineTS treats the session end as exclusive in `time_close(timeframe, session, tz)`, so the last chart candle of every session returns `na`; TradingView returns its close.

**Decision:**

1. **Runtime fixes (no rule change):** each HTF context request is read into `htfNRaw`, and `htfNData = na(htfNRaw) ? HtfContext.new() : htfNRaw` supplies an all-`na` object for downstream validity gates. All 20 `by -1` loops became implicit descending loops; each was confirmed guarded so that start ≥ end. A regression test forbids negative explicit steps.
2. **Ported `audit/full-pinescript-review` corrections**, rewritten for the three-slot UDT scanner, bounded `for` loops and first-bar array allocation:
   - HTF bias: a same-candle wick-and-reclaim is a sweep and is classified before BOS/CHoCH, so it cannot flip bias or refresh BOS evidence.
   - Parent BOS: the capped break-bar arrays (`maxBreakMemory`) are replaced by `ta.barssince()` of the swing/internal BOS event sampled at each leg's endpoint (age ≤ leg span ⇔ a BOS inside the leg). This is equivalent without event-count eviction; the dead input is removed.
   - Parent anchor: a per-direction Intermediate/Long-term sweep ledger independent of the 50-zone drawing cap; each confirmed pivot stores the sweep valid at its own bar, and is marked terminal if that sweep later invalidates or expires. The same class definition as before is used (PDH/PDL intermediate; PW/PM/52W long-term).
   - Entry OB: retrospective expiry applies only to an unresolved block; in the live lifecycle, expiry takes priority over a late touch or invalidation.
   - Mitigation source: retrospective post-target invalidation honours `blockBreakRule`; stored pivot history auto-expands to the larger of the equal-pool lookback and origin scan (≤ 5,000).
   - LTF scanner: fixed 50/200 event caps replaced by age-based eviction (pattern span plus pivot delay; sweeps additionally the sweep-age window); sweep age is measured at p0, not at p3 confirmation.
   - Sessions: only chart candles fully inside a session are aggregated, with a one-time misalignment label. Containment is computed from the session string (minutes-of-day arithmetic), **not** from `time_close(session)`, because of the PineTS end-boundary difference above.
3. **Dead code removed** (no behaviour change): 44 never-read slot 2/3 scanner arrays superseded by the `LtfEntryScanner` UDT, empty slot 4/5 remnants, 12 HTF slot 4/5 inputs that appeared in Settings but had no effect, and unused flags. Persistent arrays: 195 → 161 (−44 dead, −4 break-bar, +14 anchor ledger/lineage). Inputs: 194 → 181. Request, alert and drawing footprints are unchanged (14 / 6 / 64 / 6).
4. **Two deliverables from one source:** `scripts/build_vela_compact.py` writes `pine/liquidity_structure_engine_tradingview.pine` (verbatim canonical source, 318,279 characters) and `pine/liquidity_structure_engine_vela.pine` (minified, 185,526 characters, 14,474 below Vela's reported 200,000-character limit). `--check` fails if either is stale. TradingView's binding size limit is compiled IL tokens (documented as 100,256), which identifier length and comments do not affect, so the TradingView file is not minified. The CI PineTS smoke test now runs both files.

**Consequences and risks:** A setup can now be rejected because its first pivot's anchor sweep later invalidated, where the old code could silently fall back to an older sweep; this follows the audited rule. Session extremes on charts whose bars straddle session boundaries now exclude the straddling candle (previously included). PineTS memory grows by about 3 MB per chart bar, mostly from lower-timeframe requests: 3,000 15-minute bars exhausted 8 GB in a local Node run. On Vela, keep unused LTF slots disabled and load moderate history. The TradingView token count, the reported removal of the 550-local-scope limit (645 block-introducing constructs counted), execution time and object budgets remain unverified until compiled in the Pine Editor.


## ADR-042 — TradingView deliverable becomes an indicator plus a generated core library (CE10117)

**Date:** 2026-12-26  
**Status:** Implemented on `fix/pine-compiler-recovery`. (A fallback pair, added on 2026-12-27, is described under Consequences.) Generated outputs, structural round-trip tests and PineTS 0.13.1 runtime equivalence pass. **Native TradingView compilation is not verified:** the library must first be published (privately is sufficient) from the user's TradingView account.

**Context:** TradingView rejects the single-file indicator with CE10117: 134,860 compiled tokens (reported at `d320953`), then 127,953 after the in-script context refactors, against a 100,256 limit. A lexical token count of the source tracks those two reports closely: 42,678 and 40,243 lexical tokens, or 3.16 and 3.18 IL tokens per lexical token. This assumes the 127,953 report was taken on the head-equivalent source. A normalized duplicate scan, mapping bull/bear, high/low, top/bottom and slot digits, finds at most about 6,600 of 40,243 lexical tokens in repeated code. In-script deduplication therefore cannot remove the roughly 25% needed without removing features. The official Limitations page documents two relevant facts. Libraries compile separately, and imported library code does not count toward the importing script's 100,256 tokens; the total across all imported libraries is capped at 1,000,000. Personal scripts saved in the Pine Editor may import private libraries.

**Decision:**

1. The canonical single-file source stays authoritative and unchanged. `scripts/build_tradingview_split.py` (called by `scripts/build_vela_compact.py`) deterministically generates the main build as two files:
   - `pine/liquidity_structure_engine_tradingview.pine`: the indicator.
   - `pine/liquidity_structure_engine_tradingview_core_library.pine`: library `LiquidityStructureEngineCore`, version 1, imported `as core`.
2. **What moves:**
   - Every UDT moves, as `export type`.
   - A function moves unless it calls `input.*` or `request.*`, or reads the history (`x[n]`) of a non-built-in global. The Pine manual documents that each parameter has its own history per call, and that this history is inconsistent if the call is not evaluated on every closing tick. The rule avoids that case.
   - The rule is conservative, not proven necessary. All three functions it retains are called on every bar, where the documented parameter history is consistent. Moving them is untested, not known to be wrong. (An earlier version of this ADR implied that moving them would change results.)
   - A function also stays if it calls a function that stays, because a library cannot call back into the indicator.
   - Result: 37 of 40 functions move. `f_analyze_first_leg`, `f_process_equal_liquidity_pools` and `f_process_double_leg` stay, because they read `engineAtr14[offset]` or `barsSince…ParentBos[offset]`.
3. **Globals become explicit leading parameters.** Each global that a moved function, or anything it calls, reads becomes a leading parameter with the global's declared type. Every call site passes the global itself.
   - Arrays, drawings and UDT objects are the same references, so their mutations are unchanged.
   - Scalars are passed by value. This is equivalent because Pine functions cannot assign globals.
   - Leading placement keeps existing argument order intact.
4. **`f_add_label` is kept in both places.** It is called 49 times from the indicator, and each call would carry six injected arguments, which costs more than its body. So it stays as an identical indicator copy for indicator calls, and the library keeps its own copy for library callers. Both use the same `managedLabels` array.
5. **Nothing else changes.** Inputs, `var` state, `request.*` calls, alerts, alert conditions, outputs and every global statement stay in the indicator, in their original order.

**Evidence:**

- Structural tests in `tests/test_tradingview_library_split.py`:
  - Stripping `core.` and the injected leading arguments from the indicator reproduces the canonical global code exactly.
  - Every library function, with `export` and its injected parameters removed, equals its canonical body exactly.
  - Injected types match the declarations.
  - No injected global is ever read with history.
  - The library contains no `input.*`, `request.*` or outputs.
- PineTS 0.13.1 runtime: a dedicated CI step (`tests/tradingview_split_equivalence.mjs`, in its own process because a third full run in the smoke process exceeded the runner heap) runs the indicator with an import resolver for the library. It requires every label, line and box (coordinates, text, style and colours) to equal the canonical run. Additional local stress runs (multiple seeds, 5/15/60-minute charts, up to 900 bars, 280 labels) were identical. A deliberate one-token library mutation was detected.
- Lexical tokens: canonical 40,243; indicator 23,515; library 20,862. At the calibrated 3.18 ratio that is about 74,800 and 66,300 IL tokens, each under 100,256. **This is a proxy, not a compiler measurement.**

**Consequences and risks:**

1. **Publishing step.** The user must publish the library and replace `YOUR_TRADINGVIEW_USERNAME` in the import line.
   - Library publications are always open-source.
   - A *private* publication is not listed publicly and stays editable.
   - A public open-source script could not import a private library. This does not affect a personal indicator.
2. **Library-specific compiler rules are unverified by native compile.** These rules cannot be checked offline:
   - parameter qualifier inference;
   - very long parameter lists (106 on `f_emit_double_leg_setup`, 75 of them injected; no limit is documented);
   - drawing and alert behaviour inside library functions, including whether the indicator's `max_*_count` limits apply to them;
   - imported functions called inside `request.security()` that return imported types. Returning objects with fundamental fields is documented; doing so through an import is not;
   - whether the indicator's `max_bars_back=5000` covers dynamic built-in history offsets (`high[offset]`) read inside library functions.

   If TradingView raises any of these, extend the generator's "stay in indicator" rule rather than hand-editing outputs. Keeping the five functions with dynamic built-in history offsets in the indicator was measured as well: `f_scan_first_leg`, `f_process_pending_mitigation_targets`, `f_second_leg_extreme_protected`, `f_emit_double_leg_setup` and `f_confirmed_htf_context`. That is now the committed **fallback build** (`..._tradingview_fallback.pine` and `..._tradingview_fallback_core_library.pine`): 26,818 lexical tokens for the indicator, a proxy of about 85,300 IL.
   - It uses the same library title and imports version 2, so publishing it as an update leaves version 1 and the main indicator untouched. TradingView assigns the number; the import must match what it shows.
   - Its library exports `f_fallback_build_marker`, which only the fallback indicator calls. Pairing either indicator with the other library therefore leaves a missing function, which should fail to compile rather than run silently.
   - Owner steps are in `docs/TRADINGVIEW_TEST_GUIDE.md`.
3. **Vela is unaffected.** It continues to use the self-contained minified export from the canonical source.


## ADR-043 — The lower-timeframe entry scanner never arms (defect found, fix not applied)

**Date:** 2026-12-27  
**Status:** **Open, needs an owner decision.** No strategy code was changed.

**Finding:** `f_process_entry_scanner` arms only when `candidateParentObId != scannerState.fLastConfirmedParentObId`. That field starts as `na` and is set only after a confirmation, which needs an armed scanner. The Pine manual states that `==`, `!=` and every other comparison return false when an operand is a variable holding `na`. The condition can therefore never become true, so no slot ever arms, and lower-timeframe confirmation labels, trade-plan levels and alerts never appear.

**Evidence:** The documented operator rule (Type system page, "na value"), and PineTS 0.13.1, which behaves the same way. On two synthetic paths (bullish and bearish) where price retests an open entry order block, the shipped source arms zero times. Adding only `na(scannerState.fLastConfirmedParentObId) or` before the comparison makes the same paths arm and confirm. It has not been observed on a TradingView chart, because the script has not compiled there. `origin/main` contains the same line; the library split did not introduce it.

**Proposed fix:** add that guard in the canonical source and regenerate. It is one line, but it turns on entry signals and alerts that have never run in any build, so it changes strategy output and needs owner approval and its own review.

**Until then:** `tests/tradingview_split_equivalence.mjs <build> scanner` asserts that the shipped source does not arm. It also applies the guard in memory to both the canonical and split sources and requires identical drawings, alerts and scanner state. The `scanner-paths` scenario does the same for slots 2 and 3, the scan timeout and forced scalp-only setups. Applying the fix will make the first assertion fail on purpose; update the test with it.
