# Liquidity & Market Structure Engine

A multi-market TradingView overlay indicator built with Pine Script v6. It analyses market structure, liquidity, two-leg setups, blocks and multi-timeframe context. It does not place trades or guarantee outcomes.

**Repository:** [Flux-web3/Flux-Stretagy](https://github.com/Flux-web3/Flux-Stretagy)  
**Canonical source:** [Readable Pine indicator](pine/liquidity_structure_engine.pine): edit this file only.  
**TradingView scripts:** [indicator](pine/liquidity_structure_engine_tradingview.pine) + [core library](pine/liquidity_structure_engine_tradingview_core_library.pine), generated from the canonical source (ADR-042). The single file exceeds TradingView's compiled-token limit (CE10117); imported library code does not count toward the indicator's limit.  
**Vela export:** [Compact Pine v6 export](pine/liquidity_structure_engine_vela.pine) — 174,361 characters (25,639 below Vela's reported 200,000-character limit). Use this generated file in Vela; the readable canonical source is too large for that editor. Its internal identifiers are shortened, while user-facing strings and logic are preserved.  
**Current version:** Branch `fix/pine-compiler-recovery` (draft PR #10). Static audit, Python tests, PineTS 0.13.1 runs of the canonical, Vela and TradingView indicator+library files, and indicator+library equivalence with the canonical run pass. **Native TradingView compilation and Vela chart execution are not yet verified.**

## Which file to paste where

| Platform | File | Size | Limit that applies |
|---|---|---:|---|
| TradingView, step 1: compile, then publish privately | `pine/liquidity_structure_engine_tradingview_core_library.pine` | 162,278 chars; 20,862 lexical tokens | 100,256 compiled tokens for the library itself |
| TradingView, step 2: Pine Editor | `pine/liquidity_structure_engine_tradingview.pine` | 188,086 chars; 23,515 lexical tokens | 100,256 compiled tokens; library code excluded |
| Vela (PineTS) | `pine/liquidity_structure_engine_vela.pine` | 174,361 chars | 200,000 characters (reported) |

TradingView steps:
1. Follow the [TradingView test guide](docs/TRADINGVIEW_TEST_GUIDE.md). It starts by compiling the library **unpublished**, then covers private publishing, the indicator, risk checks and what to report.
2. Use the fallback pair (`..._tradingview_fallback_core_library.pine` and `..._tradingview_fallback.pine`, library version 2) only when the guide says so.
3. When the canonical source changes, TradingView gives the re-published library the next number. The import line must match that number. Version 2 is reserved for the fallback.

**Known defect:** the lower-timeframe entry scanner never arms in the current source, so its confirmations and alerts do not appear. The fix changes strategy output and awaits an owner decision ([ADR-043](docs/DECISIONS.md)).

The canonical single-file source compiled to 127,953 tokens. The split was estimated from lexical tokens calibrated against two native results (3.16–3.18 IL tokens per lexical token): about 74,800 for the indicator and 66,300 for the library. This is a proxy, not a compiler measurement.

These files and the fallback pair are generated from the canonical source by `python scripts/build_vela_compact.py`; `--check` fails if any is stale. Never edit them by hand. Vela memory note: PineTS uses about 3 MB per chart bar with the default LTF slot, so keep unused LTF slots disabled and load moderate history.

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

Python reference tests exercise independent models and static source contracts; they do not prove production Pine behaviour. CI also installs PineTS 0.13.1 and runs the canonical source on deterministic synthetic EURUSD data. That smoke test exercises PineTS execution, the runtime family used by Vela-PineTS, but it is not the Vela chart UI or TradingView's compiler. TradingView Pine Editor remains the authoritative Pine compiler. After compilation, inspect ordinary historical charts, confirmed live-bar behaviour, alerts, lower-timeframe history availability and post-reload consistency. Premium Bar Replay is optional.

## Cross-runtime compatibility hardening

The compatibility branch addresses runtime differences without removing the strategy logic:

- Replaced every PineTS-unsupported `while` loop with a bounded `for` loop. Array eviction still removes the exact excess entries; the FVG range search retains a logarithmic binary-search bound.
- The six lower-timeframe request tuples return `int(time)` and `int(time_close)` rather than raw timestamp built-ins, avoiding PineTS tuple timestamp-object handling.
- The three HTF regime `request.security()` calls are top-level. Disabled or invalid slots use a neutral chart-timeframe fallback and remain excluded by the downstream validity gates.
- The 161 persistent arrays and three scanner state objects are constructed once on the first bar, rather than using large `var` initializers with repeated side effects in PineTS.

ADR-041 adds two runtime fixes found by executing the source on PineTS 0.13.1. A same-timeframe UDT `request.security()` returns `na` there, so an all-`na` `HtfContext.new()` is substituted. Explicit `by -1` loop steps are mis-transpiled, so all 20 became equivalent implicit descending loops. ADR-041 also ports the lifecycle and retention corrections from `audit/full-pinescript-review`, and computes session containment without `time_close(session)`, whose end boundary differs in PineTS.

No entry, exit, risk, timeframe, liquidity, structure, FVG, breaker, mitigation or alert rule is intentionally removed by these changes. The static audit and regression tests lock the request/alert counts and the compatibility transformations. See ADR-040 for the rationale and validation boundary.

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

**Vela character-limit status:** The readable canonical source is 318,994 characters, so it must not be pasted into Vela. The generated compact export is 174,361 characters, 25,639 characters below the reported 200,000-character limit. `scripts/build_vela_compact.py` generates the export from the readable source; it preserves strings and Pine built-in namespace members (for example, `ta.atr()` and `input.price()`) and checks a reverse-mapping round trip. The shortened identifiers make the export unsuitable for manual editing. The source-side size and round-trip checks pass; saving/running the export in Vela is still a separate platform check.

## Documentation

- [Product specification](docs/PRODUCT_SPEC.md) — behaviour, requirements, defaults and status.
- [Architecture](docs/ARCHITECTURE.md) — data flow, per-slot isolation, lifecycles and resource constraints.
- [Architecture decisions](docs/DECISIONS.md) — methodology and implementation decisions.
- [TradingView test guide](docs/TRADINGVIEW_TEST_GUIDE.md) — manual steps, publishing, risks R1–R4 and what to report.
- [Test plan](docs/TEST_PLAN.md) — Python reference scenarios and outstanding TradingView validation gates.

## Release boundary

Neither the main nor the fallback build has been compiled in TradingView (the single canonical file was rejected with CE10117), and the Vela export has not yet been run in the Vela app; both are owner-run release gates. A green repository CI run will mean only that Python reference tests and static source checks passed at that commit; it will not establish Pine compiler acceptance, chart-runtime correctness, alert delivery or proof of non-repainting behaviour.
