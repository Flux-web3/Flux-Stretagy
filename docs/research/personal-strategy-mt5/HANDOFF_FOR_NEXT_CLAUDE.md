# Handoff for the next Claude

Written on 1 January 2027. **You do not need the earlier conversation or any temporary folder.** Everything you need is here, linked, or listed as missing.

**In five lines**

1. The user has a personal trading strategy in PineScript and wonders whether it should become an MT5 EA.
2. The answer so far is **NO-GO**. No EA exists and none is authorised.
3. The unchanged script **cannot produce an entry**, because of two defects. A repaired research copy was tested on 11 Forex pairs and gold: Forex lost money, gold is inconclusive.
4. Afterwards the user clarified how liquidity works. This is **version 4**. It has never been run on prices.
5. **Your first task is to settle six open questions with the user (R1 to R6), one at a time, with the charts.** Nothing else is authorised.

## 1. What this project is, and is not

| It is | It is not |
|---|---|
| The user's own strategy: liquidity grab, two-leg move, break, return to a zone, confirmation on a lower timeframe | TickScalper, FortaFlow, Spatium or Synodos. Those are separate products. Take no rules, settings or code from them |
| Research and specification | Permission to write an EA, connect a broker, trade, deploy, or change the script |

## 2. Where everything is

| Item | Reference |
|---|---|
| Repository | https://github.com/Flux-web3/Flux-Stretagy (public) |
| Canonical script | [`pine/liquidity_structure_engine.pine`](../../../pine/liquidity_structure_engine.pine) |
| Baseline commit, `main` | `601bf8b7d3ab4d77d9170304b549f571bd6de7a4` |
| Script SHA-256 | `3b0efa9b5e01d4149671d35d28b1d9522b15e48cc2039866685839aade9ac867` |
| Documentation branch | `claude/festive-pasteur-fh54a7`. Not merged, no pull request |
| Evidence commit | `8a0b2fb3611faa9a6113b9ac65c038c154b92eda`. The guides beside the evidence came in later commits on the same branch |
| Notion | [Hub page](https://app.notion.com/p/4481ae148ede813d89abf39e21c8e83a). All pages: [list below](#notion-pages) |
| Evidence | [`evidence/`](evidence/README.md), unchanged originals |
| Hashes and missing items | [ARTIFACT_MANIFEST.md](ARTIFACT_MANIFEST.md) |

### Notion pages

They repeat the main content, with tables and charts. The repository is the full record.

| Page | ID |
|---|---|
| Parent: [MT4 + MT5 Expert Advisor — Technical Specification, Build & Validation v0.1](https://app.notion.com/p/3ff1ae148ede81e8a576ef0acd3ba5a2) | `3ff1ae14-8ede-81e8-a576-ef0acd3ba5a2` |
| [Hub: Personal Strategy → MT5 Research Handoff](https://app.notion.com/p/4481ae148ede813d89abf39e21c8e83a) | `4481ae14-8ede-813d-89ab-f39e21c8e83a` |
| [01 Status and verdict](https://app.notion.com/p/4481ae148ede814ca4fcd8ca55056192) | `4481ae14-8ede-814c-a4fc-d8ca55056192` |
| [02 Strategy specification](https://app.notion.com/p/4481ae148ede81709c36ed3a90e40f2b) | `4481ae14-8ede-8170-9c36-ed3a90e40f2b` |
| [03 Decisions D1 to D6, R15A and open register](https://app.notion.com/p/4481ae148ede8168b58bc98c7ff1f648) | `4481ae14-8ede-8168-b58b-c98c7ff1f648` |
| [04 Source baseline, defects and repair status](https://app.notion.com/p/4481ae148ede81618223e3dd35a5014b) | `4481ae14-8ede-8161-8223-e3dd35a5014b` |
| [05 History: V1 to V4, chronology, superseded conclusions](https://app.notion.com/p/4481ae148ede81f7b020d478af68d2bb) | `4481ae14-8ede-81f7-b020-d478af68d2bb` |
| [06 The 817-part experiment: method, data, reconciliation](https://app.notion.com/p/4481ae148ede81d1b37fe26071b6b38e) | `4481ae14-8ede-81d1-b37f-e26071b6b38e` |
| [07 The 817-part experiment: results](https://app.notion.com/p/4481ae148ede8168af71d9692f1f9661) | `4481ae14-8ede-8168-af71-d9692f1f9661` |
| [08 Limitations, readiness and next phase](https://app.notion.com/p/4481ae148ede81f283adc9e292d60fa6) | `4481ae14-8ede-81f2-83ad-c9e292d60fa6` |
| [09 Artifact index](https://app.notion.com/p/4481ae148ede8191b28cfc6e10811882) | `4481ae14-8ede-8191-b28c-fc6e10811882` |
| [10 Handoff for the next Claude](https://app.notion.com/p/4481ae148ede811db7b4d10b014e8575) | `4481ae14-8ede-811d-b7b4-d10b014e8575` |

The parent is an existing, separate EA framework whose signal functions are empty stubs. Its text says the strategy is still missing. **Having this archive below it does not authorise putting the strategy into that framework.**

## 3. Milestones

| # | Milestone | Kind of evidence | Result |
|---|---|---|---|
| 1 | First study, EURUSD, GBPUSD, USDJPY 2021–2025 | REPORTED BY PRIOR RESEARCH | NO-GO. Repaired variants no better than random entries |
| 2 | Chart atlas, 50 drawn scenarios | SYNTHETIC | 11 defects, 18 questions |
| 3 | User corrects and confirms the rules | USER-CONFIRMED | Rules S1 to O7 |
| 4 | Research copy and rule tests | SYNTHETIC | 307 runs, 559 checks, 0 failed; 24 wrong copies caught |
| 5 | **817-part experiment**, frozen 31 Dec 2026, 17:10 UTC | HISTORICAL DATA TEST, REPRODUCED by a second program of the same author | Forex negative, gold inconclusive |
| 6 | Liquidity V1 to V3, decision guide | RETROSPECTIVE ANALYSIS, reading | Refusal rule E6 withdrawn |
| 7 | **Liquidity V4** | Specification | Six answers; R1 to R6 left |

More: [chronology](09_CHRONOLOGY_AND_SUPERSEDED.md).

## 4. Current truth

**The strategy** ([full specification](02_STRATEGY_SPECIFICATION.md)): an important, established low is taken → leg 1, a higher low, leg 2 → leg 2 **closes** clearly beyond leg 1 and a significant high breaks → an order block, or else an imbalance, supplies the zone → price leaves and returns for the first time → the entry timeframe confirms → stop behind the structure plus a buffer, partial at 3R, final target at liquidity. Shorts mirror it.

**The frozen result**, Forex 15m/1m, after costs:

| | Trades | Average | 95% range | Profit factor | Total | +3R, against random |
|---|---|---|---|---|---|---|
| Half at 3R (**assumed share**), rest at a level 10R–20R | 400 | **−0.39R** | −0.58 to −0.19 | 0.57 | −157.5R | 22.0% / 22.3% |
| Everything at 3R | 823 | **−0.26R** | −0.36 to −0.14 | 0.71 | −210.0R | 22.1% / 22.1% |
| Gold, 5-pip buffer, half at 3R (assumed share), rest at a level | 34 | −0.19R | −0.78 to +0.59 | 0.76 | −6.3R | Too few trades |
| Gold, 5-pip buffer, everything at 3R | 73 | +0.10R | −0.32 to +0.58 | 1.13 | +7.3R | Too few trades |

- No entry mode, buffer, timeframe pair or session had a range above zero. [All tables](07_EXPERIMENT_RESULTS.md).
- Costs are not the only problem: the first row is −0.16R before any cost.
- **This applies only to the rules that ran.** It says nothing about version 4, the original script, or the user's own trading.

**The script** ([defects](08_DEFECTS_AND_REPAIRS.md)): unchanged and unfixed.

| Defect | Line | Effect |
|---|---|---|
| Comparison with `na` | 1623 | No entry plan ever |
| Blocks used up by the next candle | 3558–3575 | Nearly all blocks dead at birth |
| No invalidation after a touch | 1583–1596, 3781 | Plans after the stop was hit |
| Default trend filter on a 4h chart | 3511–3526 | Rejects every 4h setup |
| Compiled size (CE10117, PR #10) | Whole file | TradingView may reject it. **Native compile UNVERIFIED** |

**Two lifecycles, never mixed:** a boundary break *ends* an entry zone but *starts* a breaker's wait for a retest. Breakers never affect entries.

## 5. Do not repeat

| Do not | Why |
|---|---|
| Rerun the 817-part experiment, or the first study | Final. The same rules give the same answer. A new run needs materially changed, written rules and the user's approval |
| Filter old trades with new rules and call it a test | That is RETROSPECTIVE ANALYSIS. New rules change which setups exist |
| Call zero entries of the original "unprofitable" | It is a code defect |
| Give a repaired copy's results as the original's | They are different programs |
| Bring back "no entry near equal lows" or a 1R limit | The user withdrew that reading |
| Say half is closed at 3R | Nobody set a size |
| Say R15A breaks a rule | In version 4 nothing invalidates it |
| Call the check independent | Separate code, same author |
| Invent thresholds | Ask, or mark as ASSUMPTION before seeing results |

## 6. Outstanding decisions

Charts, full wording and consequences: [document 3, Part B](03_DECISIONS_AND_OPEN_QUESTIONS.md#part-b-the-six-chart-decisions-version-4). **The main answers are given. Do not ask D1 to D6 again. Ask only the "Ask" column.**

| ID | Chart | The user said | Competing readings | Ask |
|---|---|---|---|---|
| **R1** | [D1](evidence/liquidity_investigation_v4/charts/D1_which_range_must_break.png) | "I select point A on the chart. Use the 50-candle swing structure on the same timeframe" | Point a **is** the 20-candle low (0.841745). The 50-candle low (0.837695) breaks at c (wick) and d (close, four days later). With 20, D2 is established; with 50 it is not | Which did you mean? If 50: wick or close, and does D2 still count? |
| **R2** | [D2](evidence/liquidity_investigation_v4/charts/D2_how_are_the_visits_counted.png) | "2, 3, 3, while 5 is the sweep" | Visit 2 = double, 3 = triple, 4 = still the same triple, 5 = sweep | Is that reading right? |
| **R3** | [D3](evidence/liquidity_investigation_v4/charts/D3_line_zone_or_average.png) | "Everything must be cleared" | 20:45 went 0.05 pips too far, yet counts as a visit. Maybe prices within 0.10 ATR are the same position. Not confirmed | Is that how you see it? If not, what makes the difference? |
| **R4** | [D4](evidence/liquidity_investigation_v4/charts/D4_which_setups_must_wait_for_a_triple.png) | "…should not proceed while the relevant triple liquidity remains untaken" | Every triple on the stop side; or only some, by age, distance or other evidence | What makes a triple relevant? |
| **R5** | [D5](evidence/liquidity_investigation_v4/charts/D5_when_has_the_level_been_taken.png) | "A, B and C" | The full sequences are accepted. Shorter ones are unknown | Would B count after candle 1? C after candle 2 or 3? |
| **R6** | [D6](evidence/liquidity_investigation_v4/charts/D6_which_target_would_you_choose.png) | "A is for partial profit-taking when price reaches 1:3 … B represents equal highs … depending on how strong the liquidity is" | A is printed at **2.0R**. 3R is the green line without a letter. B is at 4.2R | Partial at 3R or at A? How much? What is strong? One target or stages? Below 10R? |
| 7–11 | – | – | Session levels, level age, level memory, stop buffer, session clock | [Register](03_DECISIONS_AND_OPEN_QUESTIONS.md#part-c-open-decision-register) |
| – | [R04](evidence/strategy_evidence_package/charts/R04_the_zone_is_used_up_by_the_first_return_even_before_confirma.png) | The first return uses the zone up, once price has left it | When has price "left"? One clear candle was only assumed | Show an example and ask |

**R15A** ([chart](evidence/liquidity_investigation_v4/charts/L1_r15a_under_version_4.png)): the previous day's low counts as taken. That it started the setup is **reconstructed**, not logged. The equal lows were not established under 20 or 50 candles, so the triple rule does not apply.

**Evidence needed for each:** the user's own word, ideally on one more chart example. Results cannot decide any of them.

## 7. Next phase

| Step | What | Started? |
|---|---|---|
| **1** | **Settle R1 to R6, then 7 to 11 and "left the zone"** | **No. This is your task** |
| 2 | Exact written rules with accept and refuse drawings | No |
| 3 | New research copy | No. Needs separate approval |
| 4 | Rule tests on invented candles (22 cases listed in V4) | No |
| 5–7 | Replay the examples; new examples for the user's eye; counts without profit | No. Each needs approval |
| 8–9 | Limits in writing, one run on known prices, one on unused prices | No. Each needs approval |

Details: [document 10](10_LIMITATIONS_READINESS_NEXT_PHASE.md). **Never settle an ambiguity by choosing the reading that gives better results.**

## 8. Startup instructions

1. Read this page to the end.
2. Check the canonical script: commit `601bf8b`, hash above. Read [document 1](01_SOURCE_AND_BASELINE.md). If the hash differs, find out what changed before using any line number.
3. Read the [specification](02_STRATEGY_SPECIFICATION.md) and the [decision register](03_DECISIONS_AND_OPEN_QUESTIONS.md).
4. Read [versions 1 to 4](04_LIQUIDITY_V1_TO_V4.md) and **look at charts D1 to D6 and R15A yourself**.
5. Read the frozen experiment: [method](06_EXPERIMENT_METHODOLOGY.md), [results](07_EXPERIMENT_RESULTS.md).
6. Check that the GitHub and Notion links above open.
7. Give the user a short status report that says what is confirmed, what is negative, what is open.
8. Continue only with the next authorised task: step 1 above. Ask **R1 first**, because R4 and the meaning of D2 depend on it.

Work only from this archive, not from the earlier account's history.

**How the user likes it:** short, plain sentences; charts they can look at; one decision at a time; no invented numbers; open points said openly.

## 9. Known gaps in this archive

- Raw prices are not included; their terms were not verified. Sources and hashes are listed.
- One 129 MB table and the package of the first study are not included. See the [manifest](ARTIFACT_MANIFEST.md).
- Evidence files are originals and contain superseded sentences. See [document 9](09_CHRONOLOGY_AND_SUPERSEDED.md).
- Nobody outside this research has checked it.
