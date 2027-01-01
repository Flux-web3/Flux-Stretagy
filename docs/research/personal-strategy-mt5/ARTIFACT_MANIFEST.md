# Artifact manifest

What exists, where it came from, whether it is published, and what is missing. Checked on 1 January 2027.

- Original folders lay under `/tmp/claude-0/s/455726357394/scratchpad/` (written `S/` below). **That folder is temporary. Assume it is gone.**
- Every picture with its version, kind, meaning, questions, hash and direct address: [images.csv](manifest/images.csv), readable as the [image register](05_CHART_INDEX.md).
- Hash of every published evidence file: [evidence_files.sha256](manifest/evidence_files.sha256). Check with `cd evidence && sha256sum -c ../manifest/evidence_files.sha256`.
- Inspected: all of them. Every file was searched for e-mail addresses, keys and account data, and nothing was found. Charts were looked at when they were made.
- Notion column: page titles in the [Notion hub](HANDOFF_FOR_NEXT_CLAUDE.md#notion-pages).

## 1. Published evidence, unchanged

| Artifact | Original path | Purpose | Files | Complete? | Safe? | SHA-256 of the delivered zip | GitHub | Notion |
|---|---|---|---|---|---|---|---|---|
| Strategy evidence package | `S/atlas3` | Final specification, 57 charts, tests, 817-part experiment | 485 | Yes. All 485 hashes equal the frozen list | Yes | `d32269105b3cf8f057c67bfc550c201f5b9eab1f360493b97def4ba9fbad5ed0` | [folder](evidence/strategy_evidence_package) | 04, 06, 07 |
| Strategy atlas | `S/atlas` | First 37 charts, 11 defects, first patch | 93 | Yes | Yes | `4ae0019966c36edbee6617f55b2ae8a206a37d44fe6a9fa6afbe8f30671e36d5` | [folder](evidence/strategy_atlas) | 05, 08 |
| Liquidity V1 | `S/liq/liquidity_investigation` | First liquidity study | 30 | Without one 129 MB table | Yes | `04d7b29389e351ab48050aaa68fa0ec8a6fc94f0d73592f8ec9fb0948216dfd0` | [folder](evidence/liquidity_investigation) | 05 |
| Liquidity V2 | `S/liq/liquidity_investigation_v2` | Correction | 42 | Without the same table | Yes | `dc3a9bd406299e0ab354d29f6b6485c59dd74aa4f949366678ab2fa566bff139` | [folder](evidence/liquidity_investigation_v2) | 05 |
| Liquidity V3 | `S/liq/liquidity_investigation_v3` | Structure, retests, triples | 29 | Yes | Yes | `bb69eeb8e709a88176babd51f6954fe25a1cf3efec66fe4419c7e8ab12b86419` | [folder](evidence/liquidity_investigation_v3) | 05 |
| Decision guide | `S/liq/liquidity_decision_guide` | Six questions, D1 to D6 | 13 | Yes | Yes | `a7a6495819381c092b68895fa85ebac530230fa62093c9373b3e88a3c51bd752` | [folder](evidence/liquidity_decision_guide) | 03, 05 |
| **Liquidity V4** | `S/liq/liquidity_investigation_v4` | **Latest checkpoint** | 17 | Yes | Yes | `1f55c831526bb3e29a1bede90b8d7a17e9e9bd56e1eb6b26cc4796ad75de8aef` | [folder](evidence/liquidity_investigation_v4) | 03, 05 |
| First study, texts | Another session, `final/` | NO-GO report, specification, intent check, plan | 4 | Recovered text; two files match their recorded size | Yes | – | [folder](evidence/first_study_recovered/README.md) | 01, 05 |

### Key files inside

| File | SHA-256 |
|---|---|
| [research.pine](evidence/strategy_evidence_package/research/research.pine) | `d4e56ac27c805318ffbca1aee280da3f02f1e2e28c3fd17d858311db6ede49a3` |
| [research_s.pine](evidence/strategy_evidence_package/research/research_s.pine), as run | `a1ea8993eeddaae3ab651aedacd32da9206b5b3b5645a00bf77ebbf00adc947c` |
| [canonical_rules.patch](evidence/strategy_evidence_package/proposal/canonical_rules.patch), not applied | `cc9e0054130d33acddd63b77f586a41fb92f2e108776c1ddbdeff34364e915cf` |
| [proposed_changes.patch](evidence/strategy_atlas/proposal/proposed_changes.patch), not applied | `a4e0557a0527f1f5462cf05b37f31bcf5351393420b0046b4652394721ed1f3b` |
| [manifest_817.csv](evidence/strategy_evidence_package/research/results/manifest_817.csv) | `56458e4dbf4bc6e30229dda8a2a42e628f84ba8866085b156b0f3186d3e0a02a` |
| [raw_events.zip](evidence/strategy_evidence_package/research/raw_events.zip), 817 event logs | `e4d62eb419d5d54a1551db6fb4bb42ffa8152c7d900c8e33dc6e810420826c1a` |

**About publicity.** The repository is public. Charts 15A to 15F are the user's own TradingView pictures; they show prices and position tools, but no name, account number or position size. One crop of the same kind is in `question_images/`; the line with the TradingView account name was cut off. The uncropped pictures are not published. The event logs hold the script's messages and counts, no candles. The charts with recorded prices show short excerpts. The full price files are not published.

## 2. Canonical source

| Artifact | Path | SHA-256 | State |
|---|---|---|---|
| Canonical script | `pine/liquidity_structure_engine.pine` at `601bf8b` | `3b0efa9b5e01d4149671d35d28b1d9522b15e48cc2039866685839aade9ac867` | Unchanged |

## 3. Not published

| Artifact | Original path | Why | How to get it back |
|---|---|---|---|
| FXCM minute prices, 3,774 weekly files | `S/lab/raw` | Redistribution rights not verified | `dl.sh`; compare with [the hash list](manifest/raw_price_files_not_published.sha256) |
| Exness gold ticks, 36 monthly files | `S/lab/gold` | The same; also 2 GB | `gold_dl.sh`; same hash list |
| `tables/levels_per_signal.csv` of V1 and V2 (identical) | `S/liq/…/tables` | 129,464,212 bytes, above GitHub's limit | `levels.py` in V1's `research/`. SHA-256 `577b480eacd4e475e6f60391afbca54b964529aa4e469460cc310872f06b5000` |
| `research_f.pine` and the 24 wrong copies | `S/lab/pine` | Generated | `mk.py` and `mut.py`. Hash of `research_f.pine`: `05a9c4a1defbeb4ecd194e06bd1dccfb2408e8941a421dabcca2e67043a057a7` |
| Prepared prices, temporary outputs, runtime libraries, 5.4 GB in all | `S/lab`, `S/work`, `S/work2` | Derived from the prices, or third-party code | Rebuild |
| Intermediate charts | `S/atlas2` | Older drafts of the same charts | Not needed |
| Patched copies of the repository | `S/proposal`, `S/rp` | Equal to baseline plus a published patch | Apply the patch to a copy |
| The delivered zip files | `S/*.zip` | Same content as the folders | Hashes above. The user received them as downloads |

Download addresses are in [document 6](06_EXPERIMENT_METHODOLOGY.md#3-data). They were working on 31 December 2026 and may change. Check the providers' terms before any use.

## 4. Missing, and could not be recovered

| Artifact | Last known place | Identity | Effect |
|---|---|---|---|
| First study's package: harness, variants, event logs, data hashes | Temporary folder of another session; delivered to the user there | `LMS_research_package.tgz`, 5,228,996 bytes, SHA-256 `c6c69e15033cac5e1b25f5cc1753c0ee0dc125f4b9185959e92c0fe0f0c4262d` | The first study's numbers stay REPORTED BY PRIOR RESEARCH |
| First study's corrected copy, `reconciled_clean.pine`, its change file and 75 checks | The same | No hash recorded | None for the current work; `research.pine` replaced it |
| The first study's oldest report, `LMS_strategy_audit_report.md` | The same | – | None. The recovered report says it replaces it |
| A list of trades the user really took | Never existed here | – | The user's own judgement was never measured |
| A TradingView compile result | Never existed here | – | Compile status UNVERIFIED |
