# Decisions on liquidity

**Twelve questions only you can answer.** I give the evidence and the effect, not the answer. Details: [2_INVESTIGATION.md](2_INVESTIGATION.md).

**Withdrawn from my last package:** rule E6 with a distance of 1R, and the list of levels it covers. Your correction is confirmed. The distance and the list are not.

**How to read the effects:** Forex 15m/1m, average per trade after costs, replayed from recorded signals. It is a first look, not a new test. For comparison: 400 trades at −0.39R with your targets, 823 at −0.26R with everything closed at 3R. **No option below had a positive average there, so the figures cannot choose for you.**

You can answer in short form, for example "1: equal lows and daily. 2: B."

## The most important ones

### 1. Which untouched levels forbid an entry?

| | |
|---|---|
| **Your words** | "trades should not be entered against those places … Other liquidity zones are session opens, daily highs and lows, and so on" |
| **Source** | No level forbids an entry. ADR-021 treats swings, daily, weekly, monthly and 52-week levels as stronger than equal, session and open levels |
| **Possible readings** | **A** Equal lows/highs only. **B** Equal, daily, session highs/lows and session opens. **C** Every level the source knows. **D** A list you give |
| **Example** | [L1](charts/L1_the_refused_long_rebuilt_from_raw_prices.png): refused under A, B and C |
| **Effect, using 1R only as an example** | A: 305 trades, −0.46R. B: 93, −0.62R. C: 46, −0.25R, too few to judge |
| **Decide** | The list. Are some only a warning? |

### 2. What are "equal" lows?

| | |
|---|---|
| **Source** | Two swing lows within 0.10 ATR of each other, at most 500 candles apart. It uses their average price, and keeps the pair even if price went through the first low before the second formed |
| **Possible readings** | **A** As the source. **B** Both lows must still be intact. **C** Three lows, as in your picture. **D** A different closeness, for example in pips |
| **Example** | [L1](charts/L1_the_refused_long_rebuilt_from_raw_prices.png): 0.1 pip apart, both intact. [L3](charts/L3_three_cases_your_decision_must_cover.png) panel A: an averaged pair between entry and stop |
| **Effect** | Orders with such a pair between the entry and 1R beyond the stop: A 61%, B 27%. C and D not measured |
| **Decide** | A, B, C or D, and how close is equal |

### 3. How near is too near?

| | |
|---|---|
| **Source** | Nothing. My 1R was an invention |
| **Possible readings** | **A** A distance beyond the stop. **B** A distance from the entry. **C** Any untouched level below, however far. **D** No number: a visual judgement, which cannot be coded |
| **Example** | [L1](charts/L1_the_refused_long_rebuilt_from_raw_prices.png): 0.43R beyond the stop, 1.43R from the entry. [L2](charts/L2_the_same_situation_for_a_short.png): 0.17R and 1.17R |
| **Effect, equal lows with both intact** | 0.25R: 328 trades, −0.44R. 0.5R: 319, −0.42R. 1R: 305, −0.46R. 1.5R: 293, −0.44R. 2R: 284, −0.43R |
| **Decide** | Measured from where, in R, pips or ATR, and how much |

### 4. Does a level between entry and stop count too?

| | |
|---|---|
| **Source** | Nothing |
| **Possible readings** | **A** Yes, any untouched level behind the entry. **B** No, only beyond the stop. The stop already allows for the move through it |
| **Example** | [L3](charts/L3_three_cases_your_decision_must_cover.png) panel A: equal highs between entry and stop. That short won +2.89R at 3R |
| **Effect** | It matters a lot. Equal levels as the source stores them lie there in 46% of orders; with both intact, 14%. All refusal figures in this document use A |
| **Decide** | A or B |

### 5. How old may a level be, and on which timeframe?

| | |
|---|---|
| **Source** | No age limit, but only the newest 150 records are kept, about a week on 15m. Equal lows are found on the setup chart only |
| **Possible readings** | **A** Any age until taken. **B** Only the same day or week. **C** Only while visible on your chart. Also: do equal lows on the 1m or 4h chart count? |
| **Example** | [L2](charts/L2_the_same_situation_for_a_short.png): the equal highs were four days old |
| **Effect** | With no level forgotten, equal levels as stored are near in 62% of orders instead of 61%. An age limit was not measured |
| **Decide** | Age limit, and the timeframes that count |

### 6. What happens to the setup?

| | |
|---|---|
| **Source** | Nothing |
| **Possible readings** | **A** Refuse it for good. **B** Refuse now; it may signal again. **C** Wait until the equal lows are taken, then allow the long. **D** Put the stop behind the equal lows |
| **Your earlier words** | The stop should leave room and reduce the chance of price taking liquidity "immediately around the structural level". This could support D, but gives no formula |
| **Example** | [L1](charts/L1_the_refused_long_rebuilt_from_raw_prices.png): the lows were taken 35 minutes after the stop. Within the data that followed, price came back to 0.8645 but not to the entry at 0.864575 |
| **Effect** | A and B gave the same trades for equal levels. C and D not measured; C needs a full rerun |
| **Decide** | A, B, C or D |

### 7. How do session opens work?

| | |
|---|---|
| **Your words** | Session opens are liquidity zones |
| **Source** | Asia, London, New York and overlap opens are recorded, but used up on their own first candle. They can never refuse, start a setup or be a target |
| **Possible readings** | **A** Untouched from the next candle until price returns. **B** Valid only on the same day. **C** Only drawn on the chart. Also: is an open above price a target for longs, and below price a target for shorts? |
| **Example** | [L3](charts/L3_three_cases_your_decision_must_cover.png) panel B: New York open 0.09R beyond the stop |
| **Effect, reading A with 1R as an example** | 373 trades, −0.42R |
| **Decide** | Which opens, how long they stay valid, and what they may do |

### 8. Which level is the target?

| | |
|---|---|
| **Your words** | Equal lows "should be targets" |
| **Source** | Half at 3R, the rest at the nearest untouched level 10R to 20R away. Nearer levels are ignored (ADR-036). Your target rule stays as it is unless you change it |
| **Possible readings** | **A** Keep it. **B** Everything at the nearest level. **C** Half at the nearest level, the rest at 10–20R. **D** Equal highs/lows come first, before other levels |
| **Example** | [L1](charts/L1_the_refused_long_rebuilt_from_raw_prices.png) panel C: levels at 1.97R, 4.25R, 7.29R and 8.62R were passed over for 11.0R |
| **Effect** | A: 400 trades, −0.39R. B: −0.37R with a level at least 1R away, −0.30R at least 3R away. C: −0.43R. D with equal levels only, at least 3R away: −0.45R |
| **Decide** | A, B, C or D, and the smallest distance allowed |

## The others

### 9. Should old untouched levels be remembered?

| | |
|---|---|
| **Source** | Keeps the newest 150 records, including used ones. 52-week levels are in your rules but never existed in the test, because of my test setup |
| **Possible readings** | **A** Keep the limit. **B** Remember every level until it is taken |
| **Example** | [L3](charts/L3_three_cases_your_decision_must_cover.png) panel C: a daily high of 16 December at 10.4R had been forgotten by 24 December |
| **Effect** | 680 of 801 signals without a 10–20R target had one. With B, your target rule gives 724 trades at −0.27R (−0.42 to −0.11) instead of 400 at −0.39R |
| **Decide** | A or B. The 52-week fault is mine and must be repaired either way |

### 10. May taking equal lows, a session low or an open start a long setup?

| | |
|---|---|
| **Source** | No. Only swings, daily, weekly, monthly and 52-week levels may (ADR-021). Equal levels can be switched on by you (ADR-022) |
| **Possible readings** | **A** Keep it. **B** Equal lows too. **C** Session lows too. **D** Opens too |
| **Example** | [L1](charts/L1_the_refused_long_rebuilt_from_raw_prices.png): after 14:09 the three lows were taken. One was also a swing low, so this case could start a setup even under A |
| **Effect** | **Unknown.** These setups were never recorded. Needs a full rerun |
| **Decide** | Which kinds may start a setup |

### 11. When is a level taken, and which clock applies?

| | |
|---|---|
| **Source** | The first trade beyond it uses it up, even by a small wick. The day starts at 00:00 UTC. The test's Asia session was 15:00 to 24:00 UTC, while you may mean 00:00 to 09:00 |
| **Possible readings** | **Taken: A** First touch beyond. **B** Only a grab or a clear close, as in your rule for taking the low. **Clock:** UTC, broker time, New York close, or your own hours |
| **Example** | [L1](charts/L1_the_refused_long_rebuilt_from_raw_prices.png) panel C: the low of 22 December, made at 15:00 UTC, counts as the Asia low only because the test's Asia session starts at 15:00 |
| **Effect** | Not measured. It changes daily and session levels everywhere |
| **Decide** | A or B, when the day starts, and the hours of each session |

### 12. May a trade have a level just ahead of it?

| | |
|---|---|
| **Source** | Allowed, at any distance |
| **Possible readings** | **A** Allowed, price is expected to go there. **B** Refuse if a level lies nearer than some distance, because price may turn there |
| **Example** | [L1](charts/L1_the_refused_long_rebuilt_from_raw_prices.png) panel C: equal highs 1.97R above the entry, before the 3R target |
| **Effect, any level except opens** | Refuse nearer than 1R: 391 trades, −0.39R. 2R: 351, −0.50R. 3R: 292, −0.50R |
| **Decide** | A or B, and the distance |

## After your answers

I would write them as exact rules and send you the final test list. **No full run starts before you approve it.** The proposed plan is in section 7 of the investigation.

**Standing conclusion:** there is still no evidence that justifies building the EA. Whether your corrected strategy itself makes or loses money is open, because questions 6C, 9 and 10 change which setups exist.
