# Decision guide: six liquidity questions

Belongs to version 3 of the liquidity investigation. **No price test was run and no rule was changed.** The charts show structure only, with no trade results. Where I say your words point one way, that is a reading, not a decision.

**Quick answer sheet**

| No. | Question | Answer with |
|---|---|---|
| 1 | At which point in D1 are the equal highs established? | a, b, c, d or "none yet" |
| 2 | Which way of counting in D2 is yours? | 1, 2, 3 or 4 |
| 3 | Which candle in D3 is the first that takes the double low? | A, B or C |
| 4 | May the long in D4, panel B, count? | Yes, no, or "only if …" |
| 5 | After which candle in D5 is the level taken, in B and in C? | A number for each, or "never" |
| 6 | Which final target would you choose in D6, and why? | A to G, and your reason |

---

## 1. Which range must price break?

![D1](charts/D1_which_range_must_break.png)

**The ambiguity.** You said price must break a longer-term range, not the last local high or low. Several larger ranges exist at the same time.

| Range | What it is | In D1 |
|---|---|---|
| **Larger swing, same chart** | Turning point with 20 or 50 candles each side | 20 candles: broken first. 50 candles: much later |
| **Swing on a larger chart** | Turning point with 3 candles each side on, for example, the 4-hour chart | Same low as the 50-candle swing |
| **Previous day, week, month** | High and low of a calendar period. It need not be a turning point | Day: broken the same day. Week: not broken |

**Worth knowing:** on a 15m chart, a 50-candle swing covers 12.5 hours each side and a 4-hour swing covers 12. **They are nearly the same thing.** They only separate when the setup chart is not 15m.

**Effect on signals**

- A nearer range (a, b): levels are established sooner and more often, so more setups can start from them.
- A farther range (c, d, week): fewer levels, later. Some highs are taken before they are ever established.
- Wick or close: for the same low, D1 shows **four days** between the first wick (c) and the first close (d).

| | |
|---|---|
| **Your words support** | Any of the larger ranges. They rule out the small 3-candle swing |
| **Cannot be inferred** | Which larger range. Wick or close |
| **Source** | Asks for no break at all. Lines 874–875, 2227–2261. Larger swings: 1119, 1121, 1331–1334. Larger chart: 210–310, 1203 |

> **Question 1. At which point in D1 are the equal highs established for you: a, b, c, d, or none yet?**

*If you choose a, add "wick" or "close" (05:00 or 06:30). If you choose c or d, add "50-candle" or "4-hour". R15A cannot help here: there, all these ranges give the same high, 0.867400.*

---

## 2. How are visits counted?

![D2](charts/D2_how_are_the_visits_counted.png)

**The ambiguity.** You wrote that price has "retested and moved away from the same price position at least twice". The first low could count as one of the two, or only the retests. It is also open whether every move away must break the longer-term range.

**Four terms**

| Term | In D2 |
|---|---|
| First occurrence | Visit 1 |
| Retest | Visits 2, 3 and 4 |
| Departure | The move away after each visit |
| Sweep | Event 5. It ends the level |

**The four ways, applied to D2**

| | What counts | How often the range must break | Double low at | Triple low at | What event 5 takes |
|---|---|---|---|---|---|
| **1** | First low and retests | After every visit | Never | Never | No established level |
| **2** | First low and retests | Once is enough | Visit 2 | Visit 3 | A triple low |
| **3** | Only retests | After every visit | Never | Never | No established level |
| **4** | Only retests | Once is enough | Visit 3 | Visit 4 | A triple low |

Only the move after visit 1 broke a longer-term range here: the 20-candle high and the previous day high. The last known 50-candle and 4-hour highs were already below price at visit 1, so there was nothing left to break. If you choose one of those in question 1, this case needs a rule too.

**Effect on signals**

- Ways 1 and 3 give few levels. Tight repeated visits like these would never count.
- Ways 2 and 4 accept them. Way 4 needs one visit more.
- The count also decides what a triple is, and so when the triple rule applies.

| | |
|---|---|
| **Your words support** | Several visits before the sweep, with no fixed number. "Moved away at least twice" leans towards 1 or 3. Your CHF remark leans towards 2 or 4 |
| **Cannot be inferred** | Whether the first low counts. Whether every departure must break the range |
| **Source** | Two turning points are enough. No count, no triples. Lines 2227–2261 |

> **Question 2. Which row matches how you count in D2: 1, 2, 3 or 4?**

---

## 3. Line, zone or average?

![D3](charts/D3_line_zone_or_average.png)

**The ambiguity.** Equal highs or lows are never exactly equal. So it must be clear where the level is and when price is really beyond it.

| Reading | How it works | First taken in D3 |
|---|---|---|
| **Average line** | One line in the middle of the first two prices. **The source does this** | **A.** Price was only 0.3 pips below the line. The source calls it taken at the third visit |
| **Zone, strict outer edge** | From the lowest to the highest visit. Anything beyond the edge takes it | **A** as well, by 0.05 pips. That is less than a normal quote step |
| **Zone, small overshoot is still a visit** | Slightly beyond still counts as the same position | **C**, if 1.4 pips is not "small" for you |

The source has **two** separate settings of this kind: how close two prices must be to count as equal (0.10 ATR), and no allowance at all for going beyond the line.

**Effect on signals**

- Average line: levels are used up very early. A triple can hardly form, because the third visit often counts as the sweep.
- Strict edge: a little later, but still sensitive to tiny differences.
- Overshoot allowed: repeated visits survive and the sweep is a clear move. It needs a limit from you.

| | |
|---|---|
| **Your words support** | A **zone**. You also said price can visit several times before the sweep, which the average line often prevents |
| **Cannot be inferred** | How close is equal. How far beyond is still a visit. I propose no number |
| **Source** | Average: line 2246. Equal: 1135–1137, 2227–2243. Going beyond: 2664–2773 |

> **Question 3. Which candle in D3 is the first that takes the double low for you: A, B or C?**

---

## 4. Which setups must wait for an untaken triple?

![D4](charts/D4_which_setups_must_wait_for_a_triple.png)

**The ambiguity.** Two of your rules meet. A triple must be taken before the setup that follows. But a setup may also start from another valid level.

| Case | Status |
|---|---|
| **Panel A.** The setup starts from the triple itself | **Settled.** The triple is taken first |
| **Panel B.** The setup starts from another level while a triple is still untaken | **Open** |

**Effect on signals, panel B**

- **Yes, it may count:** the triple rule limits only its own setups. More signals.
- **No, it must wait:** fewer and later signals. An old triple far away could block setups for weeks, so you would have to say which triples count.
- **Only if …:** you name the condition.

**R15A as an example.** Its equal lows are **not** a reason to refuse the trade. They were not taken before the entry, and on the larger ranges in the source they were not established either. The likely start, the previous day low, is **reconstructed from prices. The log does not name it.** See chart L1 in version 3.

| | |
|---|---|
| **Your words support** | Both sides. "One valid start, not the only one" supports yes. "Must be taken out before the subsequent setup qualifies" can support no |
| **Already excluded** | Refusing a trade only because a level is near |
| **Cannot be inferred** | Whether "subsequent setup" means the triple's own setup or every setup |
| **Source** | Knows no triples, so it never waits. What may start a setup: 2696–2726, 3336–3415 |

> **Question 4. May the long in D4, panel B, count while the triple low is still untaken: yes, no, or only if (which condition)?**

---

## 5. When is the level taken?

![D5](charts/D5_when_has_the_level_been_taken.png)

**The ambiguity.** All three ways are allowed. But "significant" and "multiple" have no limits yet.

| Panel | What happened | Settled? |
|---|---|---|
| **A. Wick** | Went below and closed back above | **Yes**, at candle 1 |
| **B. Strong close** | Candle 1 closed below with a strong body. Two more closes followed | Open |
| **C. Small closes** | Four small closes above, then back | Open |

**About B, the R15A day:** the first candle below the previous day low **was strong**. Its body was 1.04 ATR and 72% of the candle, so it passed the source's strong-candle test (at least 1 ATR and 65%).

**Effect on signals**

| | Panel A | Panel B | Panel C |
|---|---|---|---|
| **PineScript** | Can start a setup | Cannot | Cannot |
| **Research copy** | Can | Can, from candle 1 | Can, from candle 3 |
| **Your rule** | Can | Can, once significant or multiple | Can, once multiple |

The table is about the **way** of taking, for a level that is allowed to start a setup. In both codes, equal highs and lows are not allowed to by default.

A stricter meaning gives fewer and later starts. The numbers in the research copy (1 ATR, 65%, three in a row) were **my assumptions**.

| | |
|---|---|
| **Your words support** | Any of the three ways. You also said "a little candle break below is not enough", so candle 1 in panel C alone does not count |
| **Cannot be inferred** | What makes a close significant. How many closes are multiple. Whether they must be in a row |
| **Source** | Lines 2677–2690, 2756–2761. Strong-candle settings: 1163–1164. Charts 03A, 03B and R01 in the evidence package |

> **Question 5. After which numbered candle is the level taken in panel B, and after which in panel C, if at all?**

---

## 6. How is the target chosen?

![D6](charts/D6_which_target_would_you_choose.png)

**The ambiguity.** You want distance and probability weighed, and the nearest level must not win automatically. What tells you that a level is more likely to be reached is not described yet.

| Kind | What it is | Today |
|---|---|---|
| **Fixed target** | A multiple of the risk. 3R exists even with no level there | Half closes at 3R |
| **Liquidity target** | A place with untaken liquidity | The rest goes to the nearest level from 10R to 20R: E in D6 |

**One point that sharpens the question.** Price must pass the nearer levels before it reaches a farther one. So a nearer level is **never less likely** to be reached. When you skip a nearer level, there must be another reason: a better reward, a more important level, or an expected turn.

**What could support a probability judgement**

| Evidence | Available now? |
|---|---|
| Signs you see at the entry: trend, what lies in between, importance of the level, session | Only you can name them |
| How often such levels were reached before the stop in the past | No. It needs exact definitions, your approval for a test, and prices not used before |
| My earlier check of equal levels | **Not enough.** Price reached them about as often as places equally far away on the other side. It used the source's definition, not yours |
| Simple arithmetic: a full exit at 3R must succeed in 25% of trades to break even, at 11R in 8.3%, before costs | Yes. It shows what is needed, not what will happen |

**Effect on signals**

- Entries stay the same **if** a nearer level may be used when nothing lies between 10R and 20R. Today such a setup gets **no plan**, so changing this would add trades.
- Exits come earlier with nearer targets and later with farther ones.

| | |
|---|---|
| **Your words support** | Triple or another valid level. Not automatically the nearest. Target chosen only after the entry |
| **In conflict with** | The source, which always takes the nearest in its range |
| **Cannot be inferred** | Your signs for probability. Whether the 3R half and the 10R lower limit stay. Both remain in place until you say otherwise |
| **Source** | Lines 1199–1200, 1934–1960. ADR-035, ADR-036 |

> **Question 6. Which final target would you choose in D6, A to G, and what on the chart makes you choose it over the others?**

*The chart ends at the entry on purpose, so the outcome does not influence you.*

---

## Still open, smaller

| No. | Topic | What is missing |
|---|---|---|
| 7 | **Session levels** | Can a taken session high, low or open start a setup? How long is an open valid? |
| 8 | **Level age** | How old may a level be? Do levels from other charts count? |
| 9 | **Level memory** | Should every untaken level be remembered, instead of the newest 150 records? |
| 10 | **Stop buffer** | Fixed, widened by eye, or a rule you can describe? |
| 11 | **Session clock** | When does your day start, and when do the sessions run? |

Question 11 also affects "previous day" in questions 1 and 5. All charts here use a day that starts at 00:00 UTC.

## What stays as it is

All rules you confirmed before are unchanged: S1 to S11, E1 to E5, O1 to O7 and the rules in the version 3 specification. The withdrawn refusal rule E6 stays withdrawn.

## How the examples were made

- **D1, D2, D3, D5, D6:** recorded USDCHF prices. D1 was picked by a fixed rule, printed on the chart. D2 is one of two cases with at least four visits found by a search from September to December. D5 A continues D2, B is R15A, and C is a recent day with small closes only. They are examples, not statistics.
- **D4:** drawn by hand.
- **"The source did …" in D2 and D3:** I replayed the source's rule for equal lows on these candles. It is not a TradingView recording.
- **Scripts:** `scripts/`. **R15A charts and evidence:** version 3, chart L1 and sections 1 and 5 of `3_INVESTIGATION.md`.
