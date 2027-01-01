# LMS strategy: verified specification and state-transition diagram

Source: `pine/liquidity_structure_engine.pine`, repository `Flux-web3/Flux-Stretagy`, commit `601bf8b7`, SHA-256 `3b0efa9b…ac867`. Line numbers (L) refer to that file. All values are source defaults; every one is a user input.

Tags used throughout:

| Tag | Meaning |
|---|---|
| **DOC** | Stated in the repository documents or a code comment |
| **IMPL** | What the code does |
| **INFER** | My reading; neither stated nor contradicted |
| **DEFECT** | Implementation prevents or contradicts documented behaviour |
| **UNSPEC** | No rule exists; the owner must decide |

Vocabulary: *host* = the chart timeframe (15m in the main tests). *Scanner* = the lower-timeframe entry search (1m by default). *Leg* = a move between two alternating confirmed pivots. *Parent setup* = the four-pivot host pattern. *Entry block* = the order block selected from that pattern.

## 1. The strategy in one paragraph

Price raids a significant old high or low and closes back inside. It then makes a two-leg move away from the raid (low, high, higher low, higher high for longs), with momentum and a break of structure. The last opposite candle before the momentum is the entry block. The setup is known only once the fourth pivot is confirmed. When price later returns to the block, the scanner looks on the 1-minute chart for a smaller version of the same story: a sweep, momentum, a break of structure and another two-leg move. If found, and if stop and target limits fit, it publishes a plan: entry, stop, a 3R level and a final liquidity target. **It is an indicator. It places no order and manages no trade (DOC, IMPL).**

## 2. State-transition diagram

```mermaid
stateDiagram-v2
    [*] --> LevelActive: liquidity level stored
    LevelActive --> SweepAnchor: wick through, close back (Intermediate / Long-term only)
    LevelActive --> LevelConsumed: close through, wick-and-hold, or both sides wicked
    SweepAnchor --> AnchorDead: sweep extreme broken, or older than 300 bars
    SweepAnchor --> LegsForming: first pivot at or after the sweep
    LegsForming --> NoSetup: any missing: pivot order, anchor, momentum, BOS, block, HTF permission
    LegsForming --> SetupConfirmed: 4th pivot confirmed (3 host bars after it formed)

    state "Block history check on the confirmation bar" as Hist
    SetupConfirmed --> Hist
    Hist --> Waiting: nothing resolved it yet
    Hist --> InvalidatedEarly: far side already broken
    Hist --> TouchedEarly: DEFECT D2 - the candle after the block nearly always counts as the retest
    Hist --> Expired: block older than 300 bars and unresolved
    TouchedEarly --> [*]: never scanned

    Waiting --> Expired: more than 300 host bars
    Waiting --> Invalidated: far side broken (or Option B protected low / high broken)
    Waiting --> Retested: host candle overlaps the block
    Retested --> Missed: scanner busy with another block on that host bar
    Retested --> ArmBlocked: DEFECT D1 - last id is na, comparison is never true
    Retested --> Scanning: repaired copy arms at the first 1m candle that touches the block
    Scanning --> ScanTimeout: 1,200 scanner bars without a pattern
    Scanning --> Scanning: DEFECT D3 - stop level broken but scan continues
    Scanning --> PatternConfirmed: LTF sweep, then 4 pivots with first-leg momentum and a BOS
    PatternConfirmed --> NoEntry: stop too wide or on wrong side, or no 10R-20R target
    PatternConfirmed --> PlanPublished: entry, stop, 3R, final target

    state "NOT IN SOURCE - owner decisions" as Exec {
        PlanPublished --> OrderResting: order type and expiry unspecified
        OrderResting --> Unexecutable: price already beyond stop
        OrderResting --> OrderExpired
        OrderResting --> PositionOpen
        PositionOpen --> Closed: stop, partial, target rules unspecified
    }
```

The three `DEFECT` edges are why the unmodified script produces no entries. `Exec` is research-harness behaviour, not strategy behaviour.

### Entry-block states (`firstLegEntryObStates`)

| Code | Name | Set where | Terminal | Scanner may arm |
|---|---|---|---|---|
| 0 | waiting | L3558 initial; L3762 live | no | no |
| 1 | retested | L3571 (historical), live lifecycle | yes | only when touched live on the current host bar **and** created on an earlier bar |
| 2 | invalidated | far-side break; Option B protected-extreme break | yes | no |
| 3 | expired | > 300 host bars | yes | no |

Live check order on one host bar (IMPL): **expiry → Option B protected break → invalidation → touch.** A candle that both touches and breaks a block therefore invalidates it.

### Requested lifecycle states and where they live

| Requested state | Exists in source? | How it appears |
|---|---|---|
| Unconfirmed | yes | Pattern missing its fourth pivot; nothing is stored |
| Waiting | yes | Block state 0 |
| Valid entry | yes | `tradePlanValid` true, alert text and lines |
| Missed | **implicit only** | Arming requires `resolutionBar == bar_index`. If the scanner is busy on that bar, the block can never be scanned. No label or count is kept |
| Expired | yes | Block state 3; also scan timeout, which is silent |
| Invalidated | yes | Block state 2 |
| Duplicate | yes | `candidateParentObId` equals `fLastConfirmedParentObId` |
| Unexecutable (price through the stop) | **no** | A plan is still published; see D3 |

## 3. Stage-by-stage specification

### A. Multi-timeframe analysis

| Item | Rule |
|---|---|
| Location | Bias function L328–410; requests L2004–2009; consensus after it; gate in the parent block (L3512–3515) |
| Higher timeframes | Bias slot 1 = 240 on. Slots D and W exist, off by default. All enabled slots must agree and be non-neutral |
| Strong bias | Higher-timeframe swing bias, HH+HL (or LH+LL), a BOS and a displacement candle, both within 12 higher-timeframe bars |
| Effect | Strong opposite bias blocks a setup. **Neutral bias allows both directions** (IMPL). A countertrend setup is allowed as "scalp-only" if sweep → opposing break → displacement occurred in order |
| Transfer down | One integer direction and two reversal flags per slot |
| Confirmed or developing | **Confirmed only.** The function returns its values with `[1]` and is requested with `lookahead_on`, the standard non-repainting form |
| Lower timeframe | `request.security_lower_tf` at 1m (slots 2m and 3m off). Read only when the host bar is confirmed |
| Previous day / week / month / 52-week levels | L1549–1556, same `[1]` + `lookahead_on` form |
| Leakage | None found. Truncation tests gave identical events (report section 15) |
| Failure | Slot timeframe not above the chart, or duplicated, invalidates the configuration and blocks **all** setups |

### B. Liquidity identification

| Item | Rule |
|---|---|
| Location | Store L655–683; levels L2482–2654 |
| Tracked | Previous D/W/M high-low, 52-week high-low, 20-bar pivots (Intermediate), 50-bar pivots (Long-term), session opens and completed session extremes, equal highs/lows (within 0.10 ATR), custom prices |
| Classes | Only **Intermediate** and **Long-term** can anchor a setup. Everything else is "context only", though it can be a target |
| Known when | A 20-bar pivot is known 20 host bars after it forms; a 50-bar pivot, 50 bars after |
| Capacity | 150 levels; the oldest is dropped. Dropping is silent and can remove a valid target |

### C. Liquidity sweep

| Item | Rule |
|---|---|
| Location | L2675–2720 |
| Buy-side level swept (bearish) | `high > level and close < level` |
| Sell-side level swept (bullish) | `low < level and close > level` |
| Other outcomes | Close beyond = breakout. Wick beyond and close at the level = wick hold. Both consume the level without a sweep |
| Detected | At the close of the sweeping candle, using a level already stored. **It is not retrospective** |
| Drawn | At the same bar. Pivot labels, by contrast, are drawn back at the pivot bar and so look earlier than they were known |
| Zone | Level to wick extreme. Half-depth return marks it mitigated (still usable); a break of the extreme invalidates it; 300 bars expires it |

### D. Momentum

| Item | Rule |
|---|---|
| Location | `f_first_leg_momentum` L794 |
| Definition | In the leg's direction, either a fair value gap, or one candle with body ≥ 1.0 × ATR(14) and body ≥ 65% of its range |
| Necessary? | **Yes.** Option A needs it in leg 1. Option B needs it absent from leg 1 and present in leg 2. The scanner needs it in its own first leg |
| Timing | Evaluated when the fourth pivot is confirmed, over bars already closed. The values are historical and fixed, so it is late but not repainting |
| Test | `neg_nomomentum` rejects with reason `noMomentum`; removing the rule changes the result (mutant caught) |

### E. Structure confirmation

| Item | Rule |
|---|---|
| Location | Swing L874–945 (3 bars each side); internal L947–1020 (1 bar each side); parent event L989 |
| BOS | Break by wick or close of the last confirmed pivot while bias is not opposite. A break against bias is a CHoCH and **does not** qualify a parent |
| Parent requirement | The BOS must occur inside leg 1 or leg 2. A break during the pullback does not count |
| Order required | Sweep (at or before pivot 0) → pivot 0 → leg 1 → pivot 1 → pullback pivot 2 holding above pivot 0 → leg 2 above pivot 1 → pivot 3 confirmed |
| Same candle | The sweep and pivot 0 may be the same candle (`candidateBar <= newBar`). Momentum and BOS may be the same candle |
| Ambiguity | A candle breaking both references by wick is discarded as a wick signal; a close break on it still counts |
| Pivot collision | If a high and a low pivot confirm on the same bar, neither enters the pattern list |

### F. Liquidity anchor

| Item | Rule |
|---|---|
| Location | Ledger L3332–3410; attached at each new pivot; checked at L3458 |
| Anchor | The newest eligible sweep existing at pivot 0's own bar, no more than 500 bars old |
| Mandatory? | **Yes**, for both options and with no input to turn it off |
| If absent | The pattern is dropped. Test `neg_noanchor`: no setup in either direction |
| Interaction | Invalid or expired sweeps invalidate linked pivots. Because the ledger also expires sweeps at 300 bars, the 500-bar limit only matters for sweeps already mitigated (IMPL) |

### G. Parent setup and entry block

| Item | Rule |
|---|---|
| Block finder | L840–871: the last opposite candle before the leg's first displacement or gap |
| Option A | Leg 1 momentum, plus a BOS in either leg. Block from leg 1. Stop reference = block's far side |
| Option B | No leg 1 momentum or BOS, then both in leg 2, and pivot 2 never broken since. Block from leg 2. **Stop reference = pivot 2, not the block edge** |
| Creation time | The host bar that confirms pivot 3, i.e. three bars after it printed |
| Historical check | L3558–3570 (long), L3675 (short): replays every candle after the block candle. **DEFECT D2** |
| Creation bar | A touch on the confirmation bar itself is historical and never arms (IMPL) |
| Invalidation | Wick through the far side by default ("Close" selectable, L1041) |
| Expiry | 300 host bars: about 3 days on 15m |
| Capacity | 20 blocks; the oldest is dropped even if still waiting |

**The two identifiers.** `candidateParentObId` is the id of the block being considered on this 1-minute candle. `fLastConfirmedParentObId` is the id of the last block whose scan reached a confirmed pattern, whether or not a plan was valid. Comparing them prevents a second scan of the same block. The second one starts as `na`, and in Pine any comparison with `na` yields a false condition. So `candidate != last` can never be true the first time, and because arming is the only route to setting it, it can never become true at all (**DEFECT D1**, L1623).

### H. Entry generation

| Item | Rule |
|---|---|
| Location | `f_process_entry_scanner` L1580–1999 |
| Arms | On the first 1m candle overlapping the block, within the host bar that first touched it. All scanner memory is cleared |
| Concurrency | One block at a time per scanner slot. Newest block first |
| Sweep | Penetrates a scanner pivot (2 bars each side) and closes back |
| Then | Sweep at or before p0, ≤ 200 bars earlier; four alternating pivots with higher low and higher high; momentum in p0–p1; close-based BOS in p0–p1 or p2–p3 |
| Order guarantee | Everything must happen **after** the touch, since memory starts empty |
| Entry price | Top of the latest untouched first-leg gap if its risk is acceptable; otherwise the block's near edge |
| Stop | Option A: block's far side. Option B: pivot 2. Scalp: scanner p2 ± buffer |
| Stop limits | ≤ 2 × scanner ATR **and** ≤ 8 pips (ticks for non-forex) |
| Pip | L106–109: quote currency JPY = 0.01, other forex = 0.0001, everything else = one tick |
| 3R level | Entry ± 3 × risk |
| Final target | Nearest live opposing level between 10R and 20R. None = no plan. Scalps: any level beyond 3R |
| Output | Alert and lines, at the **close of the host bar**. The pattern may have completed up to 14 minutes earlier |
| Timeout | 1,200 scanner bars, silently |

### I. Protection and trade management

| Item | Status |
|---|---|
| Stop and target **prices** | IMPL, above |
| Stop broken between arming and confirmation | **DEFECT D3.** T-07 says the scan stops when its parent is invalidated. Touch makes the block terminal, so later breaks are never seen, and a plan can be published with its stop already breached |
| Order type, order expiry | UNSPEC |
| Size of the 3R partial, stop after 3R, trailing | UNSPEC. The docs say explicitly that the script does not close or move anything |
| Risk per trade, sizing, maximum positions or exposure | UNSPEC |
| Re-entry after a stop | UNSPEC as a trading rule. The same block is not scanned twice |
| Session, news, weekend and holding-time limits | UNSPEC |

## 4. Defects against documented behaviour

| ID | Where | Effect | Evidence |
|---|---|---|---|
| **D1** | L1623 | Scanner can never arm. No entry is possible on any market | Also recorded by the project in ADR-043 on the unmerged PR #10 branch, awaiting an owner decision |
| **D2** | L3558–3570, L3675 | The candle next to the block nearly always overlaps it, so the "first retest" is used up as the block forms | On 2025 data only 4 of 414,328 candidate block candles had a next bar that missed the block. Not described in ADR-043 |
| **D3** | L1583–1596 with the lifecycle above | Plans can be issued after the stop has traded | Synthetic case in both directions |

**D1 and D2 are independent and both must be fixed before any entry can occur.** Fixing only one still gives zero entries in every test.

## 5. The unsettled rule: what counts as the first return?

| | Variant A (`post`) | Variant B (`leave`) |
|---|---|---|
| Rule | Only a return after the setup is confirmed | First return after price has left the block, even before confirmation |
| Effect | Earlier returns are ignored; earlier **invalidations** still kill the block | An earlier return uses the block up |
| Support | T-07: "arms only after the selected parent entry OB is reached"; the scanner requires a block created on an earlier bar | Commit 9feb7da deliberately added an "already retested" label; docs say "first valid retest"; rule P-30 excludes gaps mitigated before confirmation |

The evidence is not conclusive. Both are carried through every result. The choice should follow your intent, not whichever tested better.
