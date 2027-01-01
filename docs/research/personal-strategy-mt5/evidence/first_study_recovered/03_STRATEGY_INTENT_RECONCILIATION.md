# Strategy-intent reconciliation

31 December 2026. Repository `Flux-web3/Flux-Stretagy`, `main` at `601bf8b`. Line numbers refer to `pine/liquidity_structure_engine.pine` (SHA-256 `3b0efa9b…c867`, unchanged).

## Conclusions

1. **The verdict stays NO-GO.** Nothing here changes a historical result.
2. **A or B: the records support B.** The first return to the block uses it up, even if that return comes before the setup is confirmed. A contradicts four separate records; B contradicts none. One detail of B, the exact test for "price has left the block", is not written down for entry blocks.
3. **Your breaker lifecycle is documented and implemented, but it is not the entry-block lifecycle.** The two use "boundary break" in opposite senses: it *starts* a breaker's retest watch and *ends* an entry block.
4. **The rule for D3 already exists.** Invalidation must stop the scan. The code fails to do it because it stops checking a block once it has been touched.
5. **I corrected this in a separate research copy.** 75 of 75 checks pass. I ran no market backtest on it.
6. **I do not recommend another research cycle on these rules.** B with stop-breached plans removed has in effect been measured already: 12 trades in five years, −12.2R.

## 1. What the records say

I searched every branch, the full commit history, the decision records, specification, architecture, test plan, tests, pull requests and your Notion workspace. Notion has nothing on this strategy.

**Limit of this evidence:** almost all commits carry your name, but they do not show whether you dictated a rule or accepted a drafted one. They prove what was recorded and built, not what you privately intended.

| Term | Documented meaning | Source |
|---|---|---|
| Structural break | Price passes a confirmed swing or internal pivot. Wick and close breaks are separate events. BOS goes with the prior direction; CHoCH goes against it and never counts as a BOS. | ADR-002, ADR-003, ADR-020; L905–1020 |
| Breaker boundary break | Price passes the far edge of a breaker's origin block, which flips its direction and starts the retest watch | ADR-004; ARCHITECTURE L42; TEST_PLAN B-03; L2940 |
| Breaker retest | Later return from the opposite side. Labelled on its own, never as a BOS. | PRODUCT_SPEC L35; ARCHITECTURE L48; B-04; L2956 |
| Continuation BOS | A BOS in the flipped direction after the retest; a CHoCH is not enough | ADR-017; B-05, B-27; L2977–2979 |
| Setup confirmation | The fourth pivot is itself confirmed, three bars after it forms by default | PRODUCT_SPEC, "Double-legged moves"; D-39 |
| Parent and entry order block | The same object here. Last opposing candle before the first momentum impulse, from leg 1 (Option A setup) or leg 2 (Option B setup) | ADR-021; D-34; L837–872 |
| Entry-block retest | Price returns to the block. The *qualifying* one must come on a bar after confirmation. | M-23, M-26; L3762 |
| Setup invalidation | Price passes the block's far edge, or the protected pivot for an Option B setup | ADR-021; M-25; L3793–3794 |
| Stop level | The block's far edge, or the protected pivot for an Option B setup. Countertrend scalps use the 1-minute pivot plus 1.5 pips. | ADR-035, ADR-036; L1633, L1920 |
| Entry eligibility | Block reached, then on 1m: sweep, two-leg pattern, momentum, BOS, acceptable stop and target | T-07 to T-09; ADR-024, ADR-036 |

### The decision you quoted

The exact sentences are not in this repository, but the breaker records say the same thing, with one refinement. Invalidation has priority over **continuation and failed retest** (ADR-017) and over the retest on the same bar (L2957). Expiry is checked before invalidation, at L2931 for breakers. ADR-041 says so explicitly for entry blocks: "expiry takes priority over a late touch or invalidation". Both states are terminal, so the order never lets an entry through.

### How breakers and the entry scanner relate

The entry-block code opens with: "This is deliberately distinct from breaker blocks and causal mitigation blocks" (L838, first added in `3366fd6`). The scanner never reads a breaker's state.

| | Breaker | Entry block |
|---|---|---|
| Boundary break | Starts the sequence | Ends the setup |
| Trade direction | Flips against the origin move | Stays with the origin move |
| Return to the block | From the opposite side, after the break | From the same side, without a break |
| Next requirement | Chart-level BOS | 1-minute pattern that includes its own BOS |
| After the return | **Still checked for invalidation** | **No longer checked** (D3) |
| Effect | Labels and alerts only | The only route to an entry plan |

They share two things: the wick/close setting (`blockBreakRule`, default wick) and the queue that records mitigation blocks. The breaker lifecycle therefore cannot decide A or B, but it is a direct in-house precedent for monitoring a block after its retest.

## 2. A or B

- **A:** only returns after confirmation count. Earlier returns are ignored.
- **B:** once price has left the block, its first return uses it up, even before confirmation.

| Evidence | A | B |
|---|---|---|
| `9feb7da` deliberately replays the candles before confirmation and labels blocks "already retested" (L3558–3568) | Contradicts | Supports |
| D-34 requires "already-resolved lifecycle annotations" | Contradicts | Supports |
| `7f1c5be`, "Preserve already-detected entry OB lifecycle outcomes before expiry" | Contradicts | Supports |
| ADR-041: retrospective expiry applies "only to an unresolved block", so an earlier touch does resolve it | Contradicts | Supports |
| ADR-037 and P-30 discard price gaps already revisited before confirmation; ADR-037 calls such an entry "a stale candidate" | Against, by analogy | Supports, by analogy |
| M-26 and L1618: the qualifying retest must follow confirmation | Supports | Consistent |
| L3762, "until a price return"; alert text "Price returned to…" | Consistent | Consistent; a return implies leaving first |

M-26 looks like support for A, but it answers a different question. It says which return may *start the scan*. The other records say what an earlier return *does to the block*. B satisfies both.

**Interpretation:**

1. **Block forms.** Candles still overlapping it are not a retest.
2. **Price leaves the block.**
3. **If price returns before confirmation,** the block is used up. No entry.
4. **If the setup confirms first,** the next return is the qualifying retest and starts the 1-minute scan.
5. **The 1-minute pattern completes.** Only now can an entry plan exist.

The retest itself is not an entry and is not a new BOS.

**What remains unresolved: "left the block".** No record defines this for entry blocks. The mitigation-block rule says price must have "departed the complete pivot-candle range" (ARCHITECTURE L54), so I used the closest equivalent: one whole candle clear of the block. That is an inference. That rule also rejects a candle that leaves and re-enters; I did not carry that over, because it would reject nearly every entry block straight after it forms, which is defect D2 again.

This choice was not made on results. For the record, A returned +17.7R and B +9.8R under the defaults, and neither differed from random entries.

## 3. State machine

```mermaid
stateDiagram-v2
    state "Entry block: the only route to an entry" as E {
        [*] --> Sweep: Major liquidity level swept, price closes back
        Sweep --> Confirmed: Four pivots, momentum, BOS, higher-timeframe filter
        Confirmed --> Spent: Price already left and returned
        Confirmed --> Invalid: Far edge already broken
        Confirmed --> Expired: Too old and untouched
        Confirmed --> Waiting: Otherwise
        Waiting --> Expired: More than 300 bars
        Waiting --> Invalid: Far edge or protected pivot broken
        Waiting --> Scanning: First return on a later bar
        Scanning --> Invalid: Far edge or protected pivot broken (missing today, D3)
        Scanning --> TimedOut: More than 1,200 one-minute bars
        Scanning --> NoEntry: Pattern complete, stop or target rejected
        Scanning --> Plan: Pattern complete, stop untouched, target valid
    }
    state "Breaker: labels and alerts only" as K {
        [*] --> Origin: Structural break
        Origin --> AwaitingRetest: Boundary broken, direction flips
        AwaitingRetest --> Retested: Return from the other side
        Retested --> Continuation: BOS in the new direction
        Retested --> FailedRetest: Post-break extreme taken
        AwaitingRetest --> BInvalid: Far edge reclaimed
        Retested --> BInvalid: Far edge reclaimed
        Origin --> BExpired: 500 bars
        AwaitingRetest --> BExpired: 150 bars
        Retested --> BExpired: 100 bars
    }
```

### Order and dependencies

| Step | Role | Order rule |
|---|---|---|
| Market context (higher timeframe) | Filter. Blocks countertrend setups without reversal evidence. | Checked at confirmation |
| Liquidity reference, sweep, anchor | Mandatory | At or before the first pivot; the anchor must not be invalidated or expired |
| Momentum | Mandatory | Leg 1 (Option A setup) or leg 2 (Option B setup) |
| Structure break | Mandatory | Either leg (Option A setup) or leg 2 only (Option B setup); never the pullback |
| Block | Mandatory | Chosen only after confirmation, then **drawn back** at its original candle |
| Boundary break | **Not a step towards entry.** Terminal. | Any time |
| Retest | Mandatory | After price leaves, and on a bar after confirmation |
| 1-minute pattern | Mandatory | After the block is reached |
| Entry plan | Output only; the script places no orders | Issued at the chart candle's close (ADR-026) |

The box appears at its original candle but was not known until confirmation. Reading it as visible earlier is hindsight.

### Same-bar cases

| Case | Outcome | Source |
|---|---|---|
| Touch and far-edge break | Invalidated | M-25 |
| Touch on the confirmation bar | Cannot start the scan | M-26 |
| Expiry with a touch or a break | Expired | ADR-041 |
| Breaker reclaim with BOS or failed retest | Invalidated | ADR-017, B-28, B-29 |
| 1m pattern completes, then the block breaks in the same chart candle | No entry, because plans are only issued at that candle's close | ADR-026 with T-07 |

**Terminal states:** spent, invalidated, expired, timed out, no entry, plan issued. A plan does not reopen if the block later breaks; that is the trade's own stop.

## 4. Invalidation and stop breach (D3)

**The documented rule.** T-07: "its scan stops when that parent OB is invalidated". The scanner contains that check (L1582–1596), but the lifecycle code only updates blocks still waiting for a touch (L3781). Once touched, a block can never become invalidated, so the check never fires. This is a coding defect, not a missing rule.

| Question | Answer | Basis |
|---|---|---|
| What ends the setup? | Price beyond the block's far edge, or beyond the protected pivot for an Option B setup | Documented |
| Wick or close? | The setting decides: wick by default, close optional. The protected pivot always uses the wick. | Documented, L1041, L3793–3794 |
| When is it judged? | At the chart candle's close, using that candle's whole range | Documented, ADR-026 |
| Exact touch of the edge? | Not a breach; price must go beyond | Implemented consistently |
| Gap past the block? | A breach, since the candle trades beyond the edge | Follows from the rule |
| Long and short? | Exact mirrors | Documented |
| Scan status after a breach? | Setup **invalidated**, scan ends, block cannot be reused | Documented |
| Stop passed but block still valid? | Setup stays valid, **entry refused** | **Your instruction**; no older record covers it |

The last row applies in two cases:

- **Close setting:** a wick passes the edge but the candle closes back inside.
- **Countertrend scalps:** the stop sits at a different price from the block's edge.

**Exact touch and real orders:** a broker would normally fill a stop at that exact price while the block still counts as valid. The rules add no buffer for ordinary setups. I left this as documented.

## 5. Defects and corrections

| | Defect | Correction in the research copy | Basis |
|---|---|---|---|
| D1 | The scanner compares against an empty value, so it never starts (L1623) | Accept the empty value | ADR-043 on PR #10, still awaiting your decision |
| D2 | The candle right after the block counts as a retest (L3562) | Require price to leave first | "Return" wording; the exact test is inferred |
| D3 | Invalidation stops being checked after the touch (L3781) | Keep checking until the scan ends | T-07; breaker precedent |
| D3b | A plan can be issued after its own stop has traded | Refuse the entry | Your instruction |

The correction adds 32 lines and replaces 4. No threshold changed. One side effect: used-up blocks that later break now also raise the existing "invalidated" alert.

**Test results: 75 of 75 checks pass**, on synthetic prices, long and short.

- **Valid entry:** still produced, with the same entry, stop and target.
- **Rejections, each checked for its exact reason:** early return, prior invalidation, expiry, wick breach, gap breach, breach later in the same chart candle, wick breach under the close setting, and a broken scalp stop.
- **Rule removal:** 11 checks on copies with one rule or pair of rules removed. Each gave the specific wrong result predicted.
- **Earlier suite:** 132 of 132 still pass. Previous reports and data are byte-identical.

Three of my first scenarios were built wrongly and were fixed; the rules in the copy were not altered to make them pass. One scalp stop prints one tick wider than expected (1.10058, not 1.10059) because of floating-point rounding already in the original.

**Not covered:** native TradingView compilation, scanner slots 2 and 3, and the real countertrend filter (the scalp flag was forced on).

**A point for you on countertrend scalps:** their preferred entry is a price gap that must still be untouched, so it sits beyond the 1-minute pivot. The stop is only 1.5 pips past that same pivot. The risk on these entries is therefore always under 1.5 pips, which spread and commission could largely consume. This follows ADR-035 and ADR-037 together; I did not change it.

## 6. The verdict, restated

- **The original script is defective.** It found 219 setups and produced no entries.
- **The repaired versions show no edge over random entries.** They reached +3R before −1R 23% (A) and 25% (B) of the time, against 24% for random.
- **A's positive default result (+17.7R, 69 trades) was contaminated** by entries whose stop had already traded. Without them, 15 trades remain, at −16.2R.
- **B behaves the same way:** 48 trades at +9.8R become 12 trades at −12.2R.
- **The 2025 holdout had only 10 trades** (A, defaults), far too few to judge.
- **Sensitivity tests found no robust profitable configuration.**
- **This does not prove the idea can never be profitable.** The samples are small. It shows there is no evidence of profit in the rules as documented.

The filtered figures came from removing finished plans, not from re-running the corrected scanner, so a re-run could differ slightly. The filter also stopped at the pattern's minute; the corrected copy checks to the end of the chart candle and is slightly stricter.

## 7. Is another research cycle justified?

**No, not on these rules.**

- **The clarified strategy has nearly been tested already.** It is variant B with breached plans removed.
- **It trades too rarely to prove anything.** 12 trades in five years on three pairs is about 0.8 per pair per year. Detecting an edge of +0.20R per trade needs about 750 trades. Even 28 pairs over 15 years would give roughly 340.
- **Trading more often means loosening your limits.** With the stop cap removed and a 3–20R target, 185 filtered trades returned −10.6R. Searching for a looser setting would be optimisation on data already seen.

A new cycle would make sense only if **you** bring a new rule or hypothesis with a reason behind it, fixed in writing before testing.

## 8. Evidence needed before reconsidering an EA

All of these, in order:

1. **Your written confirmation of the rules:** B, the "left the block" test, the invalidation table, and refusing entries whose stop has traded.
2. **Your actual trade management:** symbols, chart timeframe, order expiry, partial close and stop movement. The values used in testing were assumptions.
3. **A script that compiles natively in TradingView,** with its signals matching the research runner.
4. **A test plan fixed before any result is seen,** using the same simulator and costs.
5. **Genuinely new data:** pairs or years never used here, or forward data. The 2021–2025 data for EURUSD, GBPUSD and USDJPY no longer qualifies.
6. **A sufficient result on that data:** the pre-registered gate of at least 200 trades, profit factor of at least 1.25, a 95% lower bound above zero, and still positive at double costs. It must also beat matched random entries. For an edge near +0.20R, plan on about 750 trades.
7. **A forward paper period** on the intended broker's prices, consistent with the test.

## Files

In `reconciliation/`: `reconciled_clean.pine` (research copy, not for trading), `reconciled.diff` (every change from the original), `mk3.py`, `scen3.py`, `check3.py`, `run.sh` and `result.txt` (test build and results).
