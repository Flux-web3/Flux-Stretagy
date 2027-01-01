# Liquidity specification

**Third version, with your answers from both messages.** This is a description of your intended strategy. It is not code, and nothing here has been tested on prices.

Three marks are used: **RULE** is confirmed by you. **EXISTING** is a confirmed rule from before, unchanged. **OPEN** needs your decision in [2_DECISIONS.md](2_DECISIONS.md).

![S1](charts/S1_from_liquidity_to_target_seven_separate_stages.png)

## 1. The seven stages

| Stage | Question it answers | What it does **not** mean |
|---|---|---|
| 1. Formation | Has price turned at the same position more than once? | Not yet liquidity |
| 2. Establishment | Did price move away and break a longer-term range? | Not a reason to trade |
| 3. Return | Has price come back to the position? | Not yet taken |
| 4. Taking | Did price go beyond it in one of three ways? | **Not an entry signal** |
| 5. Setup | Did the two legs and the clear break follow? | Not yet an entry |
| 6. Entry | Did price return to the zone and confirm? | Says nothing about the target |
| 7. Target | Where should the trade go? | A separate decision |

## 2. Formation

| No. | Rule | Status |
|---|---|---|
| F1 | Equal highs or lows form when price has retested and moved away from the same price position **at least twice** | RULE |
| F2 | A possible equal high is not yet liquidity | RULE |
| F3 | How visits are counted, and what makes a triple | OPEN 2 |
| F4 | How close prices must be to count as "the same position", and where the level lies | OPEN 3 |

## 3. Establishment

| No. | Rule | Status |
|---|---|---|
| B1 | Price must move away by breaking a **longer-term price-range structure** | RULE |
| B2 | Breaking only the immediately preceding local high or low is not enough | RULE |
| B3 | For highs, the break goes down. For lows, it goes up | From the words "moves away" |
| B4 | Which longer-term range | OPEN 1 |

Part 9 shows how B1 can be read from structures the source already knows.

## 4. Return

| No. | Rule | Status |
|---|---|---|
| R1 | When price comes back to the retested position, the position counts as a **liquidity zone** | RULE |
| R2 | Price may come back several times before it takes the zone. There is no fixed number, and the taking is not tied to the second touch | RULE |
| R3 | A return that does not take the level changes nothing. The zone stays open | Follows from R2 |

## 5. Taking the liquidity

![S2](charts/S2_three_ways_to_take_equal_high_or_triple_high_liquidity.png)

| No. | Rule | Status |
|---|---|---|
| T1 | A wick beyond the level that returns, **or** | RULE |
| T2 | a significant candle that closes beyond, **or** | RULE |
| T3 | multiple candle closes beyond | RULE |
| T4 | Any one is enough. No single method is the standard | RULE |
| T5 | What "significant" and "multiple" mean | OPEN 5 |

**The same example in words.** A triple high lies at 1.1000. **T1:** a candle reaches 1.1006 but closes at 1.0996. **T2:** one strong candle closes at 1.1010. **T3:** several small candles close at 1.1002, 1.1003 and 1.1004. All three can take the level. The numbers are only an example.

## 6. Setup qualification

| No. | Rule | Status |
|---|---|---|
| Q1 | The liquidity must be taken **before** the setup that follows can count | RULE |
| Q2 | Taking a double high or low is **one** valid starting condition, not the only one | RULE |
| Q3 | A **triple** high or low must be taken before the following setup qualifies. This is a condition, not an option | RULE |
| Q4 | Which setups must wait for which triple | OPEN 4 |
| Q5 | Taking it is not enough: two legs, clear break, break of a significant high or low, and momentum must follow | EXISTING, S4 to S11 |
| Q6 | A level merely being close to the entry or stop does not refuse a setup | RULE |

**How Q2 and Q3 fit together:** a setup may start in other ways, for example from a previous day low. But a setup that follows a triple high or low may not come before that triple has been taken.

## 7. Entry

| No. | Rule | Status |
|---|---|---|
| E1 | Equal and triple levels are liquidity, **not entry places** | RULE |
| E2 | Entry only on the first return to the order block or imbalance, confirmed on the entry timeframe | EXISTING |

## 8. Target selection

| No. | Rule | Status |
|---|---|---|
| G1 | The target is chosen **after** a valid entry, as its own decision | RULE |
| G2 | A triple level may be the target | RULE |
| G3 | Another valid level may be chosen instead, if it is closer **and** more likely to be reached | RULE |
| G4 | The choice weighs relative distance and probability. **The nearest level does not win automatically** | RULE |
| G5 | Triple levels are especially important liquidity, but not solid, dependable barriers | RULE |
| G6 | How probability is judged, and whether the 3R and 10R to 20R limits still apply | OPEN 6 |

**The decision in steps**

1. List the untaken, valid liquidity levels on the target side.
2. Mark which of them are triples.
3. Is another valid level closer than the triple?
   - No: the triple is a candidate. It is still not certain to be reached (G5).
   - Yes: compare the two on distance **and** probability. Closer alone is not enough.
4. Choose one. **How to do step 3 by rule is OPEN 6.** Until then a program cannot make this choice.

**Two different triples.** The triple that must be taken first lies on the side where the setup starts. The target triple lies on the other side. For a short: triple high taken first, triple low as a possible target.

## 9. How "breaks a longer-term range" can be read from the source

The source already knows several kinds of range and records when price breaks them. So the rule can be written without a new number. You only choose which one you mean.

| Structure in the source | What it is | Fits your words? |
|---|---|---|
| Internal and swing structure | Small turning points, 1 and 3 candles each side | **No.** This is the local high or low you excluded |
| Intermediate-term swing | Turning point with 20 candles each side | Possible |
| Long-term swing | Turning point with 50 candles each side | Possible |
| Higher-timeframe structure | Swings of a chosen larger chart, with their breaks | Possible |
| Previous day, week or month | High and low of that period | Possible, if "range" means a period |

**The rule in words, with the choice left blank**

> When price forms equal highs, note the low of the *[chosen structure]* that is known at that moment. The equal highs are established when price breaks that low. For equal lows, use the high.

- **No new number is invented.** 20 and 50 are existing settings in the source. They are not values you have confirmed.
- **A wick or a close?** The source records both kinds of break separately. That is part of OPEN 1.
- **A delay to know about:** a 20-candle swing is known only 20 candles later, a 50-candle swing 50 candles later. The code may use only ranges it already knows.

## 10. Highs and lows

You now describe highs and lows together, so every rule is written for both. The direction comes from the source: taking highs prepares a **short**, taking lows a **long**.
