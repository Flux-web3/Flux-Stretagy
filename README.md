# Liquidity & Market Structure Engine

TradingView overlay indicator project using Pine Script v6.

**Repository:** https://github.com/Flux-web3/Flux-Stretagy  
**Status:** Prototype scaffold; not TradingView-compiled or Bar Replay-validated  
**Purpose:** Multi-market market-structure, liquidity, momentum-zone and block analysis. This is an analytical indicator, not a trade-execution system or profitability guarantee.

## Product rules

- Support internal and swing structure, HH/HL/LH/LL, BOS and CHoCH. Wick and close breaks are distinct. If one confirmed candle wicks through both current swing references (or both internal references), treat the wick direction as ambiguous: emit a separate ambiguity alert, do not force a directional bias or use the wick event as BOS. A confirmed close-break on the same bar is evaluated independently. Confirmed events must not repaint; developing events must be explicitly provisional.
- Detect bullish and bearish two-leg sequences after an intermediate/long-term liquidity sweep, with a genuine first-leg retracement. Eligible parent anchors include intermediate/long-term swing pivots, previous-day highs/lows, previous-week/month highs/lows and rolling 52-week extremes; session opens and overlap levels are contextual support, not parent triggers. **Option A:** first-leg momentum is required; a qualifying internal or swing BOS in either the first OR second directional leg is sufficient; the entry OB comes from the first leg. **Option B:** the first leg must have neither momentum nor BOS; the second leg must have both momentum and BOS, and its higher-low/lower-high must remain protected; the entry OB comes from the second leg. A break confined to the intervening pullback never qualifies. Measure only the first-leg retracement (50% default).
- Analyse first-leg momentum/FVGs for Option A and second-leg momentum/FVGs for Option B. Displacement and broader imbalance classification remain distinct from three-candle FVG detection. Users select a lower timeframe for entry-context confirmation; zones are not trade instructions.
- Use the owner's breaker definition: the origin zone of a move that actually breaks structure. Track its later boundary break, opposite-side retest, continuation BOS, failed-retest reversal, invalidation and expiry.
- A mitigation block is the origin block of the move that causes price to mitigate another order block or zone. Store a distinct source ID and the target's independent ID/type; a generic last-opposing-candle rule is not sufficient.
- Track liquidity references separately from actionable sweep zones. A swept reference is consumed, but its actionable zone remains visible until its lifecycle ends. Confirmed equal highs/lows can form pools using configurable ATR/tick tolerance and lookback. Four user-positioned custom references support High/Low/Open direction and Context/Intermediate/Long-term classification; both default to Context only unless explicitly promoted.
- Provide transparent configurable confluence, independent annotation controls and a documented preservation workflow. Three configurable HTF liquidity-reference slots and one LTF entry-confirmation pass are implemented; general multi-timeframe structure, momentum-zone projection and independent timeframe overlays remain separate work. Pine cannot click-clone script drawings into native user drawings.

## Implemented in the current source

- Confirmed chart-timeframe swing pivots, internal pivots, HH/HL/LH/LL classifications and separate swing/internal directional state.
- Separate wick and close structure-break events, with BOS/CHoCH classification and dedicated alert conditions for swing/internal, bullish/bearish, wick/close BOS and CHoCH events. Two-sided swing/internal wick events are explicitly ambiguous, do not change directional bias and cannot qualify BOS-based patterns or breaker triggers; any close-break is evaluated independently. CHoCH label visibility does not alter classification or event alerts.
- Confirmed double-leg detection from the latest alternating confirmed swing-pivot sequence, anchored to a fresh intermediate/long-term liquidity sweep. Option A requires first-leg momentum and a BOS in either directional leg; it creates the entry OB from the first leg. Option B requires no first-leg momentum/BOS, then second-leg momentum plus second-leg BOS while the second-leg extreme remains protected; it creates the entry OB from the second leg. The third pivot must retrace inside the first-leg range; CHoCH-only events and pullback-only BOS are excluded. The first-leg retracement is configurable (50% default).
- Direction-matched three-candle FVG scans for the first leg and, on Option B, a separate second-leg FVG set (bullish gaps for bullish setups; bearish gaps for bearish setups). Gaps already midpoint-mitigated before setup confirmation are excluded. Active zones have independent bounded storage and 50% midpoint mitigation alerts. Hiding FVG drawings does not disable lifecycle tracking.
- Breaker-origin selection: Automatic (full swing-pivot candle range unless too wide, then the nearest eligible opposing candle strictly after the pivot and before the structural break), Full range only, Last opposing candle only, or Both. Width can be measured in percent or ticks. Swing or internal breaks qualify the move; the origin anchor is the latest confirmed swing pivot candle.
- Breaker blocks receive a unique monotonic integer ID within the current indicator run. IDs appear in their lifecycle labels and stay aligned with block records as the bounded arrays shift; they are not durable IDs across script restarts or changes in loaded chart history.
- Breaker boundary-break, opposite-side retest, continuation-BOS, failed-retest, expiry and invalidation state transitions. Post-retest continuation requires a BOS (not CHoCH); optional full-boundary reclaim invalidation takes precedence over the other post-retest outcomes. The three lifecycle timeouts are independently configurable in chart bars.
- Causal mitigation blocks: the first retest of a selected Option A first-leg or Option B second-leg entry OB, a qualifying breaker retest, first-leg/Option B second-leg FVG midpoint mitigation, or actionable sweep-zone mitigation can queue a target. After the confirmation wait, the engine selects the most recent matching confirmed swing pivot in the target's start-to-mitigation interval, provided price departed its full candle range and did not revisit it before reaching the target. The full pivot-candle range becomes a separately identified source block linked to the target type and ID. No generic last-opposing-candle fallback is used. Source blocks independently track mitigation, far-boundary invalidation and expiry; missing causal pivots and pending-queue overflow are alerted.
- Liquidity first pass: confirmed intermediate/long-term swing highs/lows; prior-day, prior-week, prior-month and rolling 52-week highs/lows; Asia, London and New York opens/extremes and London–New York overlap references; confirmed equal-high/low pools; and four custom user-positioned references. Equal-pool tolerance is configurable in ATR fractions or ticks with a lookback. Equal and custom levels default to Context only, with optional Intermediate/Long-term promotion for parent anchors. References distinguish wick sweep/reclaim, wick break/hold and close breakout. A consumed reference is tracked separately from its actionable sweep box, which remains active until configured mitigation depth, far-boundary invalidation or expiry; displacement/BOS follow-through is alerted.
- Three configurable HTF liquidity slots process only confirmed source-timeframe pivots and deduplicate each level by its source pivot timestamp. Each slot has its own timeframe, visibility and Context/Intermediate/Long-term class (Context only by default). HTF lines begin on the chart bar when the confirmed value becomes available; they are not back-plotted to the earlier pivot candle. A selected HTF must be greater than the chart timeframe.
- One configurable LTF entry-confirmation pass processes available intrabars in timestamp order after a selected parent entry OB is reached. It requires a fresh short-term sweep before/at the first LTF pivot, a confirmed four-pivot two-leg sequence, first-LTF-leg momentum and a short-term BOS in either directional leg. Each short-term pivot can be swept only once and a previously close-broken level cannot be reused. The scanner associates the pattern with the most recent eligible pre-leg sweep and chooses the latest matching FVG inside that first LTF leg; a later second-leg FVG cannot overwrite it. The selected LTF FVG end boundary is preferred only when its stop distance passes the configured filter; otherwise the parent entry-OB boundary is used if it also passes. No entry price is shown when neither passes. A dynamic `alert()` reports the direction, parent setup ID, Option A/Option B path, entry-OB ID, parent sweep ID and entry-filter result. It is emitted at the host chart bar close after available intrabars have been processed.
- Bounded label, breaker, mitigation, liquidity-reference, actionable-sweep, entry-OB, pivot, break-history and per-leg FVG storage. Run-scoped IDs cover parent setups, selected entry OBs, breakers, mitigation sources, liquidity references, actionable sweep zones and FVGs. First-leg and Option B second-leg FVGs share one monotonic ID counter. Selected entry OBs and FVG zones retain their parent setup ID; queued OB/FVG mitigation targets pass that ID into their source-block record and lifecycle labels. IDs are not durable across script restarts or changed loaded history. Breaker source-candle indexing is rejected safely when the origin is outside the 4,997-bar conservative history window. The worst-case configured box cap is 300.

**Timing note:** A completed double-leg pattern is only knowable after its fourth pivot is confirmed. Option A first-leg FVG boxes and Option B second-leg FVG boxes are therefore created retrospectively at the pattern-confirmation bar and anchored to their historical gap candles. Their creation alerts fire when the parent setup is confirmed, not at the earlier gap candle. Do not interpret a historical box anchor as a real-time alert at that earlier time.

## Not implemented yet

Developing/provisional signals; broader imbalance classification beyond the current FVG/displacement evidence; conventional order/rejection/reclaimed/FVG-associated block families; general per-module MTF structure/momentum-zone projection and independent timeframe overlays; confluence scoring; broader lineage for future non-FVG momentum-zone types; stable IDs for individual structure pivots/events and future block families; persistent annotation records and preservation workflow; complete independent annotation styles; and integrated replay/repaint validation. Three HTF liquidity-reference slots and one configurable LTF entry-confirmation pass are present, but the broader MTF system is not.

## Current signal and validation policy

The current source commits pivots, structure breaks, parent double-leg qualification, and zone lifecycle transitions on confirmed chart bars. It does not yet show a developing/provisional layer. One configurable lower-timeframe entry-confirmation pass processes available intrabars once by timestamp after a parent entry OB is reached. Pivot and FVG locations can be back-plotted after later confirmation; event/alert timing remains the confirmation bar.

The code has been statically reviewed and its repository documentation reconciled. **It has not been compiled in TradingView or tested in Bar Replay.** Static checks do not establish Pine compiler acceptance, chart runtime correctness, or non-repainting behaviour under live feeds. The project is not release-ready.

## Planned product defaults

- All TradingView-supported markets, with session and symbol semantics configurable.
- Swing pivot length 3; internal pivot length derived as floor(swing length / 2), minimum 1 (therefore 1 when swing length is 3).
- Wick and close structure breaks separately reported.
- Active/valid indications by default, with actionable liquidity zones retained until no longer tradeable.
- FVG midpoint mitigation at 50%.
- Breaker origin Automatic (recommended); maximum full-range width 0.35% of the originating candle close by default, with tick-based alternative.
- Standard timezone-aware sessions, custom sessions and reset-to-default control.
- One configurable lower-timeframe entry-confirmation timeframe is implemented; general user-selected HTF overlays and multiple independent timeframe projections remain planned.
- Configurable, decomposable confluence score; planned default enabled once implemented.

## Platform constraints

Pine drawings are script-managed and count against TradingView object limits. There is no per-object mouse-click callback to clone a script drawing into a native independently managed drawing. Lower-timeframe history is also subject to TradingView data and plan limits. The architecture must account for history-buffer, drawing-count and execution-time limits.

## Development sequence

1. Structure engine and deterministic scenarios.
2. Double-leg, leg-specific momentum and one configurable lower-timeframe entry-confirmation pass.
3. Causal mitigation-block first pass and remaining conventional block families.
4. Liquidity reference/sweep first pass, including equal-high/low pools and four custom references.
5. Three-slot confirmed HTF liquidity-reference projection and validation.
6. General MTF structure/momentum-zone projection, multiple timeframe overlays and expanded lower-timeframe context.
7. Confluence, annotation controls, preservation and alerts.
8. Integrated compilation, Bar Replay, repaint, runtime and object-budget validation.

Feature status and test cases are maintained in `docs/PRODUCT_SPEC.md`, `docs/ARCHITECTURE.md`, `docs/DECISIONS.md` and `docs/TEST_PLAN.md`.
