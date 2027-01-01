# Session-Based and Multi-Timeframe Divergence Research Design

**Status:** research design requested by the user on 1 January 2027.  
**Authority:** USER-CONFIRMED RESEARCH DIRECTION; not yet a strategy-rule amendment.  
**Execution status:** NOT TESTED. No new backtest, data acquisition, strategy implementation, or EA work is authorised by this design note alone.

## 1. Purpose

Extend the personal strategy research programme beyond aggregate performance. The study is to determine:

1. Whether the strategy behaves differently in Asian, Frankfurt, London, New York and relevant overlapping sessions.
2. Whether cross-instrument divergence provides useful information before an entry.
3. Whether divergence on the **higher timeframe**, **lower timeframe**, or **both** has different effects.
4. Which order and timing of higher-timeframe setup, higher-timeframe divergence, lower-timeframe setup/confirmation and lower-timeframe divergence produces robust differences.
5. Whether these effects vary across Forex majors, Forex minors/crosses, gold and indices.
6. What other repeatable patterns are worth investigating, without promoting post-hoc observations into strategy rules.

This document records a correction to the earlier proposed programme: divergence must **not** be framed only as a lower-timeframe filter. Higher-timeframe divergence, lower-timeframe divergence, their independent effects, their interaction, their order of appearance and conflicting signals all require separate test instances.

The user's stated trading workflow is an important reference case: identify a higher-timeframe setup on the candidate instrument, then inspect a correlated instrument on the lower timeframe for divergence/confluence before taking the candidate instrument's lower-timeframe entry. The research must test that workflow, but must not assume it is the only useful configuration.

## 2. Scope and status labels

This is the user's personal PineScript strategy research. It is not TickScalper, FortaFlow, Spatium or Synodos.

The canonical source remains \`pine/liquidity_structure_engine.pine\`. It must remain unchanged unless separately authorised. No MT5 EA, broker connection, orders, deployment or integration is authorised here.

Use these evidence labels:

- **USER-CONFIRMED RESEARCH DIRECTION:** explicitly requested by the user.
- **PROPOSED TEST INSTANCE:** a candidate experiment, not a confirmed strategy rule.
- **HYPOTHESIS:** an explanation to investigate.
- **OPEN DECISION:** requires the user's answer.
- **NOT TESTED:** no price test has been run.
- **NOT A STRATEGY RULE:** a test variation must not be represented as the user's intended live method.

The prior 817-part experiment remains frozen and applies only to the older model it tested. The V4 liquidity specification has not yet been tested chronologically. Do not present new session/divergence results until the strategy specification and data/test protocol have been sufficiently frozen.

## 3. User-confirmed direction from this discussion

The user confirmed the following research requirements:

1. Analyse performance by individual trading session, including Asian, Frankfurt, London and New York.
2. Analyse session overlaps, rather than only the four named sessions in isolation.
3. Cover Forex majors, Forex minors/crosses, gold and indices.
4. Investigate cross-pair/cross-instrument divergence as a possible confluence before a candidate instrument's trade.
5. Test divergence on **both higher and lower timeframes** to determine which is more useful.
6. Test configurations where higher-timeframe setup and higher-timeframe divergence occur before moving to the lower timeframe to seek an entry setup.
7. Test configurations where a higher-timeframe setup is followed by lower-timeframe divergence and lower-timeframe entry confirmation.
8. Test configurations where both higher- and lower-timeframe divergence are present alongside the setup.
9. Test further meaningful sequences and combinations. The user explicitly prefers a broad set of test instances ("the more tests the merrier").
10. Do not restrict the study to one preselected divergence model. Compare the models and report their differences.

The user said that the previous proposed research direction was otherwise correct; the divergence component is the specific correction being made here. Do not infer that the user has approved any particular divergence definition, session clock, pair mapping, threshold, or final filter.

## 4. Timeframe and event notation

For each candidate instrument and setup:

- **HTF:** the higher timeframe on which the candidate strategy setup is identified.
- **LTF:** the lower timeframe used to inspect/confirm the entry.
- **Candidate instrument (C):** the instrument whose trade is being evaluated, e.g. GBPUSD.
- **Reference instrument (R):** a potentially related instrument used only to observe divergence, e.g. EURUSD.
- **H:** valid HTF strategy setup event on C.
- **D-H:** divergence observation on the HTF between C and R.
- **S-L:** candidate strategy's LTF entry setup/structure event on C.
- **D-L:** divergence observation on the LTF between C and R.
- **E:** candidate entry trigger/decision on C.
- **F:** modelled fill on C.

Preserve the user's existing timeframe mappings:
- A 4H setup may use 15M or 30M for entry execution.
- A 1H, 30M or 15M setup may use 1M–5M for entry execution.

Do not assume a single fixed HTF/LTF pairing where the user's existing rules allow more than one. Record the exact pair for each trade and report strata separately.

A divergence observation is only eligible if all required bars had actually closed and the information was available at the decision time. Do not use a future HTF close or an incomplete reference-instrument bar.

## 5. Multi-timeframe divergence experiment matrix

### 5.1 Mandatory control and factorial groups

At minimum, create the following distinct model groups. Each is a separate test instance, not a choice of one preferred implementation.

| ID | HTF strategy setup | HTF divergence | LTF strategy setup/confirmation | LTF divergence | Purpose |
|---|---|---|---|---|---|
| DV-00 | Yes | No | Yes | No | Baseline control |
| DV-01 | Yes | Yes, before H | Yes | No | HTF divergence precedes/qualifies HTF setup |
| DV-02 | Yes | Yes, during HTF setup formation | Yes | No | HTF divergence develops with setup |
| DV-03 | Yes | Yes, after H but before LTF decision | Yes | No | HTF divergence as later confluence |
| DV-04 | Yes | No | Yes | Yes, before S-L | LTF divergence precedes LTF setup |
| DV-05 | Yes | No | Yes | Yes, during S-L formation | LTF divergence develops with LTF setup |
| DV-06 | Yes | No | Yes | Yes, after S-L but before E | User's example: HTF setup, then LTF divergence before entry |
| DV-07 | Yes | No | Yes | Yes, at E decision window | Divergence present at entry decision |
| DV-08 | Yes | Yes | Yes | Yes | Both HTF and LTF divergence |
| DV-09 | Yes | Yes, before H | Yes | Yes, before S-L | Both levels confirm before their respective setups |
| DV-10 | Yes | Yes, before H | Yes | Yes, after S-L | HTF divergence first; LTF divergence late |
| DV-11 | Yes | Yes, during/after H | Yes | Yes, before S-L | LTF divergence appears before HTF divergence is fully established |
| DV-12 | Yes | Yes | Yes | Yes, with same directional interpretation | Concordant HTF/LTF divergence |
| DV-13 | Yes | Yes | Yes | Yes, with opposing interpretation | Conflicting HTF/LTF divergence |
| DV-14 | Yes | Neutral/absent | Yes | Yes | LTF divergence without HTF divergence |
| DV-15 | Yes | Yes | Yes | Neutral/absent | HTF divergence without LTF divergence |
| DV-16 | Yes | Divergence appears only after the HTF setup | Yes | No | Test later HTF confluence without look-ahead |
| DV-17 | Yes | No | Yes | Divergence appears only after E | Negative-control/look-ahead audit only; never use as a trading filter |
| DV-18 | Yes | Yes | No qualifying S-L | Yes or No | Descriptive study of HTF setup follow-through and failure; no trade unless the strategy's LTF entry requirements occur |

The core four-way comparison must always be reported: **neither timeframe, HTF only, LTF only, both**. Timing/sequence variants are then broken out inside those groups.

### 5.2 Sequence variants to test explicitly

Do not collapse the following event orders into one group:

1. D-H → H → S-L → E.
2. H → D-H → S-L → E.
3. H → D-H → D-L → S-L → E.
4. H → D-H → S-L → D-L → E.
5. H → D-L → S-L → E.
6. H → S-L → D-L → E.
7. H → S-L and D-L form in the same LTF decision window → E.
8. D-H → H → D-L → S-L → E.
9. D-H → H → S-L → D-L → E.
10. H → D-L → D-H → S-L → E, only where D-H can be known before E without using an unclosed bar.
11. H → S-L → D-H → D-L → E, only where both observations are available before E.
12. H → S-L → D-L → E where HTF and LTF divergence agree.
13. H → S-L → D-L → E where HTF and LTF divergence conflict.

Sequence 10–13 are not permission to use future data. If the order cannot occur without an incomplete bar or look-ahead, mark that combination impossible or redesign it using the last completed bar.

### 5.3 Strategy entry integrity

For all DV groups:
- The candidate instrument's HTF and LTF strategy rules remain unchanged.
- Divergence is an added observation/confluence variable, not a replacement for the candidate instrument's liquidity, structure, two-leg, order-block/imbalance or entry rules.
- No trade is created solely because divergence exists if the candidate strategy does not produce a valid entry.
- Retain all eligible baseline setups in the analysis, including divergence-negative and neutral cases.
- Distinguish a divergence filter (excludes trades) from a divergence confluence (stratifies/records trades) and from a divergence-triggered research hypothesis.
- Do not optimise divergence thresholds against the final test period.

## 6. Divergence definitions to separate, not blend

The user has not yet selected an operational definition. Test/compare candidate types separately, subject to user clarification and the existing liquidity rules:

1. **Relative swing divergence:** C forms a corresponding new swing high/low while R does not form the corresponding swing.
2. **Liquidity sweep divergence:** C clears a relevant established liquidity zone while R leaves its corresponding zone uncleared, or the reverse.
3. **Equal-high/low divergence:** the instruments differ in whether their relevant equal-high/low liquidity zones are established, revisited or fully cleared.
4. **Timing divergence:** corresponding liquidity/structure events occur in one instrument before the other.
5. **Relative strength/weakness:** one instrument holds a corresponding structure while the other breaks it.
6. **Structure-confirmation divergence:** corresponding structural confirmation occurs in one instrument but is absent or different in the other.

These are proposed research categories. The user's confirmed rules for establishing and taking liquidity continue to apply. Do not substitute a generic pivot or an arbitrary local swing for a user's relevant liquidity level.

For each type, record:
- Candidate instrument and reference instrument.
- Direction (bullish/bearish candidate setup).
- Which instrument made the new high/low or cleared liquidity.
- Which corresponding level was not cleared.
- The timeframe.
- The event timestamp and last completed bar.
- Whether the divergence existed before the candidate entry decision.
- The time elapsed/bars elapsed before entry.
- Whether the two observations were directionally concordant or conflicting.
- Whether the reference pair was usable (synchronised data and valid bars).

Do not treat "C sweeps, R does not" and "R sweeps, C does not" as the same signal. Test them as separate directional variants.

## 7. Candidate pair mapping and reference-instrument research

The user gave GBPUSD (GU) and EURUSD (EU) as the example: an HTF setup is found on GU, then EU is observed on LTF for divergence before a GU entry.

At minimum:
- Test GU as candidate with EU as reference.
- Test EU as candidate with GU as reference, separately.
- Investigate EURUSD/USDCHF and AUDUSD/NZDUSD as additional candidate relationships where data coverage and observed relationship justify inclusion.
- Research additional major/minor relationships rather than assuming this initial list is complete.

Do not assume a fixed or permanent correlation. Estimate relationship stability using only information available before each setup; report rolling relationship measures and regime changes as context, not as an automatic strategy signal.

Do not combine multiple reference pairs into a single consensus signal until individual pair relationships have been tested. Later exploratory instances may test:
- One reference pair.
- Two reference pairs agreeing.
- Two reference pairs conflicting.
- Majority agreement among a predeclared set.
- Any one qualifying reference pair.
Each must remain separately identified and must not be retrospectively selected based on outcomes.

The exact candidate/reference universe is an OPEN DECISION. Do not assume every possible pair is economically meaningful or sufficiently correlated.

## 8. Cross-instrument level correspondence and synchronisation

A candidate instrument's swing/liquidity level cannot automatically be copied as the same absolute price level on another instrument. Define correspondence in relative structural terms and test alternative mappings transparently.

Potential mapping methods to investigate:
- Corresponding same-timeframe swing structure in each instrument.
- Each instrument's own independently established equal-high/low or liquidity zone.
- Corresponding session high/low or other reference level, only as a research category unless the user approves it as a strategy rule.
- Normalised relative moves over the same observation window.

Questions of which level type represents a valid cross-pair comparison must remain explicit. Do not declare two levels corresponding solely because they occur at approximately the same clock time.

Synchronisation requirements:
- Same timestamp convention and aligned bar-close times.
- Handle missing, stale, crossed and mismatched bars explicitly.
- Do not carry stale reference prices forward as if they were live observations.
- Respect instrument-specific sessions and holidays.
- Do not compare an already-closed candidate bar with a reference bar that had not yet closed.
- Record feed/provider differences and, where possible, test whether apparent divergence is provider-specific.
- Never use later reference candles to classify an earlier candidate entry.

## 9. Divergence validity, expiry and conflict

The user has not specified how long a divergence remains relevant. Do not invent a single validity window.

Test pre-registered candidate age bands (by completed bars and elapsed clock time) as sensitivity scenarios, while reporting the unfiltered event age. Keep these as test assumptions, not user-confirmed rules.

Investigate separately:
- Divergence remains present until opposite liquidity is cleared.
- Divergence remains valid for a limited number of completed bars.
- Divergence expires when the candidate setup is invalidated.
- Divergence expires at a new opposing structural event.
- No expiry filter; simply record age.

If HTF and LTF divergence conflict, retain a distinct group. Do not automatically let HTF override LTF or vice versa. Compare conflict cases with concordant and single-timeframe cases.

## 10. Session-based study

Report Asia, Frankfurt, London, New York and meaningful overlaps. Establish exact times from reliable market-calendar sources, instrument hours, timezone and daylight-saving conventions before testing; no fixed UTC clock is approved by this note.

For every setup/trade, timestamp separately:
- HTF setup identification.
- HTF divergence identification.
- Liquidity event.
- LTF setup formation.
- LTF divergence identification.
- LTF confirmation.
- Entry decision.
- Fill.
- Exit.

A setup can form in one session and enter in another. Report every event's session. Do not assign a cross-session setup to only its entry session.

Test at least:
- Each session individually.
- Frankfurt–London overlap.
- London–New York overlap.
- Asian-to-Frankfurt transition.
- Other meaningful overlaps/transitions where instrument hours support them.
- Weekday differences.
- Setups formed in one session and entered in another.
- Session × HTF divergence.
- Session × LTF divergence.
- Session × both-timeframe divergence.
- Session × divergence sequence/type.
- Session × instrument/asset group.

Session highs/lows and opens are not automatically added as strategy triggers or targets. Keep session performance classification separate from unresolved session-level trading rules.

## 11. Asset universe

The requested first asset groups are:

1. Forex majors.
2. Forex minors/crosses.
3. Gold (XAUUSD).
4. Indices.

Before testing, publish an explicit instrument list and verify actual data quality. For indices, identify representative US, European and Asian instruments only where suitable timestamped historical data and realistic trading specifications are available.

For each instrument record data source, symbol, date range, timeframe coverage, bid/ask availability, trading calendar, tick size, quote precision, spread, missing data, commission, financing and execution assumptions.

A result from a small subset must not be described as a complete asset-class result.

For cross-pair divergence, each candidate/reference combination must have synchronised overlapping data. Do not force the same divergence module onto gold or indices where there is no defensible reference instrument; investigate relevant correlated instruments/markets as separate hypotheses.

## 12. Session and divergence metrics

Report by instrument, asset group, HTF/LTF combination, session, overlap, divergence type, event sequence and direction:

- Candidate HTF setups.
- Setups satisfying each strategy prerequisite.
- LTF setup/confirmation opportunities.
- Divergence-positive, negative, neutral and conflicting cases.
- Number excluded by any mandatory divergence filter.
- Entry opportunities and fill rate.
- Net and gross expectancy in R.
- Win rate, average win/loss, profit factor and total R.
- Drawdown and loss streaks.
- MAE/MFE.
- Time to entry, target and stop.
- Session-specific spread and cost.
- Slippage/financing assumptions.
- Missed opportunities and false confirmations.
- Sample size and confidence interval.

Compare:
- DV-00 baseline vs HTF-only.
- Baseline vs LTF-only.
- Baseline vs both.
- Concordant vs conflicting divergence.
- Every sequence variant.
- Each pair role direction.
- Each divergence definition.
- Each session and overlap.
- Each asset group.

Do not report only the best-performing cell. Include all tested instances and negative or inconclusive results.

## 13. Further research observations

Maintain a hypothesis register for new patterns. For each one record the observation, source trades/charts, whether it was visible before the outcome, counterexamples, test definition, result, sample size, confidence interval, cost sensitivity and out-of-sample status.

Investigate whether performance changes with:
- Session and overlap.
- HTF/LTF divergence agreement.
- Divergence before versus after the HTF setup.
- Divergence before versus after LTF setup formation.
- Divergence age.
- Candidate/reference pair roles.
- Bullish versus bearish cases.
- Volatility and spread regime.
- Liquidity sweep type.
- Setup/entry-block/imbalance configuration.
- Time between HTF setup and LTF entry.
- Whether the reference instrument confirms or contradicts the candidate instrument.

Separate observations that explain completed trades from signals that were genuinely available before entry.

## 14. Statistical safeguards

The number of possible combinations creates substantial multiple-testing and data-mining risk. Therefore:
- Pre-register the experiment matrix and definitions before viewing results.
- Keep a discovery period and untouched validation period.
- Use walk-forward tests where appropriate.
- Use confidence intervals, sample-size warnings and suitable multiple-comparison controls.
- Account for clustering by instrument, trading day and overlapping setups where statistically appropriate.
- Do not optimise divergence windows, pair mappings, sessions or thresholds against the final holdout.
- Report all tested combinations, not only winners.
- Use realistic bid/ask-aware execution and costs.
- Preserve random/neutral controls where meaningful.
- Reconcile result tables and preserve run manifests/checksums.

A combination that ranks first among many variants is not automatically a genuine edge.

## 15. Decisions still required from the user

These are new research-design questions, separate from the existing 51 strategy-rule questions. Options are presented to make the choices explicit. Where marked **TEST ALL**, the proposed approach is to test the alternatives separately rather than force one answer now.

| ID | Question | Options |
|---|---|---|
| RD-01 | Which divergence concepts should be investigated? | A. Relative swing high/low; B. Liquidity-sweep divergence; C. Equal-high/low clearance divergence; D. Timing/structure divergence; E. All as separate types (**recommended test scope: E**) |
| RD-02 | Should the research test divergence on the HTF, LTF or both? | A. HTF only; B. LTF only; C. Both independently and together (**user's stated direction; test C**) |
| RD-03 | When should HTF divergence occur relative to the candidate HTF setup? | A. Before setup formation; B. During formation; C. After setup is identified but before LTF entry; D. All chronologically possible cases separately (**recommended: D**) |
| RD-04 | When should LTF divergence occur relative to the candidate LTF setup? | A. Before LTF setup formation; B. During formation; C. After LTF setup but before entry; D. In the entry decision window; E. All chronologically possible cases separately (**recommended: E**) |
| RD-05 | Which combinations should be tested? | A. No divergence baseline; B. HTF only; C. LTF only; D. HTF + LTF; E. Both concordant; F. Both conflicting; G. All sequence variants in section 5 (**recommended: G**) |
| RD-06 | Should divergence be mandatory? | A. Observation/stratification only; B. Optional confluence; C. Mandatory entry filter; D. Test A, B and C as separate models (**recommended: D; no live rule implied**) |
| RD-07 | Which instrument is the candidate and which is the reference? | A. GU candidate / EU reference only; B. EU candidate / GU reference only; C. Both directions separately (**recommended: C**) |
| RD-08 | Which pair relationships should be included? | A. GU/EU only; B. GU/EU plus EURUSD/USDCHF and AUDUSD/NZDUSD; C. Research additional relationships and predeclare a justified universe (**recommended: C**) |
| RD-09 | How should candidate/reference levels correspond? | A. Each instrument's own equivalent swing; B. Each instrument's own established liquidity zone; C. Compare both A and B separately; D. Also test session levels as a separate exploratory category, not a strategy rule (**recommended: C; D exploratory**) |
| RD-10 | Which direction of sweep asymmetry should count? | A. Candidate sweeps, reference does not; B. Reference sweeps, candidate does not; C. Both, separately; D. Also classify no divergence/neutral (**recommended: C + D**) |
| RD-11 | How should conflicting HTF and LTF divergence be handled? | A. Keep as its own group and observe; B. HTF overrides LTF; C. LTF overrides HTF; D. Test all interpretations separately (**recommended: A initially; B/C only labelled experiments**) |
| RD-12 | How long does divergence remain valid? | A. No expiry; record elapsed bars/time; B. Candidate bar-count windows; C. Elapsed-time windows; D. Structural invalidation; E. Compare all as sensitivity assumptions (**recommended: E; thresholds remain unconfirmed**) |
| RD-13 | Should multiple reference instruments be combined? | A. One reference pair at a time; B. Two must agree; C. Any one can qualify; D. Majority vote; E. Test each separately after single-pair results (**recommended: A first, E later**) |
| RD-14 | Which session definitions should be used? | A. Standard FX session windows; B. Instrument/exchange-specific sessions; C. Both, with all timestamps retained and the definitions compared (**recommended: C where data supports it**) |
| RD-15 | How should session attribution work? | A. HTF setup session; B. LTF confirmation session; C. entry session; D. setup, liquidity, confirmation, entry and fill sessions all recorded (**recommended: D**) |
| RD-16 | Which overlap periods should be included? | A. Frankfurt–London; B. London–New York; C. Asian–Frankfurt transition; D. All supported overlaps/transitions (**recommended: D**) |
| RD-17 | Which index universe should be tested? | A. US indices; B. US + Europe; C. US + Europe + Asia, limited by reliable data (**recommended: C**) |
| RD-18 | Should results be combined across instruments? | A. Report each instrument first, then grouped aggregates; B. Pool all trades; C. Both, with instrument-level results always visible (**recommended: C**) |
| RD-19 | Should a divergence signal be tested on the exact candidate entry timeframe, or also a still-lower observation timeframe? | A. Exact LTF used for candidate confirmation; B. A still-lower timeframe where synchronised data permits; C. Both separately (**recommended: C**) |
| RD-20 | Should the study include patterns where divergence occurs but the candidate strategy setup never forms? | A. Exclude; B. Record as descriptive non-trade cases; C. Test both trade outcomes and descriptive follow-through (**recommended: C; no trade without strategy setup**) |

**Interpretation of the user's current answers:** RD-02 is already answered as both HTF and LTF; RD-05 is already answered as broad combination testing. The remaining options are proposed choices, not answers. The user said "the more tests the merrier", so where feasible, test alternatives independently rather than asking the user to narrow the programme prematurely.

## 16. Relationship to existing 51 open questions

Do not replace, renumber or silently close any of the existing 51 visual strategy questions.

The new RD questions are a separate research-design register. Some strategy-rule questions must be resolved before the final experiment specification can be frozen, especially structural break, liquidity-zone formation/clearance, triple relevance, entry confirmation, target rules and session clock.

The existing question-by-question visual process remains in force. Do not ask the same strategy question again if already conclusively answered. If a research-design option depends on an unresolved strategy rule, document that dependency.

## 17. Required next research stages

1. Continue the existing one-at-a-time visual decision process for the 51 strategy questions.
2. Record the new research-design direction and the RD question register.
3. Audit market-data sources, instrument universe and cross-instrument synchronisation.
4. Define session calendars and daylight-saving handling, with proposed definitions for user review where required.
5. Build a frozen divergence taxonomy and pre-registered HTF/LTF event-sequence matrix.
6. Independently review the methodology, execution model and statistics.
7. Freeze the principal strategy specification and experiment protocol.
8. Run the updated baseline first.
9. Run the session, divergence and combined experiments as separately identified instances.
10. Validate discovery findings on untouched data and report every result, including negative and inconclusive results.

No new historical price test has been authorised or run by this note. No EA or canonical strategy change is authorised.

## 18. References

- [Master handoff](HANDOFF_FOR_NEXT_CLAUDE.md)
- [Decision register and 51 visual questions](03_DECISIONS_AND_OPEN_QUESTIONS.md)
- [Strategy specification](02_STRATEGY_SPECIFICATION.md)
- [Liquidity investigations V1–V4](04_LIQUIDITY_V1_TO_V4.md)
- [Frozen experiment methodology](06_EXPERIMENT_METHODOLOGY.md)
- [Frozen experiment results](07_EXPERIMENT_RESULTS.md)
- [Chronology and superseded conclusions](09_CHRONOLOGY_AND_SUPERSEDED.md)
- [Limitations and readiness](10_LIMITATIONS_READINESS_NEXT_PHASE.md)


## 19. User answers and research-scope decisions — 1 January 2027

The user supplied explicit answers to RD-01 through RD-20. Preserve the original wording/selection, and distinguish an accepted proposal from an unresolved or ambiguous token. The user's standing instruction is: **test every reasonable combination; do not keep asking the user to choose between alternatives when the alternatives can be compared experimentally.** Ask only where a genuine strategy-rule definition or essential data decision cannot be researched safely.

| ID | User's answer | Recorded interpretation / action |
|---|---|---|
| RD-01 | "Every possible divergence." | Expand the divergence taxonomy beyond the initial illustrative list. Research all technically defensible divergence types discoverable from strategy concepts and market structure; document definitions, chronology, counterexamples and availability before entry. Do not claim the initial six categories are exhaustive. |
| RD-02 | C | Both HTF and LTF, independently and together. Confirmed. |
| RD-03 | D | Test all chronologically possible HTF divergence timing relationships to HTF setup. |
| RD-04 | "R" | Preserve this literal answer. The listed options were A–E, so "R" does not map unambiguously. Do not silently convert it to E. Since the user also instructed broad combination testing, include all valid LTF event sequences as experimental variants where feasible; retain the raw answer as an unresolved label-mapping issue, not a blocker to exploratory coverage. |
| RD-05 | G | Test all listed combinations and sequence variants. |
| RD-06 | D | Test divergence as observation/stratification, optional confluence and mandatory-filter model separately. Mandatory filtering is only an experimental model, not a live rule. |
| RD-07 | C | Test both candidate/reference directions separately. |
| RD-08 | C | Research additional defensible candidate/reference relationships and predeclare the pair universe; do not use future outcomes to select pairs. |
| RD-09 | C and D | Compare each instrument's own equivalent swings and its own established liquidity zones; also include session-level comparisons as a separate exploratory category, not an assumed strategy rule. |
| RD-10 | C and D | Test both sweep asymmetries separately and retain neutral/no-divergence controls. |
| RD-11 | D | Test all interpretations of HTF/LTF disagreement separately: conflict as its own category, HTF priority and LTF priority. Keep the non-priority observational result visible. |
| RD-12 | E | Test expiry alternatives as sensitivity variants: no expiry with age recorded, bar-count windows, elapsed-time windows and structural invalidation. Thresholds remain assumptions unless user-defined. |
| RD-13 | "Proposed" | Accept the proposal: test one reference instrument at a time first, then test multi-reference combinations after single-pair results. Later variants include agreement, any-one-pair and majority approaches where defensible. |
| RD-14 | C | Compare standard FX session windows and instrument/exchange-specific sessions where each is valid; retain raw timestamps and DST handling. |
| RD-15 | C and D | Explicitly report entry-session performance, while recording the session for every stage (HTF setup, liquidity events, LTF setup/confirmation, entry, fill and exit). Both instructions apply. |
| RD-16 | D | Include all supported overlaps and transitions, not only the two major overlaps. |
| RD-17 | A | Initial index scope is US indices only. Do not silently expand the initial index universe to Europe or Asia. Other regions may be a separately proposed future extension after data audit, not part of the user's current confirmed scope. |
| RD-18 | C | Report each instrument and also grouped aggregates; never hide instrument-level outcomes in pooled statistics. |
| RD-19 | C | Test divergence on the exact entry timeframe and on a still-lower timeframe separately, subject to synchronised data. |
| RD-20 | C | Include both descriptive non-trade follow-through and cases where divergence appears but no valid candidate setup forms. No trade is created without the candidate strategy setup. |

### Standing instruction for experimental breadth

The user clarified that most questions were already answered by accepting the proposed experimental approach. Do not repeatedly seek permission to run every reasonable variant. The next research programme should:
- Enumerate all defensible variants before results are inspected.
- Test all feasible combinations with adequate data and computational/statistical controls.
- Use staged factorial or fractional-factorial designs only where the full Cartesian product is infeasible, documenting why and ensuring important interactions remain testable.
- Keep the baseline and each variant separately identifiable.
- Distinguish strategy rules, observational stratification, optional confluence and mandatory-filter experiments.
- Avoid data-mining: pre-register variants, reserve untouched validation data, report all cells and apply multiple-testing controls.
- Do not use impossible or look-ahead sequences; mark them structurally impossible with evidence.
- Do not ask the user to choose an arbitrary threshold where sensitivity testing is appropriate. Label unconfirmed values as assumptions and test a defensible range.
- Ask the user only for decisions that cannot be derived from source/chart evidence or tested as alternatives without changing the intended strategy.

### Scope correction: divergence and indices

"Every possible divergence" supersedes the initial six-item illustrative taxonomy as the exhaustive boundary. Those six remain starting categories, not the complete universe.

RD-17 answer A means the initial index research universe is US indices. Europe and Asia indices are not included in the confirmed initial scope.

### Documentation assurance

The prior recommendations and corrections in this conversation remain documented in the research-design page and handoff. This section records the user's answers and updates the interpretation. It does not modify the original 51 chart-linked strategy questions or close them. No new backtest, code change, canonical PineScript edit, EA implementation, broker connection, trading, PR or merge is authorised by these answers alone.
