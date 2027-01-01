# Evidence: original files, unchanged

Byte-for-byte copies of the research packages, as delivered. File names, versions and wording are the originals. **They are kept as history and contain statements that were corrected later.**

| Folder | What it is | Date (UTC) | Current? |
|---|---|---|---|
| [first_study_recovered](first_study_recovered/README.md) | Reports of the first study (NO-GO), recovered text | 31 Dec 2026, 08:50–12:26 | History. Different rules |
| [strategy_atlas](strategy_atlas/1_STRATEGY_AND_CHART_INDEX.md) | First chart atlas: 37 charts of what the script does, 18 questions, 11 defects | 31 Dec 2026, 12:52 | Defects: yes. Rules: superseded by the package below |
| [strategy_evidence_package](strategy_evidence_package/README.md) | Final specification, 57 charts, 307 rule runs, the 817-part experiment with all results | 31 Dec 2026, 17:21 | Experiment: frozen and final. Liquidity rules: superseded by V2 to V4 |
| [liquidity_investigation](liquidity_investigation/2_INVESTIGATION.md) | V1 | 31 Dec 2026, 18:42 | Superseded |
| [liquidity_investigation_v2](liquidity_investigation_v2/2_INVESTIGATION.md) | V2 | 31 Dec 2026, 19:00 | Superseded |
| [liquidity_investigation_v3](liquidity_investigation_v3/3_INVESTIGATION.md) | V3 | 31 Dec 2026, 19:18 | Superseded |
| [liquidity_decision_guide](liquidity_decision_guide/DECISION_GUIDE.md) | Six questions with charts D1 to D6 | 31 Dec 2026, 19:41 | Questions answered; see document 3 |
| [liquidity_investigation_v4](liquidity_investigation_v4/3_INVESTIGATION.md) | V4, latest | 31 Dec 2026, 21:07 | **Latest specification checkpoint** |

## Known statements in these files that no longer hold

| Where | Statement | Now |
|---|---|---|
| `strategy_evidence_package`: README, rule E6 in document 1, title of chart R15A, EA preparation | "No entry against untouched equal lows"; suggested limit of 1R | SUPERSEDED. Withdrawn by the user's clarification (V2) |
| `strategy_evidence_package`, `liquidity_decision_guide` and others | Half is closed at 3R, sometimes worded as "your targets" or as what the source does | The 3R partial is confirmed. **Half is only a test ASSUMPTION.** The source marks 3R and gives no size |
| `liquidity_investigation_v4`, rule B1 | "The reference is the 50-candle swing" marked as a rule | OPEN DECISION R1. The user later asked that neither 20 nor 50 be chosen |
| V1 to V3 | R15A is refused, or its start is conditional | V4: the previous day's low counts as taken; the equal lows are not established |
| `strategy_evidence_package/research/rule_tests` and scripts | Paths under `/tmp/...` | The scripts are published as they ran. Set your own folder first |

More: [chronology and superseded conclusions](../09_CHRONOLOGY_AND_SUPERSEDED.md).

## Left out on purpose

- `tables/levels_per_signal.csv` of V1 and V2: one identical file, 129,464,212 bytes, above GitHub's 100 MB limit. SHA-256 `577b480eacd4e475e6f60391afbca54b964529aa4e469460cc310872f06b5000`. It is rebuilt by `liquidity_investigation/research/levels.py` from the event logs and prices. V1 and V2 mention it by name; the file itself is not here.
- Raw prices. Their redistribution terms were not verified. See [the manifest](../ARTIFACT_MANIFEST.md).

Checksums of every file here: [`../manifest/evidence_files.sha256`](../manifest/evidence_files.sha256).
