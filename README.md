# Liquidity & Market Structure Engine

A multi-market TradingView overlay indicator built with Pine Script v6. It analyses market structure, liquidity, two-leg setups, blocks and multi-timeframe context. It does not place trades or guarantee outcomes.

**Repository:** [Flux-web3/Flux-Stretagy](https://github.com/Flux-web3/Flux-Stretagy)  
**Canonical source:** [Readable Pine indicator](pine/liquidity_structure_engine.pine)  
**Vela export:** [Compact Pine v6 export](pine/liquidity_structure_engine_vela.pine) — 180,058 characters (under Vela's 200,000-character limit). Use this generated file in Vela; its internal identifiers are shortened, while user-facing strings and code logic are preserved.  
**Current work:** Three-slot multi-timeframe refactor and shared LTF scanner engine are in branch `audit/multi-timeframe-slots`. The changes are not yet merged into `main`. TradingView compilation and chart-runtime validation remain outstanding.

## Implemented methodology

- **Option A:** Liquidity-anchored four-pivot parent pattern; first-leg momentum and matching swing/internal BOS in either directional leg; first-leg entry OB.
- **Option B:** Same parent sweep/four-pivot structure; no first-leg momentum or BOS; second-leg momentum and BOS with protected second-leg extreme; second-leg entry OB.
- **HTF regime:** Strong trend requires confirmed directional structure, matching swing bias, recent BOS and displacement. Aligned setups are continuations. Countertrend setups need an independent HTF sweep/reclaim → opposing BOS/CHoCH → displacement sequence and are scalp-only.
- **LTF risk plan:** All entry plans use TP1 at 3R and a configurable hard stop cap (default 8 Forex pips; non-Forex uses ticks). Countertrend stops sit beyond immediate LTF p2 with a configurable 1.5-pip/tick buffer; their final objective is opposing liquidity beyond TP1. Other entries use the parent-protected stop and an opposing liquidity final target in the default 10R–20R band.
- **Liquidity and blocks:** Swing and prior-period/session liquidity, actionable sweeps, owner-defined breakers and first-pass causal mitigation blocks.
- **MTF context:** Up to three slots are configured for HTF bias, HTF liquidity/structure/FVG context, LTF entry scanners and LTF parent-leg FVG projections. Each slot has an enable switch and timeframe input. See “Multi-timeframe settings” below.

## Multi-timeframe settings

Pine input settings cannot add a new settings row dynamically. The indicator therefore exposes **three pre-built slots per module**. Enable a slot and select its timeframe in Settings; no source edit is required to activate one of the existing slots.

| Module | Slots | Default activation / rule |
|---|---:|---|
| HTF directional bias | 3 | Slot 1 on; other slots off. Every enabled slot must be valid, unique by normalized duration and agree for a strong global bias. Neutral, conflicting or unavailable readings produce no strong directional bias. |
| HTF liquidity, structure and FVG context | 3 | Independent per-slot tracking and visibility. Enabled timeframes must be strictly higher than the chart. Repeated timeframes remain separate slot records. |
| LTF entry confirmation | 3 | Slot 1 on (1m); slots 2–3 off (2m, 3m defaults). Enable another slot to add another scan. All three slots use one shared scanner engine with separate persistent state: pivots, sweeps, FVG history, parent-OB association and alerts. Enabled timeframes must be strictly lower than the chart and unique by normalized duration. |
| LTF parent-leg FVG projection | 3 | Independent per-slot source ledgers and visibility. Enabled timeframes must be strictly lower than the chart. Repeated timeframes remain separate slot records. |

A scanner slot only runs when enabled and valid. An invalid timeframe is diagnosed rather than silently substituted. Entry scanners share the same parent setup/entry-OB records but maintain independent confirmation state, so one timeframe cannot consume another scanner’s pivots or sweep history. Dynamic LTF alerts identify their slot and selected timeframe.

Three is the configured slot maximum in this version; it is not an unlimited add-row interface. Other non-MTF reference settings such as prior day/week/month levels are fixed semantic references, not user-selected timeframe lists.

## Validation

TradingView Premium Bar Replay is **not** a prerequisite. The repository includes independent Python reference-contract tests, a conservative Pine source audit and a GitHub Actions workflow.

Run locally from the repository root:

```bash
python -m compileall -q tests scripts
python scripts/static_audit.py
python scripts/build_vela_compact.py --check
python -m unittest discover -s tests -v
```

These checks do not parse, compile or execute Pine. Python tests exercise independent reference models and static source contracts; they do not prove equivalence with the production Pine code. TradingView Pine Editor is the authoritative compiler. After compilation, inspect ordinary historical charts, confirmed live-bar behaviour, alerts, lower-timeframe history availability and post-reload consistency. Premium Bar Replay is optional.

## Resource envelope

| Resource | Current source branch |
|---|---:|
| `request.security()` call sites | 14 |
| `request.security_lower_tf()` call sites | 6 |
| Tuple elements in LTF requests | 39 |
| Additional prior-period scalar requests | 8 |
| HTF bias/context UDT requests | 6 |
| `alertcondition()` calls | 64 |
| Dynamic `alert()` call sites | 6 |
| Worst-case planned boxes | 390 / 400 |
| Worst-case planned lines | 260 / 300 |

The refactored source uses 14 `request.security()` and 6 `request.security_lower_tf()` call sites (20 total). Three HTF bias and three HTF context requests return UDT objects rather than large tuples. Three six-field entry streams plus three seven-field projection streams use 39 tuple fields. The plot-count proxy remains at 64 because all 64 `alertcondition()` calls remain and there are no other plot-producing calls. Actual execution-time, history and object behaviour still require TradingView chart testing.

**Vela character-limit status:** The readable canonical source is 304,185 characters, down 174,121 characters (36.4%) from the five-slot baseline of 478,306. The generated compact export is 180,058 characters, 19,942 characters below Vela's 200,000-character limit. The export is generated from the canonical source by `scripts/build_vela_compact.py`; it preserves string literals and Pine built-in namespace members (for example, `ta.atr()` and `input.price()`), collects single-line function declarations, and performs a reverse-mapping round-trip check. Its minified identifiers make it unsuitable for manual maintenance. The export is within the stated size limit, but saving and compiling it in Vela and compiling the canonical source in TradingView remain unverified.

## Documentation

- [Product specification](docs/PRODUCT_SPEC.md) — behaviour, requirements, defaults and status.
- [Architecture](docs/ARCHITECTURE.md) — data flow, per-slot isolation, lifecycles and resource constraints.
- [Architecture decisions](docs/DECISIONS.md) — methodology and implementation decisions.
- [Test plan](docs/TEST_PLAN.md) — Python reference scenarios and outstanding TradingView validation gates.

## Release boundary

The source branch has not yet been compiled in TradingView. A green repository CI run will mean only that Python reference tests and static source checks passed at that commit; it will not establish Pine compiler acceptance, chart-runtime correctness, alert delivery or proof of non-repainting behaviour.
