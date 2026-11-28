# Validation Plan

## Execution status

The cases below are planned validation scenarios, not completed TradingView test evidence. The current source has received static review only. Every implemented case still requires Pine Editor compilation and TradingView Bar Replay before it can be marked passed.

## Structure — implemented, not replay-tested
- S-01: A swing pivot is confirmed only after the configured right-side bars.
- S-02: A wick crosses a swing high but closes below it; wick break only.
- S-03: A candle closes above a swing high; close-break event is distinct from wick event.
- S-04: Mirror S-02/S-03 for bearish breaks.
- S-05: An opposing break is classified as CHoCH under the current directional-state rules.
- S-06: Swing and internal directional states can differ without overwriting one another.
- S-07: Hiding swing annotations does not stop swing detection, double-leg qualification or alerts.
- S-08: Hiding internal annotations does not stop internal detection or alerts.
- S-09: Internal HH/HL/LH/LL classification and internal CHoCH remain independent of swing bias.
- S-10: Pivot, structure-break and alert events are committed only on chart-bar confirmation.
- S-11: With CHoCH labels hidden, CHoCH alerts and event classification remain correct and no CHoCH is relabelled as BOS.
- S-12: Wick/close CHoCH alerts match pre-event bias and direction.
- S-13: A swing candle wicks through both current swing references; no directional swing-wick event, bias change, BOS-history entry or breaker wick trigger occurs, and the swing ambiguity alert fires.
- S-14: Mirror S-13 for both current internal references and the internal ambiguity alert.
- S-15: If a two-sided wick candle also closes beyond a reference, the confirmed close-break is processed independently and can update only the corresponding structure-family bias.
- S-16: With swing/internal annotations hidden, two-sided wick detection remains active and its ambiguity alert is still available.
- S-17: Dedicated swing/internal BOS alerts cover bullish/bearish wick and close breaks separately and use the pre-event bias to exclude CHoCH.
- S-18: BOS alerts, CHoCH alerts and generic directional break alerts remain independently selectable; two-sided wick ambiguity does not trigger a directional wick BOS alert.
- S-19: Count all plot-producing calls, including `alertcondition()`; the script must remain below TradingView's 64 plot-count ceiling after future alert and visual additions.

## Double legs and leg-specific FVGs — implemented, not replay-tested unless marked pending
- D-01: Bullish low → high → higher low → higher high sequence.
- D-02: Bearish high → low → lower high → lower low inverse sequence.
- D-03: A qualifying bullish swing or internal BOS in the first directional leg satisfies Option A's BOS condition only when its first-leg momentum and parent liquidity-anchor requirements also pass.
- D-04: A qualifying bullish swing or internal BOS in the second directional leg satisfies Option A's BOS condition when its first-leg momentum and parent liquidity-anchor requirements pass; Option B still requires its own second-leg momentum and BOS conditions.
- D-05: Mirror D-03/D-04 for bearish Option A patterns; Option B remains restricted to second-leg momentum plus second-leg BOS.
- D-06: A break occurring only in the intervening pullback does not qualify the pattern.
- D-07: The pattern confirms only after the fourth pivot is confirmed.
- D-08: A break after the fourth pivot candle but before its right-bar confirmation completes does not qualify that pattern.
- D-09: First-leg retracement is measured from the first impulse range to the third pivot; no second-leg retracement is output.
- D-10: The retracement default is 50% and updates with the user input.
- D-11: Simultaneous high and low pivot confirmation is not arbitrarily ordered into a four-pivot sequence.
- D-12: Pivot and break-event histories remain bounded.
- D-13: Option A scans its first leg for direction-matched FVGs; Option B additionally scans its second leg in a separate direction-matched array. Bullish setups retain bullish FVGs; bearish setups retain bearish FVGs.
- D-14: An FVG already at or beyond 50% mitigation before pattern confirmation is not retained as active.
- D-15: An active FVG is retained until its midpoint is reached, then removed from active tracking and emits a mitigation event.
- D-16: FVG scan length, validation age and active-zone count remain bounded.
- D-17: Hiding double-leg labels does not disable pattern detection or its confirmation alert.
- D-18: Hiding FVG drawings does not disable FVG tracking, midpoint mitigation or mitigation alerts.
- D-19: First-leg Option A and second-leg Option B FVG creation alerts occur on fourth-pivot parent setup confirmation, although each box is anchored to its historical gap candles.
- D-20: Parent-leg IDs are attached to first-leg zones. **Pending implementation.**
- D-21: Broader imbalance/displacement classification is distinguished from three-candle FVG detection. **Pending implementation.**
- D-22: Project parent-leg momentum zones to multiple user-selected lower timeframes without presenting interaction as a confirmed entry. **Pending implementation.** A single LTF entry-confirmation pass is covered separately by T-05 onward.
- D-23: A CHoCH-only event in either leg does not qualify a double-leg pattern when no BOS occurs.
- D-24: A matching internal BOS can supply BOS evidence without a swing BOS. For Option A, either directional leg can supply it; for Option B, only the second leg can supply it and the first leg must remain BOS-free. Mirror bullish and bearish cases.
- D-25: Bullish third pivot is strictly above the first low and below the first high; otherwise the bullish pattern is rejected.
- D-26: Bearish third pivot is strictly below the first high and above the first low; otherwise the bearish pattern is rejected.
- D-27: Bullish Option A qualifies when first-leg momentum is present and a matching BOS occurs only in leg one; no BOS in leg two is required.
- D-28: Bullish Option A qualifies when first-leg momentum is present and a matching BOS occurs only in leg two; no BOS in leg one is required.
- D-29: Mirror D-27 and D-28 for bearish Option A.
- D-30: Bullish Option B qualifies only when leg one has neither momentum nor BOS, leg two has both momentum and BOS, and the second-leg higher low remains protected.
- D-31: Bearish Option B qualifies only when leg one has neither momentum nor BOS, leg two has both momentum and BOS, and the second-leg lower high remains protected.
- D-32: Option B is rejected if the first leg contains BOS, even when the second leg also contains BOS and momentum.
- D-33: Option B is rejected if the second leg lacks BOS or lacks qualifying momentum.
- D-34: Option A entry OB is sourced from leg one; Option B entry OB is sourced from leg two. Labels and already-resolved lifecycle annotations must preserve that distinction.
- D-35: Option A and Option B can be independently enabled/disabled; disabling one path does not change the qualification rules of the other.
- D-36: Option B scans the second directional leg for separate FVGs; Option A does not acquire a second-leg momentum requirement.
- D-37: Option B second-leg FVGs are direction-matched, independently bounded, excluded if already midpoint-mitigated at confirmation, and tracked to their own 50% midpoint mitigation.
- D-38: Hiding Option B second-leg FVG drawings does not disable their lifecycle tracking or mitigation alerts.
- D-39: Option B's second-leg momentum and BOS must occur inside the second directional leg, not in the intervening pullback or after the confirmed fourth pivot.
- D-40: A parent Option B second-leg BOS does not change the Option A rule: Option A still qualifies with first-leg momentum and a BOS in either leg.
- D-41: FVG IDs are assigned monotonically by one shared run-scoped counter across first-leg and Option B second-leg zones; IDs remain aligned with the correct bounds, midpoint and direction arrays through eviction.

## Breaker lifecycle — implemented first pass, not replay-tested
- B-01: A breaker origin is not created until a qualifying structural break occurs.
- B-02: The qualified origin zone remains tracked before its later boundary break.
- B-03: Boundary break starts the opposite-side retest watch.
- B-04: A retest without BOS is separately annotated and alerted.
- B-05: Retest plus new-direction BOS is separately classified.
- B-06: Retest, no new-direction BOS, then breach of the newly created opposing extreme flags a potential resumption in the original direction.
- B-07: Automatic mode selects the full swing-pivot candle range when within the configured width.
- B-08: Automatic mode falls back to the nearest eligible opposing candle strictly after the swing pivot and before the structural break when the full range is too wide.
- B-09: Automatic mode with no distinct eligible opposing impulse candle rejects the oversized origin and creates no fallback block.
- B-10: Full-range-only mode retains the full range even when wider than the automatic threshold.
- B-11: Last-opposing-only mode finds the directionally opposing candle within the scan limit or reports failure.
- B-12: Both mode tracks full-range and last-opposing candidates independently, deduplicating a same-candle origin.
- B-13: Percent width uses originating-candle close as denominator; tick width uses `syminfo.mintick`.
- B-14: Internal breaks can qualify a breaker; same-bar swing/internal and wick/close triggers do not duplicate the same origin level.
- B-15: The active-block cap removes the oldest block and keeps every parallel state array aligned.
- B-16: An unbroken origin expires after more than its configured chart-bar age.
- B-17: A broken block expires after more than its retest-wait limit if no retest occurs.
- B-18: A retested setup expires after more than its post-retest limit if neither continuation nor failed-retest reversal occurs.
- B-19: Optional far-boundary reclaim invalidates a broken/retested setup and emits a distinct invalidation event.
- B-20: Invalidation is not classified as expiry or failed-retest reversal.
- B-21: Terminal blocks stop extending and are not processed again.
- B-22: Expiry/invalidation alerts occur on the transition bar; multiple matching blocks can share one bar-level alert condition.
- B-23: All three expiry windows count chart bars, not elapsed clock time or trading sessions.
- B-24: A block created on the current bar is not evaluated for boundary break or expiry on that same bar.
- B-25: Terminal states are excluded from all later expiry, invalidation, retest and BOS checks.
- B-26: A breaker source pivot older than the conservative history window is rejected with a dedicated alert and no out-of-buffer indexing.
- B-27: After retest, a new-direction CHoCH without a BOS does not resolve the setup as continuation.
- B-28: When far-boundary reclaim coincides with a failed-retest extreme break, invalidation takes precedence and the failed-reversal state is not emitted.
- B-29: When far-boundary reclaim coincides with a continuation BOS, invalidation takes precedence and the continuation state is not emitted.
- B-30: Every stored breaker receives a unique monotonically assigned ID, including full-range and last-opposing candidates created on the same bar.
- B-31: Breaker IDs remain aligned with all parallel state arrays through oldest-record eviction; IDs for surviving records do not change.
- B-32: Automatic fallback never reuses the wide swing-origin candle; when the only opposing candle is the pivot candle, the oversized origin is rejected.

## Mitigation blocks — implemented first pass, not replay-tested
- M-01: Queue a breaker target only after a qualified breaker transitions from boundary-broken to opposite-side retested.
- M-02: Queue a first-leg FVG or Option B second-leg FVG target when price reaches its 50% midpoint mitigation.
- M-03: Queue an actionable sweep-zone target when price reaches its configured mitigation depth; merely sweeping the reference level does not count as target-zone mitigation.
- M-04: Retain target ID, target type, target start/creation/break bar, target interaction bar and approach direction independently of target array indices.
- M-05: An upward approach requires a confirmed swing-low pivot; a downward approach requires a confirmed swing-high pivot.
- M-06: The selected source pivot candle must be strictly after the target start/creation/break bar and strictly before target mitigation/retest.
- M-07: When multiple matching pivots qualify, select the most recent pivot candle before target interaction.
- M-08: Source pivot must have been departed in the approach direction and not revisited before price reaches the target zone.
- M-09: Delay source-block creation until the pivot right-side confirmation window has completed; do not use a provisional pivot.
- M-10: Create the source block from the full OHLC range of the selected pivot candle and store a unique source ID plus target ID/type.
- M-11: If no confirmed eligible pivot exists in the causal interval, do not create a source block and emit the source-unavailable alert.
- M-12: Simultaneous swing-high and swing-low confirmations are not used as source pivots.
- M-13: The source block's ID and target ID/type remain linked even after the target reaches a terminal state or is evicted from its active arrays.
- M-14: A return into the source block's near boundary emits mitigation and ends its active extension.
- M-15: A break beyond the source block's far boundary invalidates it; invalidation takes precedence over mitigation on the same bar.
- M-16: An active source block expires after its configured chart-bar lifetime if neither mitigation nor invalidation occurs.
- M-17: Source-block detection and alerts continue when source-block drawings are hidden.
- M-18: Active source blocks are bounded by the configured cap; eviction removes the box and every parallel state entry together.
- M-19: Pending target interactions are bounded; overflow drops the oldest unresolved target and emits a dedicated overflow alert.
- M-20: Source box is anchored to the source pivot candle, but creation/alert occurs only after the pivot-confirmation wait.
- M-21: Every source-to-target label and record identifies both source ID and target type/ID; links never depend on mutable array positions.
- M-22: A single candle that both exits and re-enters the source pivot's full range before a confirmed departure is established is rejected as ambiguous; the engine does not invent intrabar ordering.
- M-23: The first valid retest of a selected Option A first-leg entry OB queues that entry OB as a mitigation target with its run-scoped target ID, `Entry OB` type, creation bar, retest bar and counter-approach direction.
- M-24: The first valid retest of a selected Option B second-leg entry OB queues that entry OB as a mitigation target with its run-scoped target ID and the same temporal/directional metadata.
- M-25: If an entry OB is invalidated and touched on the same chart bar, invalidation takes precedence and no mitigation target is queued.
- M-26: An entry OB cannot queue itself as mitigated on its creation/confirmation bar; the qualifying retest must occur on a later chart bar.
- M-27: A causal source pivot for an entry-OB target must be strictly after the entry OB creation bar and strictly before its first retest, with a confirmed pivot type matching the approach direction.
- M-28: The pending queue retains the entry-OB target ID/type after the target's active drawing record is removed or shifted; source linkage never depends on a mutable array index.

## Liquidity — implemented first pass, not replay-tested; extensions remain pending
- L-01: Confirmed intermediate- and long-term swing highs/lows are stored as eligible parent setup liquidity references.
- L-02: Previous day, week, month and rolling 52-week highs/lows are tracked from completed source periods without exposing an unfinished higher-timeframe candle.
- L-03: Taking PDH does not remove untouched PDL, and vice versa; each reference has independent state and ID.
- L-04: Asia, London and New York session opens, completed session highs/lows and dynamic London–New York overlap references use their configured IANA time zones, including seasonal daylight-saving transitions.
- L-05: Wick sweep/reclaim is distinct from wick break/hold and close breakout; a two-sided sweep of an open reference is classified as directionally ambiguous.
- L-06: A swept reference is marked consumed independently from the actionable sweep zone created by the event.
- L-07: The actionable zone remains visible after the reference is swept and is not deleted merely because the reference is consumed.
- L-08: The actionable zone resolves at its configured mitigation depth; a far-boundary break invalidates it, and chart-bar age can expire it.
- L-09: Displacement or matching BOS inside the configured follow-through window emits a separate confirmation event.
- L-10: Hiding liquidity reference lines or sweep-zone drawings does not disable event detection and lifecycle tracking.
- L-11: Standard session profile restores standard hours/days/IANA zones; Custom uses user-provided hours, days and time zones.
- L-12: Parent setup initiation accepts intermediate/long-term swing liquidity sweeps, not session opens/overlap references alone.
- L-13: Equal-high/low pools are created only from two confirmed same-side swing pivots within the configured lookback and ATR-fraction or tick tolerance.
- L-14: Active equal pools of the same term class, direction and nearby price are deduplicated; a consumed pool does not prevent a later new pool after new confirmed pivots.
- L-15: Equal pools default to Context only and do not initiate parent setups unless the user promotes their class to Intermediate or Long-term.
- L-16: Four user-positioned custom references preserve their chosen price, High/Low/Open direction, label and Context/Intermediate/Long-term class.
- L-17: Context-only custom references and custom Open references cannot initiate parent setups; explicitly promoted Intermediate/Long-term custom High/Low references can.
- L-18: Equal Low and custom Low sweeps can anchor bullish setups only when classified Intermediate/Long-term; Equal High and custom High sweeps mirror for bearish setups.
- L-19: Equal-pool creation alert fires once on the confirmation bar; hiding liquidity reference drawings does not disable equal-pool detection or alerting.
- L-20: The stored term class correctly recognises explicit swing, equal-pool and custom `Intermediate`/`Long-term` names as well as PDH/PDL and PWH/PWL period codes.
- L-21: A sweep of PDL/PDH, PWL/PWH, PML/PMH or 52WL/52WH can independently anchor the corresponding bullish/bearish parent two-leg setup when fresh under the anchor-age rule and not invalidated/expired; the actionable sweep zone may already be mitigated after the original grab.
- L-22: Session opens, completed session extremes and London–New York overlap levels can provide contextual liquidity, but cannot independently satisfy the parent intermediate/long-term sweep requirement.

## HTF liquidity projection and LTF entry confirmation implemented first pass; general MTF projection and annotation controls pending
- T-01: Users can select multiple timeframes.
- T-02: Confirmed HTF events appear only after the source HTF bar confirms.
- T-03: No lookahead leakage or historical/realtime mismatch is introduced.
- T-04: Per-timeframe visibility controls are independent.
- T-05: The configured LTF timeframe must be lower than or equal to the chart timeframe; invalid input is rejected and visibly reported.
- T-06: Available `request.security_lower_tf()` intrabars are processed in timestamp order, and each timestamp is processed only once across host-bar updates.
- T-07: LTF scanning arms only after the selected parent entry OB is reached; it stops when that parent OB is invalidated, expires or disappears from bounded storage.
- T-08: LTF confirmation requires a fresh short-term pivot sweep before or on the first pivot of a valid four-pivot two-leg sequence, first-leg LTF momentum and a short-term pivot-structure BOS in either LTF directional leg; BOS only in the intervening pullback is insufficient. LTF uses its own short-term pivot stream; it is not a separate swing/internal structure engine.
- T-09: Select the matching LTF FVG boundary when its stop distance is non-negative and within the configured LTF ATR threshold; otherwise use the parent OB boundary when that boundary meets the same threshold.
- T-10: If neither LTF FVG nor parent OB boundary meets the stop-distance threshold, report the sequence but do not display an entry price.
- T-11: LTF scan expires after the configured maximum number of processed intrabars and reports expiration.
- T-12: Multiple parent OBs do not cause the same LTF timestamp or same already-confirmed parent OB to trigger duplicate confirmation.
- T-13: The LTF request is capped at 100,000 intrabars and all available returned intrabars are processed; reduced history on a plan-limited dataset is reported as a data-availability constraint, not interpreted as a failed market setup.
- T-14: Each of the three HTF slots can be enabled/disabled independently and has its own source timeframe, line visibility and Context/Intermediate/Long-term classification.
- T-15: An HTF slot whose selected timeframe is equal to or lower than the chart timeframe is rejected with a visible diagnostic and creates no HTF liquidity reference.
- T-16: HTF pivots use only the latest confirmed source-timeframe values; a one-source-bar offset with `barmerge.lookahead_on` prevents developing values and future leakage.
- T-17: Each confirmed HTF pivot is registered once by source pivot timestamp; repeated chart bars carrying the same HTF value do not create duplicate liquidity levels.
- T-18: HTF lines begin on the chart bar where the confirmed source value becomes available; they are not back-plotted to imply earlier knowledge of the pivot.
- T-19: HTF liquidity classification defaults to Context only; explicitly promoting a slot to Intermediate/Long-term allows eligible high/low sweeps to qualify as parent anchors.
- T-20: Hiding an HTF slot's lines does not disable reference tracking, IDs or sweep detection; changing another slot does not alter it.
- T-21: Each HTF slot retrieves its pivot price/time tuple in one request; combined tuple elements and unique request contexts remain within TradingView limits.
- T-22: Each confirmed LTF short-term pivot may generate at most one wick-sweep event; a pivot already close-broken or swept cannot be reused for another sweep event.
- T-23: For each candidate pattern, select the most recent eligible sweep at or before its first pivot and within the configured age; a later sweep after the first pivot cannot overwrite the valid earlier sweep.
- T-24: Bullish and bearish sweep association is mirrored; no setup confirms without a direction-matched pre-leg sweep.
- T-25: The selected LTF FVG must be direction-matched and inside the first directional leg; choose the latest eligible first-leg FVG, and do not let a later second-leg FVG overwrite the candidate.
- T-26: If the selected first-leg FVG end boundary fails the stop-distance filter, use the parent entry-OB boundary only if it passes; if neither passes, show no entry price.
- T-27: LTF sweep histories are capped at 200 per direction; FVG sequence/top/bottom arrays are capped at 200 per direction and remain index-aligned during oldest-record eviction and parent-OB reset.
- T-28: LTF confirmation still accepts BOS in either directional leg, rejects pullback-only BOS, and mirrors the parent direction; the parent Option A/Option B BOS rules remain unchanged.
- T-29: Every qualifying LTF sequence emits a dynamic alert containing direction, parent Option A/Option B path and entry-OB ID, parent sweep ID and entry-filter outcome. A failed stop-distance filter reports that no entry price was accepted; it must not be represented as a valid entry.
- T-30: LTF alert is emitted only after the host chart bar confirms and available intrabars have been processed; it must not be documented as an intrabar real-time alert.
- T-31: Two distinct LTF parent-OB confirmations processed inside one host chart bar are not silently collapsed; dynamic messages remain associated with their own parent OB and sweep IDs.
- A-01: Annotation families have independent visibility controls.
- A-02: Supported text/style inputs update drawings without changing detection.
- A-03: Cleanup removes resolved automatic annotations.
- A-04: Preserved annotations survive cleanup.
- A-05: The maximum box configuration is bounded at 300 total: 80 breaker + 60 first-leg FVG + 60 Option B second-leg FVG + 20 mitigation + 50 actionable sweep + 30 entry OB; liquidity lines remain at or below 200 and managed labels at or below 280.
- A-06: Documentation does not promise native click-to-clone.
- A-07: All plot-generating calls, including `alertcondition()`, remain at or below TradingView's 64 plot-count limit. Current source has 63 alert conditions and one count of headroom.
- A-08: Request call sites and tuple outputs remain within TradingView's request limits; the current source uses 11 `request.security()` calls and one `request.security_lower_tf()` call, returning 18 combined tuple elements across requests.
- A-09: LTF history arrays remain bounded at 200 entries per direction for sweeps and FVG records; FVG sequence/top/bottom arrays are pushed, shifted and reset together. These arrays must not create additional drawing or plot counts.
- A-10: Run-scoped IDs for selected entry OBs, breaker blocks, mitigation sources, liquidity references, actionable sweep zones and FVG zones stay aligned with their parallel data arrays through eviction. First-leg and Option B second-leg FVGs share one monotonic counter and cannot collide. Mitigation links store target type plus ID, not an array index; no durability across script restarts is promised.
- A-11: Dynamic LTF confirmation uses one `alert()` call and must not increase the 63 `alertcondition()` plot counts. Future code must keep all plot-producing calls at or below 64.

## Release gate

A module is not release-complete until it compiles in TradingView, all applicable scenarios are replay-tested, confirmed/developing timing is inspected, repaint behaviour is checked, and object/runtime limits are exercised. Any discrepancy must be fixed in source and the complete audit restarted before marking a case passed.
