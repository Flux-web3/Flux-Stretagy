# Open decisions on liquidity, corrected

**Second version, after your clarification.** It replaces the 12-question document. Your clarification answered five of the old questions or made them pointless, so they are gone. Evidence: [2_INVESTIGATION.md](2_INVESTIGATION.md).

**Already settled, not asked again**

- Equal highs and lows are liquidity zones, **not entry places**.
- Being near one does **not** make a valid setup invalid. There is no entry-refusal rule and no 1R rule.
- A possible equal high is **not yet liquidity**. It counts once it has formed and price has moved away.
- Your preferred order: the double high is taken first, then your proper setup develops. **Taking it is not an entry signal.**
- Triple highs and lows are especially important **targets**, but not automatically the final one.

[S1](charts/S1_from_double_high_to_entry_separate_events.png)

**11 questions remain.** Questions 1 to 6 decide what a setup and a target are. Questions 7 to 11 were open before and are still open. No answer is suggested, and no result is used to steer you.

## Needed first

### 1. When has price "moved away"?

| | |
|---|---|
| **Your words** | It becomes a level "after it has formed and price has moved away from it" |
| **Source** | Counts it once three candles after the second high have closed without a higher high. It measures no distance |
| **Possible readings** | **A** That is enough. **B** Price must make a visible turn, for example a new swing low. **C** Price must break something. **D** Something else you look for |
| **Example** | [L1](charts/L1_r15a_in_the_right_order.png): the first two lows were known at 06:45, with price about 6 pips above them. The larger move away came after the third low at 07:00 |
| **Decide** | What you want to see on the chart before you call it a level |

### 2. When are two highs "equal"?

| | |
|---|---|
| **Source** | Within 0.10 ATR of each other, at most 500 candles apart. The level is their average price |
| **Not settled** | (a) How close is equal? (b) If price has already gone through the first high before the second forms, is it still a double high? The source says yes. (c) Is the level the average, or the outer high? |
| **Effect** | Point (b) alone more than doubles how many levels exist near trades: see the 27% and 61% in the investigation |
| **Decide** | a, b and c |

### 3. A third touch: triple high, or the double high being taken?

| | |
|---|---|
| **Source** | Has no triple highs or lows. While the double level is still open, a third touch is ignored. If the third high goes even slightly above the average of the first two, the source says the level was **taken** |
| **Example** | [L1](charts/L1_r15a_in_the_right_order.png): the average of the first two lows was 0.863620. The third low, 0.863625, stayed above it by 0.05 pips. A third low at 0.863615, the same price as the first, would have counted as taking the level |
| **Possible readings** | **A** Third touch at about the same price makes a triple. **B** Any new extreme takes the level. **C** A small overshoot is still a triple, up to a limit you name |
| **Decide** | A, B or C. Does a triple also need price to move away again? |

### 4. How does a taken double high fit with the other starting levels?

| | |
|---|---|
| **Your words** | "My preferred interpretation is that double highs are taken first, after which price develops my proper setup" |
| **Source** | Important swings, daily, weekly, monthly and 52-week levels may start a setup. Equal levels may not, unless switched on (ADR-021, ADR-022) |
| **Possible readings** | **A** A taken double high or low is one more valid start, beside the others. **B** It is required for every setup. **C** It counts only together with one of the important levels |
| **Example** | [L1](charts/L1_r15a_in_the_right_order.png): this setup started with the previous day low. Under B it would not have been a setup. That is a question of order, not of nearness |
| **Effect** | Unknown. Such setups were never recorded |
| **Decide** | A, B or C. Same question for triple highs, session highs and lows, and opens |

### 5. What counts as taking a double high?

| | |
|---|---|
| **Your confirmed rule for an old high or low** | A wick beyond it, one significant close beyond it, or several closes beyond it. One little close is not enough |
| **Source** | Only a wick that closes back creates a starting event. Every other move beyond uses the level up |
| **Possible readings** | **A** The same three ways. **B** Only a wick that closes back |
| **Also open** | Must leg 1 start after the level was taken? The source requires that for its starting levels and allows up to 500 candles in between (300 if price does not return into the sweep zone) |
| **Decide** | A or B, and whether the order "taken, then leg 1" is strict |

### 6. How do triple highs and lows rank as targets?

| | |
|---|---|
| **Your words** | "Particularly significant liquidity targets", to be considered "under the strategy's actual target-selection rules" |
| **Those rules today** | Half at 3R. The rest at the **nearest** untouched level 10R to 20R away, whatever its kind (ADR-036). No kind has priority |
| **Possible readings** | **A** A triple is one candidate like the others. **B** A triple 10R to 20R away comes before nearer levels of another kind. **C** A triple may also be used when it is nearer than 10R |
| **Example** | R15A: the target was a pair of equal highs at 11.0R, because it was the nearest level in the range |
| **Decide** | A, B or C. For C: for all or part of the position? |

## Still open from before

### 7. How do session opens work?

| | |
|---|---|
| **Your words** | Session opens are liquidity zones |
| **Source** | Uses each open up on its own first candle, so it never works as a target or a start |
| **Possible readings** | **A** Valid until price comes back to it. **B** Valid on the same day only. **C** Only drawn |
| **Example** | [L3](charts/L3_session_opens_and_forgotten_levels.png) panel A |
| **Decide** | Which opens, how long, and whether they can be a target |

### 8. How old may a level be, and on which chart?

| | |
|---|---|
| **Source** | No age limit. The two highs may be up to 500 candles apart, about five trading days on 15m. Only the setup chart is searched |
| **Example** | [L2](charts/L2_equal_highs_behind_a_short.png): the equal highs were four days old |
| **Decide** | An age limit or none. Do double highs on the 1-minute or 4-hour chart count? |

### 9. Should the code remember every untaken level?

| | |
|---|---|
| **Source** | Keeps the newest 150 records, including used ones |
| **Example** | [L3](charts/L3_session_opens_and_forgotten_levels.png) panel B: an untouched daily high of 16 December had been forgotten by the 24th |
| **Effect** | 680 of the 801 signals without a target had one the code no longer knew |
| **Decide** | Keep the limit, or remember all. The missing 52-week levels are my fault and get repaired either way |

### 10. Should nearby liquidity change the stop buffer?

This is about where the stop goes, **not** about refusing the trade.

| | |
|---|---|
| **Your earlier words** | The buffer "depends on the position, volatility and risk of price taking nearby liquidity" |
| **Source** | A fixed buffer behind the entry structure. It does not look at nearby levels |
| **Possible readings** | **A** Fixed buffer. **B** You widen it by eye. **C** A rule you can describe |
| **Example** | [L1](charts/L1_r15a_in_the_right_order.png): the stop was between price and the equal lows |
| **Decide** | A, B or C. B cannot be coded or tested |

### 11. Which clock?

| | |
|---|---|
| **Source** | The day starts at 00:00 UTC. The Asia session is 00:00 to 09:00 Tokyo time, which is 15:00 to 24:00 UTC |
| **Decide** | When your day starts, and the hours of each session |

## What happened to the old 12 questions

| Old | Topic | Now |
|---|---|---|
| 1 | Which levels forbid an entry? | **Removed.** You rejected the idea |
| 2 | What is equal? | Revised: 2 and 3 |
| 3 | How near is too near? | **Removed** |
| 4 | Does a level between entry and stop count? | **Removed** |
| 5 | Age and timeframe | Kept: 8 |
| 6 | What happens to a refused setup? | **Removed.** Only the stop buffer is left: 10 |
| 7 | Session opens | Kept without the refusal part: 7 |
| 8 | Which level is the target? | Revised for triples: 6 |
| 9 | Memory of 150 levels | Kept: 9 |
| 10 | What may start a setup? | Partly answered. The rest: 4 |
| 11 | When is a level taken; clock | Split: 5 and 11 |
| 12 | Refuse because a level lies just ahead? | **Removed.** Also a nearness filter |

## One reading to correct if it is wrong

I read the low side as the mirror: double low, taken downwards, two legs up, long. The source mirrors every step, and your confirmed long setup starts with taking an old low, then two legs up (rules S3, S4). You did not say so for double lows in words. I also take the direction from the source: taking a double high leads to a **short**.

**No price test starts until you approve the definitions and the test plan** (section 7 of the investigation).
