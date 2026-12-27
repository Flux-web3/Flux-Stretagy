# Validation Plan

## Execution status

The cases below are validation scenarios, not completed TradingView or Vela platform evidence. Premium Bar Replay is optional and is not a release prerequisite. Use the lanes below; never mark a Pine-runtime case passed solely because a Python reference model or independent Pine runtime passed.

## Premium-independent validation lanes

1. **Repository static audit:** `python scripts/static_audit.py` checks strings/delimiters, resource budgets and the PineTS compatibility invariants: no `while`, 161 matched lazy array initializers, three lazy scanner states, integer LTF timestamp tuples and top-level HTF bias requests. It is not a Pine parser or compiler.
2. **Compact Vela export:** `python scripts/build_vela_compact.py --check` verifies that the committed size-limited export is reproducible from the readable canonical source, under 200,000 characters, and passes the builder's identifier round-trip check. Regression tests cover collisions with built-in namespace members (such as `ta.atr()` and `input.price()`) and one-line function declarations. This is a lexical transformation check, not a Pine compiler.
3. **Python reference tests:** `python -m unittest discover -s tests -v` exercises independent models for mitigation, association, Option A/Option B qualification contracts and LTF projection-slot invariants. A passing model does not prove the Pine helper is equivalent.
4. **GitHub Actions:** the `Reference validation` workflow runs Python syntax checks, the static audit, the reproducibility check for all five generated files, all reference tests, the PineTS runtime smoke test and the main/fallback equivalence scenarios (SPL-05, SPL-13 to SPL-15). The smoke test executes the canonical source on deterministic synthetic EURUSD data through PineTS 0.13.1, the runtime family used by Vela-PineTS. A green workflow is not Vela UI validation or TradingView compilation.
5. **Independent Pine debugging:** Foresight may be used for Pine v5/v6 compilation, variable inspection and historical stepping after compatibility and matching intrabar data are verified. Record unsupported functions, data substitutions and discrepancies. Its runtime is not TradingView.
6. **TradingView Free:** compile the generated main build by following `docs/TRADINGVIEW_TEST_GUIDE.md` (the single canonical file exceeds the token limit), add it to ordinary charts, inspect completed historical output by scrolling across available history, and check runtime errors/resource behaviour. Premium Bar Replay is not required.
7. **Realtime/reload:** observe confirmed bars and alerts, record event timestamps/IDs, then compare the chart after reload. Account for TradingView's intrabar history allowance and provider-feed revisions.

The source-order regression test in `tests/test_declaration_order.py` checks that each of the 12 shared first-leg parent-OB arrays used by `f_process_entry_scanner()` is declared before the function. This specifically guards a Pine compile-time declaration-order requirement; it is not a replacement for compiling the complete script in Pine Editor.

Evidence must be labelled by lane: static, Python reference, independent runtime, TradingView compile, TradingView historical chart, or TradingView realtime/reload. Do not combine these into a single generic “tested” status.

## Structure — implemented, not yet target-runtime validated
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
- S-19: Count plot-producing call sites, including `alertcondition()`, as an early regression guard. The TradingView compiler remains authoritative because some series-valued plot arguments can consume additional plot counts; the actual script must remain within TradingView's 64 plot-count ceiling.

## Double legs and leg-specific FVGs — implemented, not yet target-runtime validated unless marked pending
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
- D-20: Every retained first-leg FVG zone stores the parent setup ID of the qualified Option A/Option B setup that created it; Option B second-leg FVG zones store the same parent setup ID as their parent setup. The ID remains aligned with each zone through bounded eviction and midpoint mitigation removal.
- D-21: Broader imbalance/displacement classification is distinguished from three-candle FVG detection. **Pending implementation.**
- D-22: Project the explicitly defined three-candle FVG family from three independent lower-timeframe streams onto the qualifying parent momentum leg. Implemented first pass; P-01–P-50 require TradingView compilation and chart-runtime inspection. Broader displacement-zone geometry remains pending. Three isolated LTF entry scanner states processed by one shared engine are covered separately by T-05 onward.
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
- D-42: Each newly confirmed bullish or bearish parent setup receives one unique, monotonically increasing parent setup ID; no ID is allocated for an unqualified/disabled setup or a repeated processing of the same confirmed pattern.
- D-43: Option A's selected first-leg entry OB and its first-leg FVG zones carry the same parent setup ID; Option B's selected second-leg entry OB and its second-leg FVG zones carry the same parent setup ID.
- D-44: The LTF scan-armed label, LTF confirmation label and dynamic LTF alert preserve the same parent setup ID as the selected parent entry OB.

The independent reference contract in `tests/test_parent_setup_paths.py` exercises the Option A/B qualification rules above and adds explicit negative checks for CHoCH-only substitution, BOS after parent confirmation, pullback-only BOS, missing parent sweep, path-specific entry-OB origin, independent path toggles and bullish/bearish symmetry. It is reference-model evidence, not Pine integration evidence.

## Breaker lifecycle — implemented first pass, not yet target-runtime validated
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

## Mitigation blocks — implemented first pass, not yet target-runtime validated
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
- M-29: The first retest of an entry OB or midpoint mitigation of a first-/second-leg FVG carries its parent setup ID through the pending queue and into the resolved mitigation-source record.
- M-30: Generic breaker and actionable sweep targets carry `na` as parent setup ID; a missing parent must not inherit the ID of a different setup.
- M-31: Parent setup IDs remain aligned with target ID/type metadata through pending-queue overflow, resolution/removal and active mitigation-source eviction.
- M-32: Source creation, mitigation, invalidation and expiry labels preserve the same parent setup ID where the target has one.

## Liquidity — implemented first pass, not yet target-runtime validated; extensions remain pending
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

## HTF liquidity, structure, FVG projection and LTF entry confirmation — first pass; generalized MTF overlays remain pending
- T-01: Users can select multiple timeframes.
- T-02: Confirmed HTF events appear only after the source HTF bar confirms.
- T-03: No lookahead leakage or historical/realtime mismatch is introduced.
- T-04: Per-timeframe visibility controls are independent.
- T-05: Each enabled LTF entry-scanner timeframe must be strictly lower than the chart timeframe; equal/higher input is rejected for that slot and visibly reported. Each enabled scanner timeframe must also be unique among enabled entry slots.
- T-06: Each enabled LTF entry scanner processes its own available request.security_lower_tf() intrabars in timestamp order and uses an independent source-time cursor; no scanner consumes another slot's cursor or state.
- T-07 (**currently fails, ADR-043: no scanner ever arms**; T-08 to T-54 scanner cases are blocked by it): Each LTF scanner arms only after the selected parent entry OB is reached; its scan stops when that parent OB is invalidated, expires or disappears from bounded storage.
- T-08: LTF confirmation requires a fresh short-term pivot sweep before or on the first pivot of a valid four-pivot two-leg sequence, first-leg LTF momentum and a short-term pivot-structure BOS in either LTF directional leg; BOS only in the intervening pullback is insufficient. LTF uses its own short-term pivot stream; it is not a separate swing/internal structure engine.
- T-09: Select the latest untouched matching LTF FVG boundary only when its stop distance is strictly positive and within both the LTF ATR threshold and hard stop cap; otherwise use the parent OB boundary when its stop distance is strictly positive and meets both limits.
- T-10: If neither LTF FVG nor parent OB boundary meets the stop-distance threshold, report the sequence but do not display an entry price.
- T-11: LTF scan expires after the configured maximum number of processed intrabars and reports expiration.
- T-12: Multiple parent OBs do not cause the same LTF timestamp or same already-confirmed parent OB to trigger duplicate confirmation.
- T-13: Each enabled LTF entry request is capped at 100,000 intrabars and all available intrabars are processed; reduced history on a plan-limited dataset is reported as a data-availability constraint, not interpreted as a failed market setup. Three entry streams and three projection streams must remain within request-context, tuple, history and execution-time limits.
- T-14: Each of the three HTF context slots has its own source timeframe and independent liquidity, structure and FVG tracking/visibility controls; liquidity term classification remains slot-specific and defaults to Context only.
- T-15: An HTF slot whose selected timeframe is equal to or lower than the chart timeframe is rejected with a visible diagnostic and creates no HTF liquidity, structure or FVG output.
- T-16: Every HTF context output (liquidity pivot, structure pivot/event and FVG fields) uses a one-source-bar offset with `barmerge.lookahead_on`; no developing source bar or future value is exposed.
- T-17: Each confirmed HTF pivot is registered once by source pivot timestamp; repeated chart bars carrying the same HTF value do not create duplicate liquidity levels.
- T-18: HTF lines begin on the chart bar where the confirmed source value becomes available; they are not back-plotted to imply earlier knowledge of the pivot.
- T-19: HTF liquidity classification defaults to Context only; explicitly promoting a slot to Intermediate/Long-term allows eligible high/low sweeps to qualify as parent anchors.
- T-20: Hiding an HTF slot's liquidity lines does not disable reference tracking, IDs or sweep detection; its separate structure/FVG visibility switches do not disable those modules' tracking, and changing another slot does not alter it.
- T-21: Each of the three HTF context slots retrieves one confirmed HtfContext UDT object containing structure/liquidity/FVG fields; each bias slot retrieves one HtfBiasResult UDT. The three six-field entry tuples plus three seven-field projection tuples use 39 tuple elements; eight prior-period references remain scalar. All 20 maximum request call sites stay within TradingView's request-context and tuple limits.
- T-22: Within each LTF scanner independently, a confirmed short-term pivot may generate at most one wick-sweep event; a pivot already close-broken or swept cannot be reused for another sweep event.
- T-23: For each candidate pattern, select the most recent eligible sweep at or before its first pivot and within the configured age; a later sweep after the first pivot cannot overwrite the valid earlier sweep.
- T-24: Bullish and bearish sweep association is mirrored; no setup confirms without a direction-matched pre-leg sweep.
- T-25: The selected LTF FVG must be direction-matched and inside the first directional leg; choose the latest eligible first-leg FVG, and do not let a later second-leg FVG overwrite the candidate.
- T-26: If the selected first-leg FVG end boundary fails the stop-distance filter, use the parent entry-OB boundary only if it passes; if neither passes, show no entry price.
- T-27: Each LTF scanner's sweep histories are capped at 200 per direction; its FVG sequence/top/bottom arrays are capped at 200 per direction and remain index-aligned during oldest-record eviction and parent-OB reset.
- T-28: LTF confirmation still accepts BOS in either directional leg, rejects pullback-only BOS, and mirrors the parent direction; the parent Option A/Option B BOS rules remain unchanged.
- T-29: Every qualifying LTF sequence from any enabled scanner emits a dynamic alert containing scanner slot/timeframe, direction, parent Option A/Option B path and entry-OB ID, parent sweep ID and entry-filter outcome. A failed stop-distance filter reports that no entry price was accepted.
- T-30: LTF alert is emitted only after the host chart bar confirms and available intrabars have been processed; it must not be documented as an intrabar real-time alert.
- T-31: Two distinct LTF parent-OB confirmations processed inside one host chart bar are not silently collapsed; dynamic messages remain associated with their own parent setup, parent OB and sweep IDs.
- T-32: The parent setup ID in the scan-armed label, confirmation label and dynamic alert matches the parent setup ID stored with the selected entry OB.
- T-33: A sweep on the current LTF source candle is evaluated against the previously confirmed pivot before a pivot confirmed by that same candle replaces it.
- T-34: A close-BOS on the current LTF source candle is evaluated against the previously confirmed pivot before a same-candle newly confirmed pivot is installed.
- T-35: A pivot confirmed by the current LTF source candle is not eligible for a sweep or break until a subsequent source candle; replacing it resets only the new pivot's consumed/broken flags.
- T-36: A bullish first-leg LTF FVG entry candidate is retired when any later source candle's low touches or crosses its upper/entry boundary; the creation candle cannot consume its own candidate.
- T-37: A bearish first-leg LTF FVG entry candidate is retired when any later source candle's high touches or crosses its lower/entry boundary; the creation candle cannot consume its own candidate.
- T-38: Retiring a touched LTF FVG candidate removes its sequence, top and bottom entries at the same index; older untouched candidates retain order and remain eligible.
- T-39: Pattern selection chooses the latest remaining untouched, direction-matched FVG inside the first LTF leg. A touched candidate cannot be reused after later confirmation.
- T-40: When all first-leg FVG candidates have been touched or none qualifies, the parent entry-OB boundary remains the fallback; when neither boundary passes the stop-distance filter, no entry price is accepted.
- T-50: Disabling the HTF regime filter disables its three bias request streams; enabled HTF bias slots alone contribute to validation and consensus.
- T-51: A disabled HTF context slot or a slot with all three HTF submodules disabled uses the safe chart-timeframe request fallback and produces no HTF context records.
- T-52: A disabled or invalid LTF projection slot uses the safe chart-timeframe request fallback and does not process chart-timeframe data as an LTF projection.
- T-53: A disabled or invalid LTF entry scanner uses the safe chart-timeframe request fallback and does not arm, process or emit LTF confirmations.
- T-54: Every scanner's dynamic alert uses its own matching slot number/timeframe and its own parent setup/OB/sweep identifiers.
- T-55: Enabled LTF entry slots are compared by normalized timeframe duration, so aliases representing the same number of seconds (for example, 60 minutes and 1 hour) cannot create duplicate scanners.
- T-56: Enabled HTF bias slots are compared by normalized timeframe duration; equivalent aliases cannot create duplicate bias requests.
- T-57: An enabled, otherwise-valid HTF bias slot whose confirmed result is unavailable (`na`) is treated as neutral/ambiguous and cannot establish or poison a directional consensus.
## Three-slot multi-timeframe configuration and shared scanner engine — source implementation, TradingView validation pending

- T-41: Each of three LTF entry-scanner slots has an independent enable switch, timeframe setting and lower-timeframe validation. Each maps to its own persistent `LtfEntryScanner` UDT object and calls the same shared processor; state cannot leak between scanner objects.
- T-42: Every enabled LTF entry timeframe is strictly below the chart timeframe and unique among enabled entry slots. Equal/higher/duplicate selections are rejected for that slot with a visible diagnostic; a disabled slot does not reserve its timeframe.
- T-43: Each enabled HTF bias slot is strictly above the chart timeframe and unique. A missing/invalid/duplicate enabled slot fails the configuration closed; no enabled slot is also invalid.
- T-44: Strong global HTF direction exists only when every enabled valid HTF bias slot has returned data and every slot returns the same non-neutral direction. A missing UDT result, `na`, neutral or conflicting reading produces no strong directional bias and does not create a countertrend gate.
- T-45: A complete chronological countertrend sweep/reclaim → opposing BOS/CHoCH → displacement sequence from one valid enabled HTF bias slot may qualify only against an established global strong opposite bias; evidence from separate slots must not be spliced together.
- T-46: Three HTF context slots each preserve separate liquidity, swing/internal structure and FVG tracking/visibility, source timestamps and slot identity. Repeated source timeframe selections remain distinct slot records.
- T-47: Three LTF projection slots each have independent ordered source ledgers, candidate mitigation state and parent-leg association. Repeated source timeframe selections remain separate slots and zone records.
- T-48: Each LTF scanner alert identifies its own slot number/timeframe, parent setup/entry OB/sweep lineage and complete trade-plan outcome; a scanner cannot emit another slot's configured timeframe or state.
- T-49: All four MTF modules expose three pre-built timeframe slots in Settings; no dynamically created input-row control is promised. Slots 2–3 can be enabled by the user without editing Pine source.
- T-58: One shared LTF scanner processor preserves the qualification, sweep, BOS, momentum, freshness, risk and alert rules for all three UDT state instances; each instance retains independent histories and parent identity.
## HTF structure projection — implemented first pass, not yet target-runtime validated
- H-01: A slot processes HTF structure only when its selected timeframe is strictly greater than the chart timeframe; equal/lower selections produce a visible diagnostic and no HTF events.
- H-02: HTF 1 through HTF 3 structure tracking can be enabled/disabled independently; changing one slot does not alter the other slots' state.
- H-03: The shared HTF swing pivot input controls source swing sensitivity; internal pivot length is max(1, floor(swing length / 2)) within each requested HTF context.
- H-04: Swing high pivots classify as SH/HH/LH by comparison with the prior confirmed swing high; swing lows classify as SL/HL/LL by comparison with the prior confirmed swing low.
- H-05: Internal high/low pivots receive the matching iSH/iHH/iLH and iSL/iHL/iLL classifications from their own prior confirmed internal pivots.
- H-06: Each slot labels a confirmed pivot only once by its source pivot timestamp even though the requested value repeats across chart bars.
- H-07: A first qualifying swing wick break emits the directionally correct BOS/CHoCH from the pre-event swing bias and is not repeatedly emitted for the same pivot reference.
- H-08: Swing close breaks are distinguished from wick breaks and are classified using the pre-event swing bias.
- H-09: An opposing swing wick/close break is classified as CHoCH, not BOS; hiding CHoCH labels does not change its event mask or alert text.
- H-10: Internal wick/close breaks use a separate internal bias and pivot stream; they do not borrow or overwrite swing bias.
- H-11: If one HTF candle wicks through both current swing references or both current internal references, that family emits ambiguity and no directional wick classification or bias change.
- H-12: A confirmed close break on the same candle as a two-sided wick ambiguity is processed independently and can update the relevant structure-family bias.
- H-13: HTF structure output uses the previous confirmed source bar and `barmerge.lookahead_on`; historical and realtime processing do not expose the still-forming HTF candle.
- H-14: A newly confirmed HTF pivot/event is drawn on the first confirmed host-chart bar where it becomes available, not back-plotted to the original pivot candle as if known then.
- H-15: Hiding a slot's pivot or BOS/CHoCH labels does not stop its detection; the global HTF structure alert switch controls dynamic structure alert inclusion independently of label visibility.
- H-16: Multiple swing/internal events, including events from multiple HTF slots, arriving on one confirmed host-chart bar are aggregated with their slot/timeframe labels and are not silently dropped.

## HTF FVG context projection — implemented first pass, not yet target-runtime validated
- F-01: A bullish HTF FVG is created only when the source-timeframe current low is strictly above the high two source candles earlier; its bounds are current low (top) and two-bars-earlier high (bottom).
- F-02: A bearish HTF FVG is created only when the source-timeframe low two candles earlier is strictly above the current high; its bounds are two-bars-earlier low (top) and current high (bottom).
- F-03: A source candle that meets neither three-candle condition creates no FVG event, ID, box, label or creation alert.
- F-04: Gap detection uses source HTF OHLC inside the selected HTF request context, not chart-timeframe candles or a mixed-timeframe approximation.
- F-05: An HTF FVG is exposed only after the third source candle has closed; its tuple fields use the one-source-bar offset with `barmerge.lookahead_on`.
- F-06: The zone is anchored to the first of the three source candles, but its label/alert is emitted only on the confirmed host-chart bar where the confirmed source result becomes available.
- F-07: A selected timeframe equal to or lower than the chart timeframe creates no HTF FVG zone, even though the safe request fallback evaluates on the chart timeframe.
- F-08: Each slot's FVG tracking and zone visibility are independent; turning a slot off does not change the other slots' FVG records.
- F-09: Hiding an HTF FVG box renders it transparently but retains its active ID, bounds, midpoint and lifecycle tracking.
- F-10: HTF FVG IDs use one monotonically increasing run-scoped counter shared across all slots; IDs remain aligned to their zone records through eviction/removal and are not durable across reloads.
- F-11: A bullish zone mitigates at 50% when a later eligible host bar reaches or crosses its midpoint downward; a bearish zone mirrors this with an upward midpoint touch.
- F-12: If a host-chart candle opens before the source FVG confirmation time, its full OHLC range is not used to infer post-creation mitigation; processing resumes on a later eligible host bar.
- F-13: Midpoint mitigation removes the zone box and all eight companion-array entries together, iterating from the last array index downward.
- F-14: The combined HTF FVG cap applies across all three slots; oldest-zone eviction deletes its box and shifts all eight companion arrays without renumbering surviving IDs.
- F-15: Each slot deduplicates its own FVG event by source confirmation timestamp; two slots intentionally configured to the same source timeframe remain separate slot records.
- F-16: Creation and mitigation dynamic alerts include slot, source timeframe, direction and run-scoped zone ID; creation includes bounds/source time, while mitigation identifies the midpoint.
- F-17: HTF FVG zones are context-only: they do not receive parent setup IDs, alter Option A/Option B setup qualification or enter the causal mitigation-target queue.

- A-01: Annotation families have independent visibility controls.
- A-02: Supported text/style inputs update drawings without changing detection.
- A-03: Cleanup removes resolved automatic annotations.
- A-04: Preserved annotations survive cleanup.
- A-05: The maximum configured box budget is 390: 80 breaker + 60 first-leg FVG + 60 Option B second-leg FVG + 20 mitigation + 50 actionable sweep + 30 entry OB + 60 combined HTF FVG + 30 projected LTF FVG zones. The source declaration is 400 boxes, leaving 10 headroom. The maximum line budget is 260/300: 200 liquidity-reference lines plus 15 retained LTF trade plans × four entry/stop/TP1/final-target lines. Managed labels remain capped at 280.
- A-06: Documentation does not promise native click-to-clone.
- A-07: The current Pine source has 64 `alertcondition()` calls and zero remaining plot-count capacity; it has no other plot-producing calls. Any additional `alertcondition()` or plot-producing call requires removing/consolidating existing conditions and checking the actual plot count in TradingView.
- A-08: Request contexts remain within TradingView's request limits; the current source has 14 request.security() and 6 request.security_lower_tf() call sites (20 maximum, before identical-context deduplication), three HTF bias UDT requests, three HTF context UDT requests, 39 tuple fields across three six-field entry streams and three seven-field projection streams, plus eight scalar prior-period requests.
- A-09: LTF history arrays remain bounded at 200 entries per direction for sweeps and FVG records; FVG sequence/top/bottom arrays are pushed, shifted and reset together. These arrays must not create additional drawing or plot counts.
- A-10: Run-scoped IDs for selected entry OBs, breaker blocks, mitigation sources, liquidity references, actionable sweep zones and FVG zones stay aligned with their parallel data arrays through eviction. First-leg and Option B second-leg FVGs share one monotonic counter and cannot collide. Mitigation links store target type plus ID, not an array index; no durability across script restarts is promised.
- A-11: Six dynamic `alert()` call sites cover HTF context, countertrend scalp-only classification, LTF entry confirmation and projected LTF FVG lifecycle events. Create alerts for these dynamic messages with TradingView's **Any alert() function call** condition. These dynamic calls do not add plot counts; future `alertcondition()` and plot-producing additions must preserve the 64-count platform limit.
- A-12: Parent setup ID arrays for FVG zones and selected entry OBs remain aligned through insertion, FVG midpoint removal and bounded eviction. The pending queue and source-block records retain parent IDs in lockstep with target IDs/types.
- A-13: The 390-box worst-case configured total remains below the 400-box declaration: 80 breaker + 60 first-leg FVG + 60 Option B second-leg FVG + 20 mitigation source + 50 actionable sweep + 30 entry OB + 60 combined HTF FVG + 30 projected LTF FVG.
- A-14: The three-slot source has 14 request.security() and 6 request.security_lower_tf() call sites; the six HTF calls return UDT objects and are not large tuples; three six-field entry streams plus three seven-field projection streams use 39 tuple elements, with eight additional scalar prior-period requests.
- A-15: The source remains at 64 alertcondition() plot counts and 6 dynamic alert() call sites; dynamic alert() calls do not add plot counts.
- A-16: All nine HTF FVG arrays (box handle plus ID, slot, direction, top, bottom, midpoint, host creation bar and source confirmation time) remain aligned during insertion, oldest-record eviction and midpoint removal.
- A-17: `max_lines_count` remains 300 and must cover at least 260 planned lines: at most 200 active liquidity-reference lines plus four lines for each of 15 retained LTF entry plans; plan-line eviction removes all four handles together.

## Independent lower-timeframe parent-leg FVG projection — implemented, not TradingView-validated
- P-01: LTF projection slots 1, 2 and 3 can each be enabled/disabled independently; changing one slot does not change another slot's configuration or records.
- P-02: Each slot has its own timeframe and visibility control; the same timeframe selected in two slots creates independent slot records and IDs.
- P-03: A selected projection timeframe strictly lower than the chart timeframe is accepted; equal or higher selections show a diagnostic and produce no projection.
- P-04: Invalid projection timeframes do not fall back to chart-timeframe candles and do not silently become HTF requests.
- P-05: Each stream uses `request.security_lower_tf()` and receives ordered source intrabar timestamps/OHLC/ATR; it does not use a single-sample `request.security()` call for LTF detection.
- P-06: Every source intrabar timestamp is processed once, in chronological order, including multiple intrabars within one host chart bar.
- P-07: Bullish FVG uses strict source LTF `low > high[2]`; equality creates no zone.
- P-08: Bearish FVG uses strict source LTF `low[2] > high`; equality creates no zone.
- P-09: LTF FVG detection is performed entirely on the requested source timeframe; chart-timeframe OHLC must not be mixed into the three-candle definition.
- P-10: An FVG is associated with Option A only when its first, middle and confirmation candles are all contained within the Option A first-leg interval.
- P-11: An FVG is associated with Option B only when its full three-candle interval is contained within the Option B second-leg interval; first-leg non-momentum is preserved.
- P-12: An FVG that only partially overlaps a qualifying leg is not associated with that parent setup.
- P-13: A projected FVG receives its parent setup ID only after the parent setup confirms; projection cannot create or qualify a parent setup.
- P-14: An LTF FVG already midpoint-mitigated before parent setup confirmation is excluded at association time.
- P-15: A projected active zone is mitigated at the existing 50% midpoint rule; bullish and bearish directions mirror correctly.
- P-16: Hiding a projected zone does not disable detection, parent association, ID allocation or mitigation tracking.
- P-17: Zone boxes use source-time coordinates and remain correctly anchored across chart timeframe changes/reloads; no bar-index conversion drift is introduced.
- P-18: The combined cap of 30 projected zones applies across all three slots; oldest-record eviction deletes its box and shifts every companion array in lockstep.
- P-19: Projected-zone IDs are monotonic and run-scoped across slots; they are not promised to survive reloads.
- P-20: Deduplication uses slot + source confirmation timestamp + parent setup ID; overlapping parent setups retain distinct lineage records where applicable.
- P-21: Dynamic creation/mitigation alerts identify slot, timeframe, direction, zone ID, parent setup ID, bounds and source timestamps, and emit only on confirmed host-chart bars.
- P-22: Projected FVG alerts do not alter the existing LTF entry-confirmation alert or claim that a trade was executed.
- P-23: Existing Option A/Option B qualification, entry-OB selection, parent sweep requirement and protected Option B extreme remain unchanged.
- P-24: Displacement candle-body/ATR evidence is not converted into a drawable zone until zone bounds and lifecycle semantics are defined.
- P-25: Static source audit confirms 14 request.security() and 6 request.security_lower_tf() call sites, 39 LTF tuple elements (three six-field entry streams plus three seven-field projection streams), six HTF UDT requests and a configured 390/400 worst-case box budget. The repository static audit guards selected lexical and resource invariants; TradingView compilation and chart execution remain required.
- P-26: The candidate-ledger input tooltip discloses that lower-timeframe intrabar availability is plan-limited and that `calc_bars_count=100000` is not a guarantee of complete history; the bounded ledger does not imply unlimited coverage.
- P-27: Timestamp deduplication prevents duplicate processing but does not claim immutable provider intrabars; historical/realtime/reload differences are disclosed and checked through chart inspection and live/reload comparison.

## Release gate

A module is not release-complete until it compiles in TradingView, applicable deterministic reference scenarios pass, actual historical chart output and confirmed/developing timing are inspected, realtime/reload behaviour is checked, and object/runtime limits are exercised. Compatible independent replay may supplement these checks; Premium Bar Replay is not mandatory. Any discrepancy must be fixed in source and the complete audit restarted before marking a case passed.

- P-28: Each LTF projection stream returns source time_close in addition to time and OHLC/ATR; the full three-candle interval is checked without synthesizing candle close time from nominal timeframe duration.
- P-29: A bounded per-slot candidate ledger retains source FVGs from formation until parent association or explicit eviction; a parent setup confirmed after the source candles can still associate the eligible candidate.
- P-30: Candidate mitigation is tracked only after the third source candle confirms; a candidate that reaches its 50% midpoint before parent setup confirmation is excluded, while a candidate not yet mitigated remains eligible for association.

- P-31: Each of the three projection slots has independent tracking and timeframe settings; disabling one slot does not stop the other slots from processing.
- P-32: Each slot rejects an equal or higher timeframe and does not silently use host-chart bars as a substitute.
- P-33: Repeated source timestamps are processed once per slot, and source candles are consumed in chronological order across host bars.
- P-34: Strict bullish and bearish three-candle FVG inequalities are applied independently in each slot; equal boundaries do not create candidates.
- P-35: Candidate ledger eviction shifts every companion field together and never exceeds the configured per-slot maximum.
- P-36: Realtime-to-history and reload tests disclose provider-feed revisions; timestamp deduplication is not treated as proof of immutable source history.

- P-37: Option A projected FVGs associate only with the first-leg interval, even when the parent setup's BOS occurs in either leg.
- P-38: Option B projected FVGs associate only with the second-leg interval; first-leg FVG candidates cannot be substituted.
- P-39: A candidate must be direction-matched and its first-candle open through third-candle close must be fully contained in the selected parent-leg interval; partial overlap is rejected.
- P-40: A source candidate midpoint-mitigated before parent setup confirmation is excluded from projection.
- P-41: Parent confirmation uses the candidate ledgers after current host-bar intrabars have been processed; a source FVG formed earlier in the current host bar can be associated if otherwise eligible.
- P-42: Projected boxes use `xloc.bar_time`, with left edge at the first source candle open and initial right edge at the third source candle close.
- P-43: The projected-zone ID sequence is monotonic and shared across all slots; identical source timeframes in different slots remain separate identities.
- P-44: A single source candidate may associate with distinct confirmed parent setups without overwriting either parent lineage; no duplicate is created for the same slot/source-confirmation/parent-setup combination.
- P-45: The combined active projected-zone cap never exceeds 30 (default 15); eviction deletes the oldest box and shifts every companion array together.
- P-46: The host bar that confirms the parent setup is not used as post-association mitigation evidence; midpoint mitigation begins on a later confirmed host bar.
- P-47: Bullish projected zones mitigate at their 50% midpoint when a later confirmed host-bar low reaches it; bearish zones use the corresponding high test. Mitigation deletes the active box and its aligned records.
- P-48: Creation and mitigation dynamic alerts report slot, selected timeframe, direction, projected zone ID, parent setup ID, bounds and source timestamps; they are context annotations, not entry/execution alerts.
- P-49: Projected LTF FVG creation and mitigation do not change parent Option A/Option B qualification, the selected entry OB, the existing LTF entry scanner or its alert.
- P-50: If the parent leg's source chart `time_close` is unavailable or its interval cannot be resolved, no projected association is made from an inferred duration.

- P-51: Candidate mitigation uses a suffix minimum-low/maximum-high pass and a lower-bound search for the first source candle at or after candidate confirmation; results must match a naive chronological oracle for bullish and bearish candidates.
- P-52: Randomized equivalence checks cover candidates confirmed before the current host-bar batch, during the batch, at a source-candle close boundary, and after the final processed intrabar; no candidate may be mitigated by its own third candle or an earlier candle.
- P-53: Stress testing with the maximum candidate ledger and large intrabar batches demonstrates mitigation work scales as O(intrabars + candidates × log(intrabars)), not O(intrabars × candidates); TradingView execution-time limits must still be measured.
- P-54: The association helper refuses to create a second active record with the same slot, source confirmation timestamp and parent setup ID; identical source timestamps in different slots remain distinct.
- P-55: The three suffix arrays are rebuilt from only newly processed, valid source intrabars; repeated timestamps and source candles with unavailable `time_close` do not contaminate mitigation queries.

## LTF parent-leg association reference model — added, not Pine integration evidence
- P-56: Option A association selects only the first-leg interval; a candidate wholly in the second leg is rejected for Option A.
- P-57: Option B association selects only the second-leg interval; a candidate wholly in the first leg is rejected for Option B.
- P-58: Candidate direction must match the confirmed parent setup direction.
- P-59: The full source FVG interval (first source-candle open through third-candle close) must be contained in the selected parent leg; partial overlap at either boundary is rejected.
- P-60: Exact equality at both selected-leg boundaries is accepted when the full candidate interval is otherwise valid.
- P-61: A candidate already midpoint-mitigated before parent setup confirmation is not associated.
- P-62: Reversed or invalid source intervals are rejected.
- P-63: One source candidate can retain separate lineage for two distinct confirmed parent setup IDs.
- P-64: Identical source confirmation time and parent setup ID in different projection slots produce distinct records; duplicate active slot/source-confirmation/parent-setup association is rejected.
- P-65: Projected-zone IDs increase monotonically across slots and parent directions; oldest-record eviction respects the active cap and preserves survivor ordering.

P-56–P-65 are encoded in the pure Python reference model in `tests/test_ltf_fvg_association.py`. The model is independent of Pine; it does not execute Pine or prove the production helper behaves identically. Run the repository test command before treating these reference cases as passed. Pine Editor compilation and TradingView chart-runtime inspection remain mandatory; Premium Bar Replay is optional.


## Automated repository checks — implemented in the validation workflow

The `Reference validation` GitHub Actions workflow runs on pushes to `main`, pull requests targeting `main`, and manual dispatch. It checks Python syntax, runs `scripts/static_audit.py`, and executes all Python reference tests with `unittest`. It intentionally does not claim to compile Pine.

The static audit checks the Pine v6 directive, quoted-string termination, balanced delimiters, a conservative request-call-site upper bound, a combined plot-producing call-site proxy (`alertcondition()` plus other plot-producing call sites), drawing-object declarations against the platform cap, and the minimum declared box budget required by the current configured feature set. Unit tests in `tests/test_static_audit.py` exercise the masking, delimiter and plot-count helpers. The call-site proxy is not an exact Pine plot-count calculation because series-valued plot arguments can consume additional counts. This remains a lexical/resource guard, not a Pine grammar parser or compiler. Review its output alongside the source and TradingView's own compiler.

Additional Python reference-contract coverage is in:
- `tests/test_parent_setup_paths.py`: Option A/B conditions, pullback-only BOS rejection, path-specific entry-OB leg, independent toggles, parent sweep requirement and bullish/bearish symmetry.
- `tests/test_ltf_projection_contract.py`: strict lower-timeframe validation, independent slot identity (including duplicate timeframe selections), deduplication identity and strict three-candle FVG inequalities.
- `tests/test_ltf_historical_stream.py`: deterministic synthetic OHLC bars processed chronologically through three-candle FVG formation, source confirmation, midpoint mitigation, parent-confirmation timing and full-leg containment. This is a small reference fixture runner, not a full market-data backtester and not Pine execution.
- `tests/test_ltf_entry_event_order.py`: independent old-reference-first sweep/BOS state model plus a static source-order guard for installing newly confirmed pivots afterward. It does not execute or compile Pine.
- `tests/test_multi_timeframe_slots.py`: strict per-slot HTF/LTF ordering, duplicate entry-timeframe rejection, three-slot HTF consensus, repeated projection timeframe identity, disabled-slot fallbacks, per-slot alert identity and the shared scanner processor with three independent UDT states. It does not execute or compile Pine.

A passing GitHub Actions run means only that these repository checks passed at that commit. It is not TradingView compilation, Pine runtime, chart visual, alert-delivery, feed-parity or non-repainting evidence.


## Additional LTF projection reference cases

- P-66: Equal or higher projection timeframe is rejected; no chart-timeframe or higher-timeframe fallback is substituted.
- P-67: A positive selected timeframe strictly below the host timeframe is accepted.
- P-68: Selecting the same timeframe in two different slots retains two independent slot identities.
- P-69: Duplicate active identity is defined by slot + source confirmation timestamp + parent setup ID.
- P-70: The same slot/source confirmation timestamp can retain distinct records for different parent setup IDs.
- P-71: Bullish three-candle FVG requires current LTF low strictly above the high two LTF candles earlier; equality is not a gap.
- P-72: Bearish three-candle FVG requires LTF low two candles earlier strictly above current high; equality is not a gap.
- P-73: Overlapping source ranges do not form a three-candle FVG.

P-66–P-73 are encoded as independent reference-contract tests in `tests/test_ltf_projection_contract.py`; they do not execute the Pine implementation. The parent-path contract tests in `tests/test_parent_setup_paths.py` are mapped to the D-series requirements described above.


## Chronological synthetic OHLC stream cases

- P-74: A bullish FVG candidate is created only after the third source candle closes, with correct bounds, midpoint, first-candle time and confirmation time.
- P-75: A bearish FVG candidate follows the inverse strict three-candle inequality and retains the correct source times.
- P-76: Equality at the first-candle boundary does not create a bullish FVG.
- P-77: Overlapping candle ranges do not create an FVG.
- P-78: A later source candle touching the midpoint mitigates the candidate.
- P-79: The third FVG candle is not reused as a post-confirmation mitigation candle.
- P-80: A source candle that closes after parent setup confirmation is not treated as pre-confirmation mitigation.
- P-81: Bearish midpoint mitigation is evaluated using the later candle's high.
- P-82: The complete source interval must be contained inside the selected parent leg.
- P-83: Source timestamp gaps are preserved; the fixture does not synthesize nominal candle durations.
- P-84: Overlapping source bars are rejected instead of being silently reordered or processed as independent candles.

P-74–P-84 are encoded in `tests/test_ltf_historical_stream.py` using deterministic synthetic OHLC fixtures. This adds chronological lifecycle coverage, but it is not a full historical market-data backtester and does not establish equivalence with the Pine implementation.


## HTF directional regime reference cases

- P-85: Strong bullish HTF structure requires HH+HL, bullish swing bias, recent bullish BOS and recent bullish displacement.
- P-86: Strong bearish HTF structure requires LL+LH, bearish swing bias, recent bearish BOS and recent bearish displacement.
- P-87: An LTF setup aligned with strong HTF bias is classified as continuation without changing its Option A/B path.
- P-88: Neutral or ambiguous HTF bias does not impose a countertrend directional gate.
- P-89: A countertrend setup is rejected when the opposing HTF liquidity sweep/reclaim is absent.
- P-90: A countertrend setup is rejected when the subsequent opposing BOS/CHoCH is absent.
- P-91: A countertrend setup is rejected when subsequent qualifying displacement is absent.
- P-92: Countertrend evidence must occur strictly in sweep → opposing BOS/CHoCH → displacement order and within the configured HTF-bar window.
- P-93: A countertrend setup passing all evidence is classified and alerted scalp-only.
- P-94: An enabled regime filter with a timeframe equal to or below the chart timeframe fails closed and displays a diagnostic.
- P-95: Disabling the regime filter preserves the base Option A/B qualification behaviour.
- P-96: HTF regime evidence cannot supply missing parent liquidity sweep, Option A/B momentum/BOS or protected second-leg extreme.
- P-97: HTF regime classification does not change Option A first-leg or Option B second-leg entry-OB selection.
- P-98: Scalp-only is an annotation/alert classification; it does not claim to enforce trade targets, stops, duration or exits.
- P-99: An opposing CHoCH alone does not erase a previously established strong HTF regime while its original swing structure, BOS and displacement evidence remain within the configured lookback.
- P-100: The previous strong HTF regime becomes neutral when its supporting structure or recent BOS/displacement evidence expires, unless a new opposite strong regime is established.
- P-101: A newly established opposite strong regime replaces the previous regime only when the new direction independently satisfies structure, swing-bias, BOS and displacement requirements.

- P-102: With countertrend permission disabled, a bullish setup against strong bearish HTF bias is rejected even when its independent reversal evidence is complete.
- P-103: Mirror P-102 for bearish countertrend against strong bullish HTF bias.
- P-104: Disabling countertrend permission does not restrict an HTF-aligned continuation or a setup accepted under neutral/ambiguous HTF bias.
- P-105: With HTF diagnostics enabled, an otherwise-qualified candidate rejected by the HTF gate receives a direction- and path-specific rejection annotation whose reason distinguishes invalid timeframe, disabled countertrend permission and incomplete/out-of-order reversal evidence.
- P-106: Accepted parent labels distinguish HTF-aligned continuation, neutral acceptance, countertrend scalp-only acceptance and filter-disabled classification; the scalp-only flag is retained through the selected entry OB to LTF confirmation.

- P-107: A bullish countertrend stop is placed below the immediate p2 higher-low by the configured Forex-pip/non-Forex-tick buffer.
- P-108: A bearish countertrend stop is placed above the immediate p2 lower-high by the configured Forex-pip/non-Forex-tick buffer.
- P-109: Forex pip size follows the quote currency (JPY quote: 0.01; other quote currencies: 0.0001), independent of base currency; non-Forex buffers use `syminfo.mintick`.
- P-110: Stop prices round outward (long down, short up) so tick rounding never reduces the configured buffer.
- P-111: The selected candidate entry and buffered p2 stop define positive initial risk; an entry on the wrong side of the stop is rejected.
- P-112: Countertrend TP1 is exactly 3R from the selected entry and structural stop.
- P-113: A bullish final target must be an active, unconsumed opposing high-liquidity reference strictly beyond current LTF price and TP1; bearish logic mirrors to opposing low liquidity.
- P-114: A structure pivot alone cannot substitute for the final liquidity target; only active liquidity-reference records qualify.
- P-115: When no valid stop or no eligible opposing liquidity reference beyond 3R exists, the sequence may be structurally confirmed, but no scalp entry price is accepted.
- P-116: A complete countertrend alert reports entry, stop, TP1 and final liquidity target; incomplete plans clearly report why no entry price was accepted.
- P-117: HTF acceptance/rejection annotations remain visible when general double-leg labels are hidden, provided the dedicated HTF diagnostics setting is enabled.

- P-118: The default maximum LTF entry-to-stop distance is 8 Forex pips and is configurable; non-Forex symbols use minimum ticks.
- P-119: The hard stop-distance cap applies to both countertrend and non-countertrend LTF entry plans, in addition to the LTF ATR threshold.
- P-120: Both entry classes calculate TP1 at exactly 3R from selected entry to selected stop.
- P-121: Non-countertrend final liquidity exits must be between the configured minimum and maximum R multiples (defaults 10R and 20R) from the selected entry.
- P-122: A nearer active opposing liquidity level below 10R does not prevent selecting a later eligible 10R–20R level; targets below minimum or above maximum R are excluded.
- P-123: Countertrend final targets remain the nearest active opposing liquidity level beyond TP1 and are not restricted by the continuation 10R–20R band.
- P-124: No active opposing liquidity target meeting the relevant final-exit rule means the structure is reported but no entry price is accepted.
- P-125: Complete LTF alerts report entry, stop, initial risk in pips/ticks, TP1, final liquidity kind/ID/price and final R multiple.
- P-126: A valid LTF trade plan draws entry, stop, TP1 and final-target lines; line eviction deletes all four records together and the configured worst-case line count remains at or below 260/300.
- P-127: A continuation final-exit R configuration with maximum below minimum fails closed.
- P-128: Directional stop validation does not reject a valid zero/negative-price instrument solely because its price is not positive.

T-41–T-49 are covered by tests/test_multi_timeframe_slots.py, an independent reference model and source wiring guard. P-85–P-106 are covered by tests/test_htf_regime_contract.py. P-107–P-116 are covered by tests/test_countertrend_scalp_targets.py; P-117 is covered by HTF source-presence checks. P-118–P-128 are covered by tests/test_countertrend_scalp_targets.py and the static resource audit. T-36–T-40 are covered by tests/test_ltf_fvg_entry_freshness.py. These are Python reference tests/source guards, not Pine execution. TradingView Pine Editor compilation and chart-runtime inspection remain mandatory.

## Cross-runtime compatibility hardening — source and CI contracts

The branch `fix/cross-runtime-pine-compatibility` contains a compatibility layer that does not intentionally alter any trading rule.

- **CT-01:** No `while` loop remains in canonical Pine source. Bounded array-eviction loops remove exactly the excess records; the FVG candidate search retains a logarithmic binary-search bound.
- **CT-02:** All 161 persistent arrays have typed `na` declarations and exactly one matching first-bar initializer. Four `barstate.isfirst` blocks cover the four declaration groups.
- **CT-03:** The three `LtfEntryScanner` UDT instances are initialized once and retain isolated histories.
- **CT-04:** The three LTF entry and three LTF projection request tuples return integer timestamps (`int(time)`, and `int(time_close)` where needed).
- **CT-05:** All three HTF bias `request.security()` calls are top-level. Disabled/invalid slots use a neutral chart-timeframe fallback and remain excluded by downstream enable/timeframe/duplicate gates.
- **CT-06:** Existing feature footprint is guarded: 14 `request.security()` calls, 6 `request.security_lower_tf()` calls, 64 `alertcondition()` calls, 6 dynamic `alert()` call sites, 181 input declarations and 39 LTF tuple fields.
- **CT-07:** No `for` loop uses an explicit negative step (`by -1`), which PineTS 0.13.1 mis-transpiles; HTF context requests are na-guarded (`htfNRaw` → `HtfContext.new()`).
- **CT-08 (ADR-041 corrections):** `tests/test_pine_audit_contracts.py` models parent-anchor selection, anchor lifecycle priority, LTF p0 sweep age and age-based retention, entry-OB expiry priority, retrospective mitigation under the wick/close rule, whole-candle session containment (including the session-end candle and overnight sessions) and effective pivot history. It also checks that the canonical source carries each correction.
- **CT-09:** `scripts/build_vela_compact.py --check` verifies that the TradingView file equals the canonical source and that the Vela export is reproducible and ≤ 200,000 characters. The CI PineTS smoke test executes both the canonical source and the minified Vela export.
- **CT-07:** `tests/test_pinets_compatibility.py` checks these source invariants and required strategy-engine entry points.
- **CT-08:** `tests/pinets_runtime_smoke.mjs` runs the complete canonical source through PineTS 0.13.1 using deterministic synthetic EURUSD history. This verifies only that test runtime/configuration; it is not the Vela add-on, TradingView's Pine compiler, real market data, alert delivery or non-repainting proof.
- **CT-09:** The generated Vela export is reproducible from the canonical source and remains below the reported 200,000-character cap. It must be generated, never edited manually.

### Mandatory platform acceptance after CI

1. In TradingView, follow `docs/TRADINGVIEW_TEST_GUIDE.md`. Do not paste `pine/liquidity_structure_engine.pine`; it fails with CE10117. Retain the full error/warning output. Then add the indicator to ordinary charts on representative FX, crypto and non-Forex symbols.
2. In Vela, use only `pine/liquidity_structure_engine_vela.pine`, not the larger readable canonical file. Save/run it with the PineTS engine installed. Confirm settings render, drawings appear, and the run produces no runtime error.
3. Exercise defaults and changes: HTF bias slots; HTF liquidity/structure/FVG context; three LTF scanners; three parent-leg FVG projections; Option A only, Option B only and both; countertrend permission; stop cap, p2 buffer and final-target R band; visibility toggles; custom sessions and liquidity.
4. Check bars with no lower-timeframe intrabars, short history, weekend/session gaps, disabled slots, invalid/duplicate timeframes, and all six LTF streams.
5. Create TradingView dynamic alerts with **Any alert() function call**; confirm static alertcondition options and dynamic messages separately. The script does not create server-side alerts automatically.
6. Compare historical output with confirmed realtime bars and after chart reload. Inspect object counts, calculation speed, label/box/line lifecycle, LTF history availability and alert event identity.

Keep all platform gates marked pending until evidence is recorded. A PineTS smoke-test pass must never be relabelled as a Vela or TradingView pass.



## TradingView indicator + core library split (ADR-042) — automated and owner-run checks

| ID | Check | Where | Status |
|---|---|---|---|
| SPL-01 | Outputs are reproducible from the canonical source (`build_vela_compact.py --check`) | CI, `test_tradingview_library_split.py` | Automated |
| SPL-02 | Indicator minus the alias prefix and injected arguments equals the canonical global code exactly | `test_tradingview_library_split.py` | Automated |
| SPL-03 | Each library function minus `export` and injected parameters equals its canonical body exactly; types are exported verbatim | `test_tradingview_library_split.py` | Automated |
| SPL-04 | Injected parameter types match global declarations; no injected global is read with history; history-reading functions stay in the indicator | `test_tradingview_library_split.py` | Automated |
| SPL-05 | PineTS 0.13.1: indicator + library (import resolver) matches the canonical run on labels, lines, boxes, alerts and scanner state | CI `tests/tradingview_split_equivalence.mjs` (separate process) | Automated |
| SPL-06 | Lexical-token proxy for each file is below 85% of 100,256 at 3.18 IL per lexical token (calibrated on two native reports) | `test_tradingview_library_split.py` | Automated proxy, not a compiler result |
| SPL-09 | Main (library v1) and fallback (library v2) are deterministic, match the committed files and each rebuild the canonical source byte for byte | `test_tradingview_library_split.py` | Automated |
| SPL-10 | Import versions and file names are distinct; swapped, stale, missing or personalised outputs are reported; mismatched indicator/library pairs lack a required export | `test_tradingview_library_split.py` | Automated |
| SPL-11 | R3: every `core.` call passes the declared number of arguments (largest signature: 106) | `test_tradingview_library_split.py` | Automated static check; does not show TradingView accepts 106 |
| SPL-12 | R4: the types returned through `request.security()` have only fundamental fields | `test_tradingview_library_split.py` | Automated static check; does not show TradingView accepts imported functions there |
| SPL-13 | PineTS: fallback matches canonical on drawings, alerts and scanner state | CI `tradingview_split_equivalence.mjs fallback` | Automated |
| SPL-14 | PineTS: bullish and bearish entry-scanner fixtures match canonical for both builds. The shipped scanner never arms (ADR-043); arming and confirmation are compared with a test-only guard on both sides | CI `tradingview_split_equivalence.mjs <build> scanner` | Automated |
| SPL-15 | PineTS: scanner slots 1–3 together, scan timeout and scalp-only trade plans match canonical for both builds, bullish and bearish, with test-only guards on both sides | CI `tradingview_split_equivalence.mjs <build> scanner-paths` | Automated |
| SPL-07 | Compile the library unpublished, then follow `docs/TRADINGVIEW_TEST_GUIDE.md` steps 2 and 3; record the token or error result | TradingView | **Owner-run gate, not yet done** |
| SPL-08 | Guide steps 4 and 5: on a chart, compare drawings and alerts of the indicator against the canonical expectations; watch for `max_bars_back`, drawing-limit or alert differences specific to library code | TradingView | **Owner-run gate, not yet done** |

**Entry-scanner coverage that remains untested:** the genuine higher-timeframe qualification of a scalp-only setup (SPL-15 forces the flag), disarming because the parent block is invalidated or expires, and realtime behaviour. The scanner is written to act only on confirmed chart bars, which is checked statically; whether it behaves that way live needs the last section of the test guide. The scanner has never been run on real market data or on TradingView.
