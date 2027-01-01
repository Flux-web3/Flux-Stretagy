# Defects and repair status

**The canonical script is unfixed.** Every repair below exists only in research copies or in patches that were never applied.

## Defects that stop or distort entries

| # | Defect | Where (canonical) | Effect | How it was found |
|---|---|---|---|---|
| **1** | The scanner compares `candidateParentObId != scannerState.fLastConfirmedParentObId`. The second value starts as `na`, and a comparison with `na` is never true | 1623 | **No entry plan can ever appear** | Runs in both studies. Also ADR-043 in open PR #10 |
| **2** | A touched block can no longer be invalidated | 1583–1596 with 3781 | A plan can appear **after its stop was already hit** | Runs in both studies |
| **3** | The scan timeout is silent | 1580–1999 | Nobody sees why nothing happened | Run with the limit lowered to 100 |
| **4** | The candle right after a block counts as its retest | 3558–3575, 3675 | Nearly all blocks are dead **before** they are confirmed | Runs in both studies |
| **5** | The default 4h trend filter cannot judge a 4h chart | 3511–3526 | **Every 4h setup is rejected** at default settings. The 817-part test confirms: 0 setups in 11 parts | Runs |
| 6 | Reuse of one sweep is recorded, never checked | 3336–3425 | One sweep can start two setups | Run |
| 7 | A touch during another scan is lost | 1612–1623 | Some valid returns are missed | Reading only |
| 8 | Block age is counted from two different candles | 3558–3575, 3762–3833 | Expiry differs before and after confirmation | Reading only |
| 9 | A long scalp stop is one tick wider than a short one | 1920–1933 | 1.0 against 0.9 pip | Run |
| 10 | Documents quote a limit of 200 entries that no longer exists | TEST_PLAN T-27, A-09 | Wrong documentation | Reading only |
| 11 | TradingView compile error CE10117, about 128,000 to 135,000 tokens against a limit of 100,256 | Whole file | **The script may not load at all** | Reported in PR #10. UNVERIFIED here |

Defects 1 and 4 are independent: repairing only one still gives zero entries.

**Therefore:** zero entries from the original script prove nothing about profit. And no result of a repaired copy is a result of the original.

## Level handling (gaps against the user's rules)

| Gap | Where | Status |
|---|---|---|
| Equal levels are an average line, used up by any amount beyond | 2246, 2664–2773 | Conflicts with D3 |
| Close-based takings start nothing | 2677–2690, 2756–2761 | Conflicts with D5. Repaired in the research copy with assumed numbers, not for equal levels |
| No structural break, visit count or triple | 2227–2261 | Missing everywhere |
| Nearest target 10R–20R only | 1934–1960 | Conflicts with D6 |
| Only the newest 150 levels are remembered | 1132, 655–683 | Open, topic 9 |
| Session opens used up on their first candle | 2572–2648 | Open, topic 7 |
| Asia session 00:00–09:00 in Tokyo time | Session inputs | Suspected mistake; user has not answered |

**Faults of the test setup itself, not of the script:** 52-week levels never existed in it; only 30 days of higher-timeframe history per part.

## Copies and patches

| Copy | Repairs | Evidence | Applied? |
|---|---|---|---|
| First study: variants A and B, `reconciled_clean.pine` | 1, 4, and 2 in some variants | 132 checks, then 75 checks, all passed (SYNTHETIC; REPORTED BY PRIOR RESEARCH). Files not available | No |
| [proposed_changes.patch](evidence/strategy_atlas/proposal/proposed_changes.patch), SHA-256 `a4e0557a…d1f3b` | 1, 2, 3, 10, documents, four tests, regenerated exports | 16 comparison runs: only the two stop-breach cases changed. All repository tests passed on the patched copy | **No** |
| [research.pine](evidence/strategy_evidence_package/research/research.pine), SHA-256 `d4e56ac2…d49a3` | 1, 2, 4 and the user's rules before V2. For 4h setups the **test** used a daily filter (5) | 307 rule runs, 559 checks; 817 parts | Research copy only |
| [canonical_rules.patch](evidence/strategy_evidence_package/proposal/canonical_rules.patch), SHA-256 `cc9e0054…915cf` | The same rules, for the canonical file: 466 lines added, 45 removed | `git apply --check` passes. Same labels as the research copy in five drawn cases | **No** |

### Before anyone thinks of applying a patch

1. It needs the user's explicit approval. This archive does not ask for it.
2. Both patches are **older than version 4** and lack its rules.
3. `canonical_rules.patch` breaks nine existing tests that look for old text or counts, uses two of the three scanner slots for one setup, and would make the Vela file 205,389 characters (limit 200,000).
4. Neither was compiled in TradingView. CE10117 would still stand in the way.

## Compile status by lane

| Lane | Canonical script | Research copy |
|---|---|---|
| Repository's static audit and 207 Python tests | Pass. They do not run Pine | – |
| PineTS 0.13.1, offline | Runs | Runs; used for everything here |
| **Native TradingView** | **UNVERIFIED**; PR #10 reports a failure | **UNVERIFIED** |
| MT5 | Nothing exists | Nothing exists |
