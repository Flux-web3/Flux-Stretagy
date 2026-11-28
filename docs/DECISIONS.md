# Architecture Decision Records

## ADR-001 — Pine Script version
Decision: Pine Script v6. The target platform and language are TradingView.

## ADR-002 — Structure
Decision: Internal and swing structure; configurable pivot length defaults to 3. Wick and close BOS are separate event types.

## ADR-003 — Double legs
Decision: Either directional leg may contain an internal or swing structure break; a break confined to the intervening retracement does not qualify. Only first-leg retracement is measured. First-leg FVG, imbalance and displacement zones are primary lower-timeframe context.

## ADR-004 — Breaker definition
Decision: A breaker is the origin zone of a move that demonstrably breaks structure. Track later boundary break and opposite-side retest. User definition supersedes generic SMC terminology.

## ADR-005 — Failed breaker reversal
Decision: After boundary break and retest, if no BOS occurs in the new direction and price takes the newly created opposing extreme, flag potential continuation in the original breaker direction.

## ADR-006 — Mitigation definition
Decision: A mitigation block is the origin of the move that causes another block to be mitigated. Store source-target relationship.

## ADR-007 — Actionable liquidity zones
Decision: A sweep consumes the reference level but creates a separate actionable sweep zone that remains visible until no longer tradeable.

## ADR-008 — Annotation preservation
Decision: Editable annotations and a preservation workflow are required. Literal click-to-clone is not promised because Pine Script lacks per-object click callbacks and native-drawing conversion.

## ADR-009 — MTF
Decision: Users select one or more timeframes, with independent module controls.

## ADR-010 — Sessions
Decision: Standard timezone-aware defaults, custom settings and reset-to-default control.

## ADR-011 — Historical visibility
Decision: Active/valid-only by default, except actionable sweep zones remain until resolved.

## ADR-012 — Confluence
Decision: Enabled, configurable and transparent. Never present score as a guarantee.