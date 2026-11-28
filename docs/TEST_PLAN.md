# Validation Plan

Tests are chart-scenario based. Reproduce in TradingView Bar Replay and, where possible, compare against synthetic OHLC fixtures in a reference model.

## Structure
- S-01: Pivot appears only after configured right-side bars.
- S-02: Wick crosses swing high but closes below: wick BOS only.
- S-03: Close crosses swing high: close BOS; labels remain distinct.
- S-04: Mirror S-02/S-03 for bearish breaks.
- S-05: Opposing structural break produces CHoCH under explicit trend-state rules.
- S-06: Internal and swing structures can differ without overwriting each other.

## Double legs
- D-01: Bullish low-high-higher-low-higher-high.
- D-02: Bearish high-low-lower-high-lower-low.
- D-03: First leg breaks structure; pattern remains valid.
- D-04: Second leg breaks structure; pattern remains valid.
- D-05: First-leg momentum zones link to parent leg and project to selected execution timeframe.
- D-06: First-leg retracement is correct; second-leg retracement is not output.
- D-07: LTF zone interaction is not mislabelled as confirmed entry.

## Breaker and mitigation
- B-01: Origin is not qualified until move breaks structure.
- B-02: Qualified breaker boundary remains tracked.
- B-03: Boundary break creates opposite-side retest watch.
- B-04: Retest without BOS is annotated.
- B-05: Retest plus new-direction BOS is separately classified.
- B-06: Retest, no new-direction BOS, then breach of newly created opposing extreme flags original-direction continuation.
- B-07: Automatic origin mode selects full swing-pivot candle range when at or below the configured width threshold.
- B-08: Automatic origin mode selects the last opposing candle when the full pivot-candle range exceeds the threshold.
- B-09: Automatic mode with no qualifying opposing candle raises the origin-rejected alert and creates no oversized fallback block.
- B-10: Full-range-only mode retains the full pivot-candle range even when it exceeds the automatic threshold.
- B-11: Last-opposing-only mode uses the last directionally opposing candle, and reports failure when none exists within the scan limit.
- B-12: Both mode creates and independently tracks the full-range and last-opposing-candle candidates.
- B-13: Percent width is measured against the originating candle close; tick width uses the symbol minimum tick.
- B-14: Internal structure break can qualify a breaker origin; same-bar swing/internal and wick/close events do not duplicate the same origin level.
- B-15: The active-block cap removes the oldest block and keeps all parallel state arrays aligned.
- B-16: An unbroken origin expires only after its configured age limit.
- B-17: A boundary-broken block expires if no opposite-side retest occurs within the retest window.
- B-18: A retested setup expires if neither continuation BOS nor failed-retest reversal occurs within the post-retest window.
- B-19: Optional far-boundary reclaim invalidates a broken/retested setup and emits a separate invalidation event.
- B-20: Invalidation is not misclassified as expiry or failed-retest reversal.
- B-21: Terminal blocks stop extending and are not processed again.
- B-22: Expiry and invalidation alerts fire on the chart bar where the first matching transition occurs; simultaneous matching blocks share the bar-level alert condition.
- B-23: All three expiry windows count chart bars (not elapsed clock time or exchange sessions) and are independently configurable.
- B-24: A block created on the current bar is not immediately evaluated for a boundary break or expiry on that same bar.
- B-25: A block that reaches a terminal state is excluded from subsequent expiry, invalidation, retest and BOS checks.
- M-01: Identify target block being mitigated.
- M-02: Identify causal move and its origin block.
- M-03: Qualify mitigation block only when causal relationship is established.
- M-04: Preserve source-target link through lifecycle changes.

## Liquidity
- L-01: Prior daily high/low tracked independently.
- L-02: Taking PDH does not remove untouched PDL.
- L-03: Wick sweep/reclaim differs from close breakout.
- L-04: Swept reference is marked consumed.
- L-05: Actionable sweep zone remains visible after sweep.
- L-06: Sweep zone ends only on configured resolution/invalidation/expiry.
- L-07: Sessions use configured timezone and handle DST where applicable.
- L-08: Reset restores standard sessions.

## MTF and annotations
- T-01: Multiple timeframes selectable.
- T-02: Confirmed HTF event appears only after source HTF confirmation.
- T-03: No lookahead leakage.
- T-04: Per-timeframe toggles independent.
- A-01: Annotation families independently toggleable.
- A-02: Text and style inputs update drawings.
- A-03: Cleanup removes resolved automatic annotations.
- A-04: Preserved annotation survives cleanup.
- A-05: Object caps respected in dense history.
- A-06: No false claim of native click-to-clone.

## Release gate
A module is not complete until scenarios are replay-tested, repaint behaviour inspected, object limits exercised and deviations documented.

## Double-leg implementation additions
- D-01: Bullish low-high-higher-low-higher-high sequence confirms only after fourth pivot confirmation.
- D-02: Bearish high-low-lower-high-lower-low inverse.
- D-03: A qualifying bullish structure break during the first leg qualifies the completed bullish sequence.
- D-04: A qualifying bullish structure break during the second leg qualifies the completed bullish sequence.
- D-05: Mirror D-03/D-04 for bearish sequences.
- D-06: A break after the fourth pivot candle but during its right-bar confirmation delay does not qualify that sequence.
- D-07: First-leg retracement is measured from first-leg endpoint to third pivot; second-leg retracement is not output.
- D-08: Retracement reference defaults to 50% and changes with the input.
- D-09: Same-bar high and low pivot ambiguity is not arbitrarily ordered into a four-pivot pattern.
- D-10: Break-event history and pivot history remain bounded.
- D-11: First-leg FVG/imbalance/displacement zones link to the parent leg (pending implementation).
- D-12: LTF zone interaction is not mislabelled as confirmed entry (pending implementation).

- D-13: Bullish and bearish FVGs are detected only within the first leg, not the second leg.
- D-14: FVGs already 50%-mitigated before pattern confirmation are not drawn as active.
- D-15: Active first-leg FVGs remain visible until midpoint mitigation, then are removed.
- D-16: FVG scan length, age validation and active box count remain bounded.

- S-08: Hiding swing labels does not stop swing break state, double-leg qualification or alerts.
- S-09: Hiding internal annotations does not stop internal break state or alerts.
- S-10: Internal HH/HL/LH/LL classification and internal CHoCH are independent of swing bias.

- D-17: A BOS occurring only during the pullback between the first and second directional legs does not qualify the double-leg pattern.
- D-18: A BOS inside either directional leg qualifies the pattern, provided the four-pivot sequence is confirmed.

- D-19: Hiding double-leg labels does not disable pattern detection or its alert.
- D-20: Hiding first-leg FVG boxes does not disable FVG detection or its alert.

- D-22: Each active first-leg FVG emits a mitigation event when price reaches its midpoint; no event is emitted for an already-mitigated historical gap filtered at creation.

- S-11: Swing/internal pivot, BOS and CHoCH events are committed only at chart-bar confirmation; no transient intrabar close-break alert is emitted.
- S-12: Separate swing/internal CHoCH alerts match the pre-event directional bias and wick/close mode.

- D-23: An internal BOS in either directional leg qualifies the pattern even when no swing BOS occurs; the inverse bearish case is also covered.
