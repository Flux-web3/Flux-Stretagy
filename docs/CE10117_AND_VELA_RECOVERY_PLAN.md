# Pine compiler and VELA recovery plan

**Status:** generated main and fallback builds (indicator + core library each) implemented (ADR-042, section below); native TradingView compilation still outstanding.

## Baseline before the library split (historical)

The figures here and in the build-by-build sections were recorded at the time and are out of date. Current sizes are in "Generated indicator + core library" below and in the README.

- Canonical Pine v6 source: `pine/liquidity_structure_engine.pine`.
- TradingView deliverable is generated from canonical source as an indicator plus an imported core library (ADR-042). It is no longer a byte copy.
- VELA export is generated from canonical source by `scripts/build_vela_compact.py`; current export is 187,349 characters, below the 200,000-character source ceiling previously reported for VELA.
- Latest published-runtime CI passed on PineTS 0.13.1: 209 Python tests, static audit, export reproducibility, canonical and compact PineTS smoke tests over 120 synthetic bars, and Vela PineEngine adapter smoke test with 0 runtime warnings.
- These tests do not prove TradingView compilation or hosted VELA browser rendering.
- The reported TradingView result remains CE10117 at 134,860 compiled tokens against a 100,256 limit (34,604 over).
- The reported hosted VELA runtime error remains `n.size is not a function`. It has not reproduced in the Node adapter. Native browser verification is still required.

## No-cost VELA verification paths

Do not make TinyFish or another paid browser automation wallet a project dependency.

1. **User's own browser (primary native check):** open `https://vela.luxalgo.com`, load the compact export from this branch, and run it on a chart. Share the complete error panel and chart/editor screenshot through ChatGPT screen sharing or an uploaded screenshot. This tests the actual hosted VELA runtime and browser renderer without paying for automation.
2. **Repository CI (automated regression):** retain the pinned, published PineTS 0.13.1 + VELA PineEngine adapter smoke tests. They are repeatable, free within available GitHub Actions quota, and useful for catching source/runtime regressions, but must not be labelled native VELA verification.
3. **Optional public-page browser smoke test:** a GitHub Actions Playwright job may inspect whether the VELA public application loads and whether a public editor is available without authentication. It must stop at any login wall. It cannot use the user's authenticated session and is not a substitute for the user's native chart run.
4. **Local browser automation:** Playwright can be run on the user's own PC at no additional service cost, but it should only be added after confirming the app's editor workflow and any authentication requirements. Do not store TradingView/VELA credentials in GitHub or commit browser profiles/cookies.

### VELA `n.size` source-trace result

The VELA minifier's alias mapping was reconstructed using the same symbol collection and alias allocation rules as `scripts/build_vela_compact.py`:

- Canonical source contains 1,880 declared symbols in the current alias map.
- Every generated user-symbol alias is two characters; `n` is not a generated alias.
- The compact VELA export contains **zero** occurrences of `n.size`.
- The canonical source contains 114 `array.size(...)` calls, but no direct instance-style `.size()` calls.
- The source contains no `label.all`, `line.all`, `box.all`, `linefill.all`, `polyline.all`, or `table.all` references.

Therefore the screenshot's `n.size is not a function` cannot currently be mapped to a literal Pine expression or a minifier alias. It is more likely being emitted inside the transpiler/runtime or the browser chart-rendering layer. This is a narrowing result, not proof of which internal component is responsible. The isolated baseline/array/drawing probes are designed to separate those possibilities.

### Minimal VELA diagnostic scripts

Three small scripts have been added so the hosted editor can be tested without loading the full strategy:

1. [Baseline plot](../pine/vela_diagnostic_baseline.pine) — checks basic editor/compiler/chart execution.
2. [Array-size probe](../pine/vela_diagnostic_array.pine) — checks `array.new`, `array.push`, and `array.size` without drawings.
3. [Drawing probe](../pine/vela_diagnostic_drawings.pine) — creates one line, one label, and one box on the last bar.

For the free native check, open VELA in your own browser and load each script separately, in that order. If the baseline works but the array probe fails, the issue is likely in array execution. If both pass but the drawing probe fails with `n.size is not a function`, that strongly isolates the issue to drawing-object handling or the chart renderer. If all three pass but the full strategy fails, we will narrow the full script's data-dependent execution path.

The same three probes now run in CI through PineTS; the drawing probe also runs through the VELA PineEngine adapter and asserts that a line, label, and box are emitted without warnings. These automated checks are diagnostics only: a successful Node adapter run does not replace the hosted VELA browser test.

## CE10117: library extraction feasibility

TradingView's official library model is the only currently identified route that can remove substantial implementation code from the importing indicator's compiled token budget. Imported library code is compiled separately; the importing indicator remains subject to its own 100,256-token limit. The total imported-library compiled size is subject to a separate aggregate limit. See the official [Pine libraries documentation](https://www.tradingview.com/pine-script-docs/concepts/libraries/) and [script limitations](https://www.tradingview.com/pine-script-docs/writing/limitations/).

A library must be published before it can be imported. A personal/private indicator can import a private library. A public indicator must import a public library. All published libraries are open-source, so publishing a library publicly exposes its source. Confirm publication/privacy before making a library publication part of the release plan.

### First isolated library prototype

A non-production prototype exists at `pine/library_candidate_fvg_core.pine`. It wraps the canonical `f_process_ltf_fvg_candidates` function as an exported function in a Pine v6 library declaration. The function has no references to indicator-global variables and only accepts typed arrays/scalars, making it a low-coupling first extraction.

The prototype is deliberately **not imported by the production indicator**. Regression tests at `tests/test_library_candidate_parity.py` compare the extracted function body with the canonical function after changing only its exported name. This protects against silent logic drift while the library boundary is validated. The prototype still requires native TradingView library compilation before it can be considered usable.

### Additional HTF library prototype

A second isolated prototype now exists at `pine/library_candidate_htf_core.pine`. It moves the canonical confirmed HTF structure and regime functions into a Pine v6 library and exports their `HtfContext` and `HtfBiasResult` UDTs. These functions are called as expressions inside the existing `request.security()` calls, so their request-context and one-bar confirmation semantics must be preserved exactly when integrating them.

The parity test now checks both prototypes: the LTF FVG processor plus the HTF UDT definitions and both HTF functions. This proves source-body parity in the repository; it does not prove TradingView library compilation or equivalent request-context behavior. Both prototypes remain disconnected from the production indicator.

### Third isolated library prototype: entry-scanner helpers

A third prototype, `pine/library_candidate_entry_core.pine`, now contains three additional functions:

- `scanFirstLeg` — first-leg FVG scan and zone creation (canonical function: 4,467 characters). The original bullish/bearish color globals are explicit parameters.
- `firstLegMomentum` — first-leg displacement/FVG evidence (1,387 characters). The original ATR global is an explicit series parameter.
- `firstLegOriginOb` — origin order-block scan (2,024 characters). The original ATR global is an explicit series parameter.

These functions use chart series and drawing APIs, which the official Pine library documentation permits in exported functions subject to the documented restrictions. The prototype has exact-body parity tests after only the above dependency substitutions and exported-name changes. It remains disconnected from production and still needs native TradingView compilation. No compiled-token savings are claimed until the importing indicator is actually compiled.

### Fourth isolated library prototype: LTF projection association

A fourth prototype, `pine/library_candidate_projection_core.pine`, contains the 5.4 KB canonical `f_associate_ltf_fvgs` function. It receives the two original color globals as explicit parameters and otherwise preserves its array mutations, box creation/deletion, alert text, and return value. This is called at six production call sites (three LTF slots for each parent direction), so a later import would need six call-site rewrites. Exact function-body parity is now tested. The function's use of `alert()` is permitted in an exported library function; the consuming indicator must call it to expose the alert trigger. Native TradingView compilation remains mandatory.

### Fifth isolated library prototype: deterministic state helpers

A fifth prototype, `pine/library_candidate_state_core.pine`, groups four low-coupling functions: mitigation-target queueing, session containment, stale-sequence eviction, and protected-liquidity selection. They have no dependencies on indicator-global variables; their array inputs and scalar configuration are explicit parameters. The combined prototype is approximately 4.0 KB and is guarded by exact function-body parity tests. These are lower-priority token-reduction candidates than the larger entry, projection, and HTF modules, but they provide clean reusable boundaries.

### First extraction candidates

| Function | Source size | Global references in function body | Assessment |
|---|---:|---:|---|
| `f_process_ltf_fvg_candidates` | 6,731 chars | 0 | Best first extraction. Array-based algorithm, no drawing API, no script-global dependencies. |
| `f_confirmed_htf_context` | 5,549 chars | 0 | Good candidate. Uses chart series and persistent local state; preserve call-site/request.security semantics exactly. |
| `f_confirmed_htf_bias` | 5,416 chars | 0 | Good candidate. Uses chart series, ta functions, and persistent local state; preserve its existing HTF request and one-bar confirmation offset. |
| `f_process_entry_scanner` | 39,726 chars | 34 | High-value candidate but not a direct move. It depends on arrays, input/config values, series state, drawing helpers, and several other functions. Requires explicit context/config UDTs and typed exported parameters. |
| `f_process_double_leg` | 38,738 chars | 119 | Highest complexity. It depends on many state collections, config values, series values, drawing objects, and helper functions. Requires multiple grouped UDTs and careful sequencing. |

The dependency counts above were obtained from a top-level declaration/reference audit of the current canonical source. They are planning data, not compiled-token savings estimates.

### Proposed extraction sequence

1. **Create a versioned library prototype from pure/low-coupling helpers first.** Move the LTF FVG candidate processor and the confirmed HTF context/bias functions into a candidate Pine v6 library. Keep all call sites, request.security expressions, offsets, and output UDT fields unchanged.
2. **Native-compile the library and a minimal importing harness.** A PineTS pass is not sufficient. Record the library's own compile result and the importer result in TradingView.
3. **Measure the importer token count.** Do not infer savings from source characters or moved lines. The compiler's CE10117 report is the measurement.
4. **If the first extraction is insufficient, group entry-scanner state.** Define exported UDTs for entry OB state, liquidity state, trade-plan drawing handles, and scanner configuration. Move the large scanner body and its private helpers into the library; pass series/config values explicitly.
5. **Then assess double-leg state.** Group its projection FVG, first-/second-leg FVG, first-leg OB, liquidity, setup, and regime state into cohesive UDTs. Keep the original per-bar call order and mutation semantics.
6. **Keep platform builds distinct but generated from one canonical implementation.** TradingView uses the published library import. VELA must receive a self-contained flattened source bundle before compact minification; it must not be given an unresolved TradingView import.

### Library constraints to enforce

- Every exported function parameter must have an explicit type.
- Any UDT exposed by an exported parameter/return type must itself be exported.
- Exported functions cannot silently read the importing indicator's input variables or global state; pass required values through typed parameters or UDT fields.
- Do not move `input.*()` declarations, indicator declaration, plot/alert output orchestration, or chart-specific rendering responsibilities into the library without verifying the applicable Pine restriction.
- Preserve stateful `var` semantics and the current request.security evaluation context. A change in call location or request context can alter results even when the function body looks identical.
- Library publication and version pinning are release dependencies. Do not change the production import path until a library version has been published and verified.

## Regression requirements

For each extraction stage:

- Compare the old and new source logic, including function call order and all array/drawing mutations.
- Run static audits and Python reference tests.
- Run PineTS and Vela PineEngine adapter smoke tests on canonical and VELA-flattened outputs.
- Compare signals, alert conditions/messages, labels, boxes, lines, and state transitions on identical historical fixtures.
- Run native TradingView compile and native VELA chart execution before accepting the stage.
- Keep the PR draft and unmerged until all release gates pass.

## Decision needed before library publication

Choose the TradingView publication model:
- **Private library:** appropriate while the importing indicator is personal/private. It avoids public listing and public access, but TradingView still publishes libraries as open-source; users granted access to import a private library can inspect its source. The importing indicator must also remain private/personal.
- **Public library:** required if the importing indicator is to be published as a public script. The library source is publicly available/open-source under TradingView's library rules.

Do not publish either form until the library source has passed native compilation and the intended publication model is confirmed.


## Single-indicator, in-script token-reduction build (2026-12-19)

The current direction is to retain one self-contained TradingView indicator. No second indicator and no imported Pine libraries are part of this build.

Build 1 groups the eight parallel liquidity-level storage arrays into the typed `LiquidityLevelStore` context. The existing arrays are still allocated and mutated in the same order; the context stores references to those same arrays. All 35 `f_store_liquidity_level` call sites now pass one context object instead of eight array arguments. Scalar arguments, line creation, labels, retention/eviction order, and array mutations are unchanged. A dedicated structural regression test checks the type fields, reference initialization, helper signature, and all 35 call sites.

The canonical source and TradingView export remain byte-identical. The compact Vela export was regenerated mechanically from the canonical source; its lexical minifier round-trip was checked against the previous committed Python-generated export before regenerating. This is export synchronization only, not a Vela runtime validation.

Current canonical source: 340,317 characters / 4,318 lines. The previous source was 345,287 characters / 4,306 lines. The 4,970-character reduction is a source-size measurement, **not** a compiled IL-token measurement. No native TradingView compile has been performed, so CE10117 remains unresolved until the editor reports a compiled count below 100,256.

This UDT grouping is a bounded first reduction, not a claim that a single-file refactor has solved the 34,604-token excess. The next pass must prioritize larger repeated request/expression blocks and measure actual compiler output after each coherent change. If a self-contained script cannot reach the compiler ceiling without removing strategy behavior, stop rather than silently weakening or deleting features and return with the measured trade-off for approval.

Validation available in this build:
- Canonical and TradingView source equality checked.
- Compact-export generation port matched the previous committed Python-generated export byte-for-byte before regenerating the updated export; updated output is 186,523 characters, below the 200,000-character cap.
- Lexical string/comment and delimiter scan: no errors.
- Request call sites remain 14 `request.security` + 6 `request.security_lower_tf`.
- Alert call sites remain 64 `alertcondition` + 6 dynamic `alert`.
- No `while` loops introduced.
- GitHub Actions returned no workflow run for the new head at the time of this update; automated CI is therefore **not yet verified**.
- Native TradingView compilation, compiled IL count, historical behavior parity, and live chart rendering remain open release gates.


## Single-indicator, in-script token-reduction build 2 (2026-12-19)

Build 2 applies the same typed-context pattern to LTF FVG projection association without changing the indicator into multiple scripts or using imports.

Two context UDTs now group references to the existing arrays:
- `LtfFvgCandidateStore`: seven arrays for each of the three independent LTF candidate ledgers.
- `LtfProjectedFvgStore`: thirteen shared arrays for projected-zone identity, geometry, lifecycle metadata, and next-ID state.

The `f_associate_ltf_fvgs` helper now accepts 12 parameters instead of 30. All six production call sites (three LTF slots × bullish/bearish parent directions) pass the appropriate slot-specific candidate context and the shared projected-zone context. The helper's eligibility checks, duplicate-association identity (slot + source confirmation time + parent setup ID), box creation, retention/eviction order, alert payload, and return count remain unchanged. Existing arrays remain the same array objects; the UDTs hold references to them.

The experimental projection-library prototype and structural tests were updated to match the new canonical helper signature. The library remains a non-production artifact; the indicator does not import it.

Build 2 source: 338,808 characters / 4,350 lines. Build 1 source: 340,317 characters / 4,318 lines. This is a further 1,509-character reduction. The line count increased because UDT fields and initializers are explicit. These character counts do not establish compiled IL savings.

Static verification on the updated source:
- Canonical and TradingView source files are byte-identical.
- LTF association helper: 30 parameters reduced to 12; six call sites use contexts.
- No old candidate/projected array parameter names remain in the helper body.
- All three candidate contexts and the shared projection context are initialized from the original arrays.
- Lexical scan: balanced delimiters, no unterminated strings, no structural lexical errors.
- Existing request call counts unchanged: 14 `request.security` and 6 `request.security_lower_tf`.
- Existing alert counts unchanged: 64 `alertcondition` and 6 dynamic `alert` calls.
- No `while` loops introduced.
- Python reference tests and static audit passed in workflow run 50433097643. The PineTS/VELA runtime stage was still in progress at the time of this documentation update.
- Native TradingView compilation and compiled IL measurement remain open release gates.


## Single-indicator, in-script token-reduction build 3 (2026-12-19)

Build 3 applies typed storage contexts to the breaker and HTF FVG drawing helpers:

- `BreakerStore` groups the 12 existing breaker lifecycle arrays. `f_store_breaker` now takes 9 parameters instead of 20; all four call sites pass the shared context.
- `HtfFvgStore` groups the 9 existing HTF FVG arrays. `f_store_htf_fvg` now takes 11 parameters instead of 19; all three call sites pass the shared context.

Both UDTs hold references to the existing arrays initialized in the original first-bar block. Box creation, ID/slot metadata, state initialization, retention/eviction order, and return values remain as before. No lifecycle processing was moved or removed.

Build 3 source: 338,573 characters / 4,379 lines, compared with Build 2 at 338,808 characters / 4,350 lines. This is a further 235-character reduction; the line count increased because of explicit type fields and initializers. Parameter-count reductions are measurable, but actual compiled IL savings remain unmeasured.

Static verification:
- Canonical and TradingView sources remain byte-identical.
- Breaker helper: 20 → 9 parameters; four call sites use `breakerStore`.
- HTF FVG helper: 19 → 11 parameters; three call sites use `htfFvgStore`.
- LTF projection helper remains 30 → 12 parameters with all six call sites on typed contexts.
- Existing request and alert call counts remain 14 `request.security`, 6 `request.security_lower_tf`, 64 `alertcondition`, and 6 dynamic `alert`.
- Lexical scan has balanced delimiters and no unterminated strings; no `while` loops introduced.
- Compact VELA export regenerated and round-trip checked; VELA remains outside the current user-facing release focus.
- Python reference tests and static audit passed in workflow run 50433275469; PineTS/VELA runtime stage is pending/in progress.
- Native TradingView compile and compiled IL count remain mandatory open gates.


## Generated indicator + core library (2026-12-26, ADR-042)

**Why in-script refactoring cannot close the gap:**

- **Proxy calibration.** The two native CE10117 reports match a lexical token count of the source: 134,860 IL against 42,678 lexical tokens (3.16), and 127,953 against 40,243 (3.18).
- **Required reduction.** Reaching about 95,000 IL needs roughly 30,000 lexical tokens, a 25% cut.
- **Duplication ceiling.** A normalized duplicate scan finds at most about 6,600 lexical tokens in repeated code, even after mapping bull/bear, high/low, top/bottom and slot digits. Deduplication alone cannot reach the target.
- **Earlier refactors.** The context-UDT refactors removed about 6,900 IL. They did not change the order of magnitude.

**Documented compiler behaviour used** (TradingView Limitations and Libraries pages):

- Libraries compile separately.
- Imported library code does not count toward the importing script's 100,256 tokens. The total across imported libraries is capped at 1,000,000.
- Each library is itself limited to 100,256 tokens.
- Personal scripts saved in the Pine Editor may import private libraries.

**Implementation:** `scripts/build_tradingview_split.py` is a deterministic, test-guarded syntactic transform of the canonical source:

- all types and 37 of 40 functions (32 in the fallback build) move to `LiquidityStructureEngineCore`;
- every global those functions read becomes an explicit, typed leading parameter;
- the three functions that read history of a global series stay in the indicator. This is a conservative rule, not a proven need: all three are called on every bar (ADR-042).

**Results:**

| File | Lexical tokens | Proxy IL (×3.18) | Native result |
|---|---:|---:|---|
| Canonical single file | 40,243 | 127,973 | CE10117, 127,953 reported |
| Indicator | 23,515 | ≈74,800 | not yet compiled |
| Core library | 20,862 | ≈66,300 | not yet compiled |
| Fallback indicator (library version 2) | 26,818 | ≈85,300 | not yet compiled |
| Fallback core library | 16,568 | ≈52,700 | not yet compiled |

**Verification performed:**

- Exact structural round-trip tests between the outputs and the canonical source.
- PineTS 0.13.1 checks that each indicator + library pair matches the canonical source on labels, lines, boxes, alerts and scanner state. The main-build drawing check has passed in CI; the later checks have passed locally and run in CI once pushed.
- Local stress equivalence on five seeds and on 5/15/60-minute charts.
- A mutation check proving the comparison detects a one-token change.

**Next native gate:**

Follow `docs/TRADINGVIEW_TEST_GUIDE.md`. It starts with an unpublished compile of the main library. Record the result here, whether success or the exact error text.

If TradingView rejects a library-specific construct, use the fallback where the guide says it helps; otherwise extend the generator's keep rule. Do not hand-edit the outputs.
