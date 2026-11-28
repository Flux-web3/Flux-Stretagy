# Liquidity & Market Structure Engine

TradingView overlay indicator project using Pine Script v6.

**Repository:** https://github.com/Flux-web3/Flux-Stretagy  
**Status:** Implemented first-pass indicator; not yet compiled or runtime-validated in TradingView  
**Purpose:** Multi-market market-structure, liquidity, momentum-zone and block analysis. This is an analytical indicator, not a trade-execution system or profitability guarantee.

## Product rules

- Support internal and swing structure, HH/HL/LH/LL, BOS and CHoCH. Wick and close breaks are distinct. If one confirmed candle wicks through both current swing references (or both internal references), treat the wick direction as ambiguous: emit a separate ambiguity alert, do not force a directional bias or use the wick event as BOS. A confirmed close-break on the same bar is evaluated independently. Confirmed events must not repaint; developing events must be explicitly provisional.
- Detect bullish and bearish two-leg sequences after an intermediate/long-term liquidity sweep, with a genuine first-leg retracement. Eligible parent anchors include intermediate/long-term swing pivots, previous-day highs/lows, previous-week/month highs/lows and rolling 52-week extremes; session opens and overlap levels are contextual support, not parent triggers. **Option A:** first-leg momentum is required; a qualifying internal or swing BOS in either the first OR second directional leg is sufficient; the entry OB comes from the first leg. **Option B:** the first leg must have neither momentum nor BOS; the second leg must have both momentum and BOS, and its higher-low/lower-high must remain protected; the entry OB comes from the second leg. A break confined to the intervening pullback never qualifies. Measure only the first-leg retracement (50% default).
- Analyse first-leg momentum/FVGs for Option A and second-leg momentum/FVGs for Option B. Displacement and broader imbalance classification remain distinct from three-candle FVG detection. Users select a lower timeframe for entry-context confirmation; zones are not trade instructions.
- Use the owner's breaker definition: the origin zone of a move that actually breaks structure. Track its later boundary break, opposite-side retest, continuation BOS, failed-retest reversal, invalidation and expiry.
- A mitigation block is the origin block of the move that causes price to mitigate another order block or zone. Store a distinct source ID and the target's independent ID/type; a generic last-opposing-candle rule is not sufficient.
- Track liquidity references separately from actionable sweep zones. A swept reference is consumed, but its actionable zone remains visible until its lifecycle ends. Confirmed equal highs/lows can form pools using configurable ATR/tick tolerance and lookback. Four user-positioned custom references support High/Low/Open direction and Context/Intermediate/Long-term classification; both default to Context only unless explicitly promoted.
- Provide transparent configurable confluence, independent annotation controls and a documented preservation workflow. Three shared HTF slots now support confirmed liquidity references, swing/internal structure and three-candle FVG context, while one LTF entry-confirmation pass remains available. Three independent LTF FVG source ledgers are now implemented with seven-field requests, strict lower-timeframe validation, chronological timestamp deduplication, strict three-candle FVG detection and bounded pre-association mitigation tracking. Confirmed-parent association now matches same-direction candidates only to the correct Option A first leg or Option B second leg, requiring full source-interval containment. Time-anchored projected boxes share a run-scoped ID sequence, retain parent lineage, and track 50% midpoint mitigation. Creation and mitigation alerts are annotations, not entry signals. Pine cannot click-clone script drawings into native user drawings.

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
- Three shared HTF slots support confirmed liquidity, structure and FVG context. Each slot has its own selected timeframe and independent module tracking/visibility controls. Liquidity pivots are deduplicated by source pivot time and retain their Context/Intermediate/Long-term classification (Context only by default). HTF structure calculates swing and derived internal pivots, HH/HL/LH/LL, wick/close BOS and CHoCH, plus two-sided wick ambiguity, in each source timeframe's own context. Confirmed three-candle bullish/bearish FVGs are projected as bounded zones with run-scoped IDs and 50% midpoint mitigation. All three HTF requests use one-bar-offset source values with `barmerge.lookahead_on`; drawings and alerts appear only when the confirmed source data becomes available on a confirmed chart bar, not at the earlier pivot or FVG origin. A selected HTF must be greater than the chart timeframe.
- One configurable LTF entry-confirmation pass processes available intrabars in timestamp order after a selected parent entry OB is reached. It requires a fresh short-term sweep before/at the first LTF pivot, a confirmed four-pivot two-leg sequence, first-LTF-leg momentum and a short-term BOS in either directional leg. Each short-term pivot can be swept only once and a previously close-broken level cannot be reused. The scanner associates the pattern with the most recent eligible pre-leg sweep and chooses the latest matching FVG inside that first LTF leg; a later second-leg FVG cannot overwrite it. The selected LTF FVG end boundary is preferred only when its stop distance passes the configured filter; otherwise the parent entry-OB boundary is used if it also passes. No entry price is shown when neither passes. A dynamic `alert()` reports the direction, parent setup ID, Option A/Option B path, entry-OB ID, parent sweep ID and entry-filter result. It is emitted at the host chart bar close after available intrabars have been processed.
- Bounded label, breaker, mitigation, liquidity-reference, actionable-sweep, entry-OB, pivot, break-history and per-leg FVG storage. Run-scoped IDs cover parent setups, selected entry OBs, breakers, mitigation sources, liquidity references, actionable sweep zones and FVGs. First-leg and Option B second-leg FVGs share one monotonic ID counter. Selected entry OBs and FVG zones retain their parent setup ID; queued OB/FVG mitigation targets pass that ID into their source-block record and lifecycle labels. IDs are not durable across script restarts or changed loaded history. Breaker source-candle indexing is rejected safely when the origin is outside the 4,997-bar conservative history window. The worst-case configured box budget is 390: 80 breaker + 60 first-leg FVG + 60 Option B second-leg FVG + 20 mitigation + 50 actionable sweep + 30 entry OB + 60 combined HTF FVG + 30 projected LTF FVG zones. The declaration is `max_boxes_count=400`, leaving 10 objects of configured headroom.

**Timing note:** A completed parent double-leg pattern is only knowable after its fourth pivot confirms. Parent first-/second-leg FVG boxes are therefore created retrospectively at pattern confirmation. HTF FVGs are detected in their source timeframe after the third gap candle closes; their boxes are anchored to the first gap candle, but labels/alerts begin only when the prior, confirmed source-bar tuple becomes available on a confirmed host-chart bar. A host candle that straddles the source confirmation time is not used to infer whether the FVG was already mitigated. A historical box anchor is not a signal at that earlier time. HTF structure/FVG and LTF confirmation events use dynamic `alert()` calls; create a TradingView alert with **Any alert() function call** to receive them. The script exposes alert triggers but does not create account alerts automatically.

## Not implemented yet

Developing/provisional signals; broader imbalance classification beyond the current three-candle FVG/displacement evidence; conventional order/rejection/reclaimed/FVG-associated block families; generalized per-module timeframe overlays beyond the three shared HTF slots; projection of displacement-zone and other non-FVG momentum-zone families to lower timeframes (deferred until their bounds and lifecycle are defined); confluence scoring; broader lineage for future non-FVG momentum-zone types; stable IDs for individual structure pivots/events and future block families; persistent annotation records and preservation workflow; complete independent annotation styles; and integrated historical/realtime/reload validation. Three HTF slots currently cover liquidity, swing/internal structure and HTF FVG context; this is not the complete generalized MTF system.

## Validation without TradingView Premium

Bar Replay is optional, not a release prerequisite. The repository provides independent Python reference-contract tests and a conservative Pine source static audit. GitHub Actions runs both on pushes and pull requests.

Run locally:

```bash
python -m compileall -q tests scripts
python scripts/static_audit.py
python -m unittest discover -s tests -v
```

Foresight is an optional independent Pine v5/v6 editor, debugger and historical replay environment. Its documentation lists broad support for arrays, drawing objects, HTF `request.security()` and LTF `request.security_lower_tf()`, provided matching lower-timeframe data is loaded. It is not TradingView's compiler/runtime; first verify this script's compatibility and compare any data-dependent outputs before relying on it. See [Foresight documentation](https://foresight.trading/docs/).

A free TradingView account can still be used for Pine Editor compilation and ordinary chart execution. Inspect completed historical chart output by scrolling, and collect confirmed live-bar alerts for realtime checks. Premium Bar Replay is not required for those steps.

## Current signal and validation policy

The current source commits pivots, structure breaks, parent double-leg qualification, and zone lifecycle transitions on confirmed chart bars. It does not yet show a developing/provisional layer. One configurable lower-timeframe entry-confirmation pass processes available intrabars once by timestamp after a parent entry OB is reached. Pivot and FVG locations can be back-plotted after later confirmation; event/alert timing remains the confirmation bar.

The code has received repository-side static review and Python reference-contract testing. **It has not been compiled in TradingView or validated in the TradingView chart runtime.** Static checks and Python reference models do not establish Pine compiler acceptance, production-helper equivalence, chart runtime correctness, or non-repainting behaviour under live feeds. The project is not release-ready.

## Planned product defaults

- All TradingView-supported markets, with session and symbol semantics configurable.
- Swing pivot length 3; internal pivot length derived as floor(swing length / 2), minimum 1 (therefore 1 when swing length is 3).
- Wick and close structure breaks separately reported.
- Active/valid indications by default, with actionable liquidity zones retained until no longer tradeable.
- FVG midpoint mitigation at 50%.
- Breaker origin Automatic (recommended); maximum full-range width 0.35% of the originating candle close by default, with tick-based alternative.
- Standard timezone-aware sessions, custom sessions and reset-to-default control.
- Three configurable HTF slots cover liquidity, swing/internal structure and FVG context; one configurable LTF entry-confirmation timeframe is implemented. General per-module timeframe overlays remain planned. Three independent seven-field LTF streams and bounded source-time FVG candidate ledgers are now implemented; parent-zone association, drawing, IDs and creation/mitigation alerts are implemented.
- Configurable, decomposable confluence score; planned default enabled once implemented.

## Platform constraints

Pine drawings are script-managed and count against TradingView object limits. The current worst-case configured box budget is 390 against a 400-box declaration; 12 `request.security()` call sites and four `request.security_lower_tf()` call sites return 104 combined tuple elements; 64 `alertcondition()` calls are at the 64 plot-count ceiling, alongside 6 dynamic `alert()` call sites that do not consume plot counts. There is no per-object mouse-click callback to clone a script drawing into a native independently managed drawing. Lower-timeframe history is also subject to TradingView data and plan limits. The LTF candidate mitigation pass uses suffix extrema and timestamp lower-bound searches to avoid a per-intrabar scan of every retained candidate. The architecture must still account for history-buffer, drawing-count and execution-time limits; TradingView runtime validation remains mandatory.

## Development sequence

1. Structure engine and deterministic scenarios.
2. Double-leg, leg-specific momentum and one configurable lower-timeframe entry-confirmation pass.
3. Causal mitigation-block first pass and remaining conventional block families.
4. Liquidity reference/sweep first pass, including equal-high/low pools and four custom references.
5. Three-slot confirmed HTF liquidity, swing/internal structure and FVG-context projection and validation.
6. Three independent lower-timeframe parent-leg FVG projection slots (Option A first leg / Option B second leg) — first pass implemented; validate in TradingView. Generalized per-module MTF overlays and displacement-zone projection remain pending.
7. Confluence, annotation controls, preservation and alerts.
8. Integrated TradingView compilation, historical chart inspection, live/reload comparison, repaint, runtime and object-budget validation. Premium Bar Replay is optional.

Feature status and test cases are maintained in `docs/PRODUCT_SPEC.md`, `docs/ARCHITECTURE.md`, `docs/DECISIONS.md` and `docs/TEST_PLAN.md`.


### LTF projection reference tests

Run `python -m unittest discover -s tests -v` for independent reference models covering candidate midpoint-mitigation equivalence, parent-leg association/identity, Option A/Option B qualification contracts, three-slot LTF projection invariants, and chronological synthetic OHLC stream scenarios. Run `python scripts/static_audit.py` for lexical, delimiter and selected resource guards. These checks do **not** compile or execute the Pine indicator and do not prove production Pine helper equivalence. TradingView compilation, ordinary chart execution, historical inspection, live/reload checks and runtime stress testing remain release gates; Premium Bar Replay is optional.


## Higher-timeframe directional regime filter

A dedicated, confirmed HTF bias timeframe sits above the existing Option A / Option B qualification logic. It is independent of the three HTF projection slots. A strong bullish/bearish bias requires matching confirmed swing structure (HH+HL / LL+LH), a recent BOS and recent directional displacement. The lookback, pivot sensitivity, ATR multiple and candle body-share threshold are configurable. Once established, the prevailing strong regime survives an opposing CHoCH while its original structure, BOS and displacement evidence remain fresh, allowing the countertrend evidence sequence to be evaluated against the trend.

When a strong HTF bias exists, an LTF setup in the same direction is classified as an HTF-aligned continuation. A setup against that bias is rejected unless the HTF records, in order, an opposing liquidity sweep (wick through the latest confirmed swing level and close back through it), a subsequent opposing BOS or CHoCH, and subsequent strong displacement. Such an accepted countertrend setup is explicitly labelled and alerted as **scalp-only**. If no strong HTF bias exists, the existing Option A / Option B rules apply without a trend-direction gate. An invalid HTF bias timeframe fails closed while the filter is enabled and is visibly diagnosed.

The scalp-only designation is an analytical restriction and alert classification. This indicator does not execute trades or technically enforce a target, stop, holding period or exit; those execution rules remain outside the indicator.

The HTF regime filter adds one confirmed request.security context call returning three values. It does not alter parent sweep, Option A/B momentum/BOS, protected-extreme or entry-OB selection rules.
