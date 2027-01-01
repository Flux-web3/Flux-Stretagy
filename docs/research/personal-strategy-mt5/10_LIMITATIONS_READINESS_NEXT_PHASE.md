# Limitations, readiness and next phase

## Readiness

| Area | State |
|---|---|
| Rule specification | **Incomplete.** 51 single questions are open, each with its chart: [decision register](03_DECISIONS_AND_OPEN_QUESTIONS.md) |
| Source | **Defective, unfixed.** Gives no entry |
| TradingView compile | **Unverified** |
| Price evidence, older rules | **Negative on Forex, inconclusive on gold** |
| Price evidence, version 4 | **None** |
| MT5 | A [paper specification](evidence/strategy_evidence_package/7_MT5_EA_PREPARATION.md) exists. No code, no terminal test |
| **EA** | **NO-GO** |

## What the evidence cannot show

- **Other rules.** The 817-part result belongs to the exact rules and assumptions it ran. It does not show that version 4 would win or lose.
- **The original script.** It gives no entries, so it has no performance.
- **The user's own trading.** No list of real trades was tested. Judgement that is not in the written rules is not measured.
- **Real execution.** Slippage, commission and financing are assumed. Limit orders count as filled at the touch.
- **Signal correctness beyond the rule tests.** Trades follow correctly from the signals; the signals come from one research copy.
- **Independence.** Study and checker have the same author. Pairs share currencies and dates.
- **Missing prices.** 1 May to 9 August 2026 and five shorter gaps. No second provider.
- **Gold.** 34 and 73 trades are too few. The pip meaning is assumed.
- **Countertrend scalps.** None was traded in the main test.

**Used data.** All prices listed in document 6 have been seen. A later test on them can only reject, not confirm. Confirmation needs prices that were never used, for example after 25 December 2026 for Forex and after 30 December 2026 for gold, or other markets.

## Next phase

**Nothing below has started. Each step waits for the one before and for its approval.** Source: [V4, section 5](evidence/liquidity_investigation_v4/3_INVESTIGATION.md).

| Step | What | Prices? | User's approval |
|---|---|---|---|
| **1** | **[Visual decision session](HANDOFF_FOR_NEXT_CLAUDE.md#visual-decision-session): R1a to R6f, then Q7a to Q16c** | No | The answers |
| 2 | Exact written rules, with accept and refuse drawings for both sides | No | Yes |
| 3 | A new research copy with these rules, 52-week levels, full history and level memory. The original stays unchanged | No | Yes, separately |
| 4 | Rule tests on invented candles: the 22 cases in V4, and wrong copies that must fail | No | – |
| 5 | Replay D1, D2, D3, D5 and R15A. The code must give the user's answers | Only those examples | Yes |
| 6 | New chart examples for the user to judge by eye, without results | Yes, no profit figures | Yes |
| 7 | Count each stage, and how many setups the triple rule removes | Yes, no profit figures | Yes |
| 8 | Fix success limits in writing. Then one run on known prices | Yes, seen | Yes |
| 9 | One run on prices never used before | Yes, new | Yes |
| 10 | Only if 9 passes: talk about an EA | – | New authorisation |

**Rules for this phase**

- Do not settle an ambiguity by choosing the reading with better results.
- Do not invent a number. If one is needed, ask, or mark it ASSUMPTION before any result is seen.
- Do not rerun the frozen experiment. A new run needs materially changed, written rules and the user's approval.
- Repairing TradingView compilation is a separate matter (PR #10) and not needed for the research steps.
