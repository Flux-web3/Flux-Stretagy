# Personal strategy → MT5: research archive

Documentation and evidence for one question: **does the user's personal PineScript strategy deserve an MT5 Expert Advisor (EA)?**

**Status on 1 January 2027: NO-GO. No EA exists.** The strategy rules are still being completed (version 4). The one large price test gave negative Forex results and inconclusive gold results, and it covers only the older rule set it ran.

**New here? Start with [HANDOFF_FOR_NEXT_CLAUDE.md](HANDOFF_FOR_NEXT_CLAUDE.md).** It is written to be enough on its own.

**Same archive in Notion:** [Personal Strategy → MT5 Research Handoff](https://app.notion.com/p/4481ae148ede813d89abf39e21c8e83a)

## Documents

| # | Document | Content |
|---|---|---|
| – | [HANDOFF_FOR_NEXT_CLAUDE.md](HANDOFF_FOR_NEXT_CLAUDE.md) | Master handoff: state, findings, what not to repeat, next task, startup steps |
| 1 | [Source and baseline](01_SOURCE_AND_BASELINE.md) | Canonical file, commit, hash, pull requests, what the script does and does not do |
| 2 | [Strategy specification](02_STRATEGY_SPECIFICATION.md) | The whole strategy, stage by stage, with status of every rule |
| 3 | [Decisions and open questions](03_DECISIONS_AND_OPEN_QUESTIONS.md) | Confirmed decisions, and 51 open questions, each above the chart that shows it |
| 4 | [Liquidity research, versions 1 to 4](04_LIQUIDITY_V1_TO_V4.md) | What each version said, what was withdrawn and why |
| 5 | [Image register](05_CHART_INDEX.md) | Every picture: what it shows, rule, question, kind, hash. Full list in [images.csv](manifest/images.csv) |
| 6 | [Experiment methodology](06_EXPERIMENT_METHODOLOGY.md) | The 817-part test: data, costs, execution, statistics, reconciliation, reproduction |
| 7 | [Experiment results](07_EXPERIMENT_RESULTS.md) | Complete result and sensitivity tables |
| 8 | [Defects and repair status](08_DEFECTS_AND_REPAIRS.md) | Every source defect, what was repaired where, what is verified |
| 9 | [Chronology and superseded conclusions](09_CHRONOLOGY_AND_SUPERSEDED.md) | Order of events; statements that no longer hold |
| 10 | [Limitations, readiness and next phase](10_LIMITATIONS_READINESS_NEXT_PHASE.md) | What the evidence cannot show, and the staged plan |
| 11 | [Artifact manifest](ARTIFACT_MANIFEST.md) | Every artifact, published or not, with hashes |
| 12 | [Session-based and multi-timeframe divergence research design](11_SESSION_AND_MULTI_TIMEFRAME_DIVERGENCE_RESEARCH_DESIGN.md) | Session and overlap testing; HTF and LTF divergence; event-order matrix; cross-pair mapping; 20 new research-design questions |

## Evidence

[`evidence/`](evidence/README.md) holds **unchanged copies** of the original reports, charts, scripts, test results and event logs. Some of their statements are superseded. Read [document 9](09_CHRONOLOGY_AND_SUPERSEDED.md) before quoting them.

## Scope

| Inside | Outside |
|---|---|
| The user's personal strategy in `pine/liquidity_structure_engine.pine` | TickScalper (separate HFT platform), FortaFlow, Spatium and Synodos (separate products). No rule, broker setting or code comes from them |
| Research, specification, evidence | EA code, broker connection, demo or live orders, deployment |

Nothing in this folder is used by the script, the tests or the build. The `.pine` files and patches under `evidence/` are research copies. **None is applied to the canonical script, and none is meant for trading.**

## Evidence labels

| Label | Meaning |
|---|---|
| VERIFIED IN CANONICAL SOURCE | Read in, or run from, the unchanged script at the baseline commit |
| VERIFIED IN RESEARCH COPY | Holds for the modified research copy only |
| USER-CONFIRMED | The user said it |
| REPORTED BY PRIOR RESEARCH | From the first study; not reproduced here |
| REPRODUCED | Computed a second time by a separate program (same author) |
| SYNTHETIC TEST ONLY | Shown on invented candles. Proves rule-following, never profit |
| HISTORICAL DATA TEST | Chronological simulation on recorded prices |
| RETROSPECTIVE ANALYSIS | Filtering or replaying finished results. Not a chronological test |
| ASSUMPTION | A value chosen so that a test could run. Not a rule |
| HYPOTHESIS, UNVERIFIED, NOT TESTED | As they say |
| SUPERSEDED | Once stated, no longer valid |
| OPEN DECISION | Only the user can settle it |
