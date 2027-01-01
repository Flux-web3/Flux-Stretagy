# Liquidity research, versions 1 to 4

After the 817-part test was finished, the user explained how equal highs and lows work. Four versions followed on 31 December 2026. **None ran a new price test that changes the frozen result. Version 4 is the latest checkpoint and has never been tested on prices.**

| Version | Original files | Status |
|---|---|---|
| Rule E6 in the evidence package | [specification E6](evidence/strategy_evidence_package/1_STRATEGY_SPECIFICATION.md) | SUPERSEDED |
| V1 | [decisions](evidence/liquidity_investigation/1_DECISIONS.md), [investigation](evidence/liquidity_investigation/2_INVESTIGATION.md) | SUPERSEDED |
| V2 | [decisions](evidence/liquidity_investigation_v2/1_DECISIONS.md), [investigation](evidence/liquidity_investigation_v2/2_INVESTIGATION.md) | SUPERSEDED by V3, V4 |
| V3 | [specification](evidence/liquidity_investigation_v3/1_LIQUIDITY_SPECIFICATION.md), [decisions](evidence/liquidity_investigation_v3/2_DECISIONS.md), [investigation](evidence/liquidity_investigation_v3/3_INVESTIGATION.md) | SUPERSEDED by V4 |
| Decision guide | [six questions, D1 to D6](evidence/liquidity_decision_guide/DECISION_GUIDE.md) | Answered |
| **V4** | [specification](evidence/liquidity_investigation_v4/1_LIQUIDITY_SPECIFICATION.md), [register](evidence/liquidity_investigation_v4/2_DECISION_REGISTER.md), [investigation](evidence/liquidity_investigation_v4/3_INVESTIGATION.md) | **Current checkpoint** |

## What changed from one to the next

| Step | The user said | Effect |
|---|---|---|
| Start | "Whenever there is equal lows, those equal lows are liquidity zones that price will always take out most times so trades should not be entered against those places but instead they should be targets." | Read as a refusal rule (E6) with an invented distance of 1R. **Wrong reading** |
| V1 | – | Measured many refusal distances and targets on recorded signals. Listed 12 questions |
| V2 | Nearness does not make a setup invalid. Equal levels are not entry places. The double high is taken first, then the setup develops | E6 and every refusal test **withdrawn**. 11 questions left |
| V3 | A level counts only after price broke a longer-term structure and returned after at least two retests. Wick, strong close or several closes may take it. Triples must be taken first. Nearest target does not win automatically | R15A read again: its equal lows were not an established level. 6 main and 5 smaller questions |
| Guide | – | Six charts, D1 to D6, each with one question |
| V4 | The answers in [document 3](03_DECISIONS_AND_OPEN_QUESTIONS.md) | Structural break, whole zone, triple invalidation, accepted ways of taking, target by strength. R1 to R6 left |
| Handoff request, 1 Jan 2027 | Do not choose between 20 and 50 candles. Do not treat the 0.10 ATR limit as confirmed | R1 and R3 stay open, although V4's text follows "50" |

## Findings that remain useful

| Finding | Label |
|---|---|
| 52-week levels were missing from every test, through a fault in the test setup | VERIFIED IN RESEARCH COPY |
| The 150-record memory forgets open levels: 680 of the 801 signals without a 10R–20R target had one that was forgotten | RETROSPECTIVE ANALYSIS |
| Share of lost levels by kind: 17% of 20-candle swings, 26% of 50-candle swings, 21% previous day, 45% previous week, 64% previous month | RETROSPECTIVE ANALYSIS |
| Each test part had only 30 days of higher-timeframe history | VERIFIED IN RESEARCH COPY |
| Session opens are used up on their own first candle | VERIFIED IN CANONICAL SOURCE |
| The source averages two highs into one line. A third equal touch often counts as the sweep | VERIFIED IN CANONICAL SOURCE |
| 27% (both lows intact) or 61% (as the source stores them) of 1,239 orders had an equal level between entry and 1R beyond the stop | Description under the **source's** definition. Not evidence for V4 |
| Price reached equal levels about as often as equally distant places on the other side: 35% against 37%, and 47% against 48%, within 24 hours | RETROSPECTIVE ANALYSIS, source's definition, only at moments with a setup the other way |

## Target experiments on recorded signals

RETROSPECTIVE ANALYSIS. Finished signals were replayed with other exits. **These are not chronological tests of a new strategy and not evidence for V4.** Forex 15m/1m:

| Exit | Trades | Average | 95% range |
|---|---|---|---|
| As tested: half at 3R, half at the nearest level 10R–20R | 400 | −0.39R | −0.58 to −0.20 |
| The same, with no level forgotten | 724 | −0.27R | −0.42 to −0.11 |
| All at 3R | 823 | −0.26R | −0.36 to −0.14 |
| All at the nearest level at least 1R away | 777 | −0.37R | −0.49 to −0.24 |
| All at the nearest level at least 3R away | 723 | −0.30R | −0.45 to −0.14 |
| All at the nearest equal level (both intact) at least 3R away | 699 | −0.45R | −0.66 to −0.21 |
| Half at the nearest level, half at 10R–20R | 400 | −0.43R | −0.63 to −0.22 |

All negative. They always took the **nearest** level, which is not the user's rule. Small differences in the last digit against document 7 come from separate random draws.

**Refusal tests** (V1, section 5): WITHDRAWN. They tested a rule the user does not have. They were also negative.

## Files

The charts of each version are in its own `charts/` folder; see the [chart index](05_CHART_INDEX.md). Later versions carry copies of the earlier ones under `previous_version` or `previous_versions`, as delivered.
