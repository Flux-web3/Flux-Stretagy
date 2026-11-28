# Liquidity & Market Structure Engine

A multi-market TradingView overlay indicator built with Pine Script v6. It analyses market structure, liquidity, two-leg setups, blocks and multi-timeframe context. It does not place trades or guarantee outcomes.

**Repository:** [Flux-web3/Flux-Stretagy](https://github.com/Flux-web3/Flux-Stretagy)  
**Current source:** [Pine indicator](pine/liquidity_structure_engine.pine)  
**Status:** First-pass implementation in draft PR #5. TradingView compilation and chart-runtime validation are still outstanding.

## Implemented capabilities

- **Market structure:** Confirmed swing and internal pivots; HH/HL/LH/LL; separate wick and close BOS/CHoCH events; two-sided wick ambiguity handling.
- **Liquidity:** Intermediate/long-term swing levels, prior day/week/month and rolling 52-week extremes, session references, equal-high/low pools, custom references and separately tracked actionable sweep zones.
- **Two-leg parent setups:** Both directions require a qualifying intermediate/long-term liquidity sweep and a confirmed four-pivot sequence. Option A requires first-leg momentum and a matching swing/internal BOS in either directional leg; its entry OB comes from leg one. Option B requires no first-leg momentum or BOS, then second-leg momentum plus BOS and a protected second-leg extreme; its entry OB comes from leg two. Pullback-only BOS and CHoCH-only evidence do not qualify.
- **Blocks:** Owner-defined breaker lifecycle and first-pass causal mitigation blocks with explicit source/target identity. Conventional order, rejection, reclaimed and FVG-associated block families remain separate pending work.
- **HTF context:** Three independent HTF slots for confirmed liquidity, swing/internal structure and three-candle FVG context.
- **HTF directional regime:** A separate confirmed HTF bias timeframe. Strong bias requires matching swing structure, swing bias, recent BOS and displacement. Aligned parent setups are classified as continuations. Countertrend setups require a fresh opposing swing-liquidity sweep/reclaim, then opposing BOS/CHoCH, then displacement in that order; accepted cases are labelled **scalp-only**. Countertrend permission is independently configurable, and HTF diagnostics can annotate accepted, neutral and rejected parent candidates.
- **LTF context:** One LTF entry-confirmation scanner plus three independent lower-timeframe FVG projection slots. Projection zones associate only with the correct parent leg (Option A first leg, Option B second leg), require full source-interval containment, retain parent lineage and track 50% midpoint mitigation.
- **Identity and alerts:** Run-scoped IDs and bounded lifecycle storage for supported entity families. Dynamic alerts provide analytical context; they do not execute trades.

The HTF regime filter sits above Option A/Option B qualification. It cannot supply missing parent sweep, momentum, BOS or protected-extreme evidence, and it does not change which leg supplies the entry OB. All LTF entries use a configurable hard stop cap (default 8 Forex pips; non-Forex symbols use ticks) and TP1 at 3R. Countertrend stops sit beyond the immediate p2 pivot with a default 1.5-pip/tick buffer and exit at the nearest opposing liquidity beyond TP1. Other entries use the parent-protected stop and select a final opposing liquidity target between 10R and 20R by default. A qualifying liquidity target is required before an entry price is accepted. These are analytical levels; the indicator does not submit or manage orders.

## Not implemented

Developing/provisional signals; broader imbalance classification; displacement-zone projection (bounds and lifecycle are not yet defined); generalized per-module timeframe overlays; conventional optional block families; confluence scoring; complete annotation customization/preservation; durable IDs across reloads; and TradingView runtime verification.

## Validation

TradingView Premium Bar Replay is **not** a prerequisite. The repository includes independent Python reference-contract tests, a conservative Pine source static audit and a GitHub Actions workflow.

Run locally from the repository root:

```bash
python -m compileall -q tests scripts
python scripts/static_audit.py
python -m unittest discover -s tests -v
```

These checks do not parse, compile or execute Pine. Python tests validate independent reference models and synthetic scenarios; they do not prove equivalence with the production Pine code. TradingView's Pine Editor is the authoritative compiler. After compilation, inspect ordinary historical charts, confirmed live-bar behaviour, alerts and post-reload consistency. Premium Bar Replay is optional.

## Resource envelope

| Resource | Current source |
|---|---:|
| `request.security()` call sites | 12 |
| `request.security_lower_tf()` call sites | 4 |
| Combined request tuple elements | 104 |
| `alertcondition()` calls | 64 |
| Other plot-producing calls | 0 |
| Dynamic `alert()` call sites | 6 |
| Worst-case planned boxes | 390 |
| Declared `max_boxes_count` | 400 |

The static audit checks selected lexical, delimiter and resource constraints. Its request-call-site count is a conservative guard, not a count of unique TradingView request contexts. Its plot-producing call-site count is only a regression proxy, not an exact Pine plot-count calculation; series-valued plot arguments can consume additional counts. The current source has 64 `alertcondition()` calls and no other plot-producing calls. The box budget is a configured worst-case estimate; actual runtime resource and execution-time behaviour still requires chart testing. Pine drawings are script-managed and cannot be click-converted into native user drawings.

## Documentation

- [Product specification](docs/PRODUCT_SPEC.md) — product behaviour, requirements, defaults and implementation status.
- [Architecture](docs/ARCHITECTURE.md) — components, data flow, lifecycles, repaint policy and resource constraints.
- [Architecture decisions](docs/DECISIONS.md) — accepted methodology and implementation decisions.
- [Test plan](docs/TEST_PLAN.md) — deterministic reference cases and outstanding TradingView validation gates.

## Development status

PR #5 contains the current HTF directional-regime implementation and premium-independent validation additions. It remains a draft until the user can compile and inspect the indicator in TradingView. Do not treat CI success as Pine compiler acceptance, chart-runtime correctness, alert-delivery evidence or proof of non-repainting behaviour.
