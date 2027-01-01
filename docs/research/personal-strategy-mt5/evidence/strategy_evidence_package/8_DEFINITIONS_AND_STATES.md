# Exact definitions and state changes

Everything is written for a long. A short is the mirror. Each line says who decided it:

- **YOU**: your words.
- **SOURCE**: already in your documents or Pine Script, and you have not disputed it.
- **ASSUMED**: a number or reading I had to pick so the tests could run. Not a rule until you say so.
- **UNRESOLVED**: your words do not settle it.

All checks use closed candles, except the fill and the stop of a live order. ATR means ATR(14) on the timeframe being read.

## 1. Taking the low

"The level" is an important low (rule S2) that has not been taken before.

| Way | Exact test on one closed candle | Decided by |
|---|---|---|
| **Wick** | Low below the level **and** close above the level. A close exactly on the level also counts as a wick | YOU; the equal close is ASSUMED |
| **One significant close** | Previous close at or above the level, this close below it, the candle is bearish, body at least **1 × ATR** and at least **65%** of the candle's range | YOU for the rule; both numbers ASSUMED (they are the source's own strong-candle test) |
| **Several closes** | **3** closes in a row below the level. The first may be small | YOU for "plenty of candles"; 3 and "in a row" are ASSUMED |
| **Small start, then strong** | After one or two small closes below, a significant bearish candle also closes below | ASSUMED: follows from the two rows above |
| **Not enough** | One small close below | YOU |

| Follow-up | Rule | Decided by |
|---|---|---|
| Retest of the broken level | Allowed, never required | YOU |
| A deeper low afterwards | Does not cancel | YOU |
| Moment it counts from | The first candle beyond the level, once the break is accepted | ASSUMED |
| Lifetime | Leg 1 must be found within 500 setup candles | SOURCE |
| Entry timeframe | The same three ways, measured on its own candles and ATR; lifetime 200 candles | YOU for the ways; SOURCE for 200 |

**Not settled by your words, and not hidden:**

| # | Case | What the research copy does now |
|---|---|---|
| T1 | One small close below, and the next candle closes back above. Is that a liquidity grab over two candles, or a "little candle break"? | **Refused.** The level is spent |
| T2 | Closes below, one close back above, closes below again. Does the count go on? | **No.** The count ends and the level is spent |
| T3 | How big is "significant"? | 1 × ATR and 65% |
| T4 | How many are "plenty"? | 3 |
| T5 | Does a small break followed by a clean retest from below and a reversal count? | **Refused**, unless one of the ways above is met |

### Case T1 in detail: one small close below, then recovery. UNRESOLVED

Example, long, old low at 1.1000. Candle 1 closes at 1.0998 with a small body. Candle 2 closes at 1.1006.

| Reading | What supports it | What would happen |
|---|---|---|
| **A. It is a liquidity grab, spread over two candles** | You: a grab is a wick through the level that closes back. On a 30-minute chart these same two candles can be exactly that wick | The low counts as taken from candle 1. If two legs follow, there is a setup |
| **B. It is only "a little candle break"** | You: "a little candle break below is not enough" | No setup from this event. The level is spent, so a later clean grab of the **same** level cannot start one either |
| **C. It is neither. The level stays open** | Neither sentence says that a failed small break uses the level up | No setup now, but a later wick, significant close or 3 closes at the same level still counts |

Consequences: A gives the most setups, B the fewest, C lies between them. A and B can also disagree between timeframes: the same prices can be a valid grab on 30m and a refused little break on 15m.

**How often it matters.** On 15-minute candles of the 11 pairs, 2023 to 2026, 30,322 swing lows and highs (20 candles on each side) were taken. This is a count only; no setups or results were looked at:

| How the level was taken | Times | Share |
|---|---|---|
| Wick that closes back | 15,246 | 50% |
| One significant close | 8,779 | 29% |
| Three closes in a row | 2,649 | 9% |
| **One small close, then back above (T1)** | **2,198** | **7%** |
| Two small closes, then back above | 822 | 3% |
| Small start, then a significant close | 628 | 2% |

**The code had to do something, so the test runs behave like B.** That is not a decision and not a recommendation. All results in this package carry this condition.

## 2. Significant close and clear break: two different tests

| Name | Used for | Test | Decided by |
|---|---|---|---|
| Significant candle | Taking the low | Body against ATR and against its own range | See above |
| Clear break | Leg 2 against leg 1 | Best close of leg 2 at least **15%** of leg 1's height above the leg 1 high | YOU ("about 15/25% or more"). 15 instead of 25 is ASSUMED |
| Break of the old high | S6 and condition 3 of S10 | A close above it. No minimum size | YOU for the break; "no minimum" is UNRESOLVED |

A wick never makes a break. A close exactly on the level is not a break (ASSUMED).

## 3. The two legs

| Term | Exact meaning | Decided by |
|---|---|---|
| Swing point | A high or low with 3 lower highs or higher lows on both sides; 2 on the entry timeframe | SOURCE |
| Leg 1 | From the swing low after the grab to the next swing high | YOU, SOURCE |
| Leg 2 | From the higher low to the next swing high above leg 1 | YOU |
| Old high | Last swing high of the down-move before the grab | YOU |
| Height of leg 1 | Highest wick minus lowest wick of the **whole leg** | YOU ("the entire move from the low to the high"); wicks are ASSUMED |
| Pullback share | (leg 1 high − higher low) ÷ height of leg 1 | YOU |
| Imbalance in leg 1 | Low of a candle above the high of the candle two before it, inside leg 1. No minimum size | SOURCE; a tiny gap also counts, UNRESOLVED |

## 4. Two separate questions: is the setup valid, and which leg gives the entry?

**Valid setup:** low taken, two legs, leg 2 clearly above leg 1, structure broken by one of the legs, momentum, trend filter.

**Entry source,** decided only after the setup is valid:

| Imbalance in leg 1 | Pullback | Who closed above the old high | Entry source | Tests |
|---|---|---|---|---|
| Yes | under 75% | Leg 1 | Leg 1 | ok, e72 |
| **Yes** | **over 70%, under 75%** | **only leg 2** | **Leg 1. Confirmed by you** | **d72** |
| Yes | 75% or more | any | **None.** Leg 1 is finished and condition 1 blocks leg 2 | r76, d78 |
| No | up to 70% | only leg 2 | Leg 2 (1 + 3) | optB2 |
| No | up to 70% | Leg 1 | Leg 1 if it has a strong candle, otherwise none | optB2bos1 (none) |
| No | over 70% | only leg 2 | Leg 2 (1 + 2 + 3) | b72, b83 |
| No | over 70% | Leg 1 | Leg 2 (1 + 2) | b12, b77 |
| No | any | nobody | None from leg 2 | bflat, bflat72 |
| No, and no strong candle in leg 1 | 69% | Leg 1 | None | b69 |

### At the limits: 70%, between, and 75%

Your words: "over 70%" for the deep pullback, and "75%" or more ends leg 1. So exactly 70% is **not** deep, and exactly 75% **is** the end of leg 1. Each cell was drawn and run, long and short, at the exact limit and one price step beside it.

| Pullback of the whole leg 1 | Is it deep (condition 2)? | Are leg 1's zones alive? |
|---|---|---|
| exactly 70.0% | No | Yes |
| over 70%, under 75% | Yes | Yes |
| exactly 75.0% and more | Yes | **No** |

**Case you confirmed: leg 1 has an imbalance, only leg 2 closes above the old high**

Being the entry *source* and being *eligible* for an entry are two steps. A deep pullback often touches leg 1's zones itself. By your first-return rule that visit uses the zone up.

| Pullback | Entry source | Leg 1 zone lies... | State path | Entry possible? |
|---|---|---|---|---|
| 70.0% | Leg 1 | below the pullback low, untouched | LEG2 → CONFIRMED → ZONE_LIVE → SCANNING → plan | **Yes** (test `qu70`: one plan) |
| 70.0% | Leg 1 | where the pullback touched it | LEG2 → CONFIRMED → CLOSED: zone used up | **No** (test `qd70`) |
| over 70%, under 75% | Leg 1 | below the pullback low, untouched | the same as in row 1 | **Yes** (`qu70p`, `qu75m`: one plan each) |
| over 70%, under 75% | Leg 1 | where the pullback touched it | the same as in row 2 | **No** (`qd70p`, `qd75m`) |
| 75.0% and more | **None** | anywhere | LEG2 → CLOSED: no usable zone | **No** (`qu75`, `qd75`) |

- **Why the source is leg 1 at 70% and between:** the setup is valid, because leg 2 closed above the old high. Leg 2 may not supply the entry, because your first condition (no imbalance in leg 1) fails. Conditions 2 and 3 do not change that.
- **Why there can still be no entry:** the source is right, but its zone was already used once.
- **Why nothing is left at 75%:** the 75% rule ends leg 1's zones, and the confirmed rule does not hand the entry to leg 2.
- **What this means in practice:** with a pullback over 70%, a leg 1 zone is only usable if it lies in the lowest 25 to 30% of leg 1.

**The other three combinations**

| Leg 1 | Pullback 70.0% | 70% to 75% | 75.0% and more |
|---|---|---|---|
| No imbalance, only leg 2 closes above the old high | Leg 2, by 1 + 3 | Leg 2, by 1 + 2 + 3 | Leg 2, by 1 + 2 + 3 |
| No imbalance, leg 1 closes above the old high | None from leg 2, only condition 1 holds. Leg 1 needs a strong candle | Leg 2, by 1 + 2 | Leg 2, by 1 + 2 |
| Imbalance, leg 1 closes above the old high | Leg 1 | Leg 1 | None |

This table names the source only. The zone must also be unused, as above.

A CONFIRMED setup still gives no order by itself. The zone must be unused, price must return, and the entry timeframe must confirm.

Tests: `qu`, `qd`, `qb`, `qc`, `qr`, each with `70`, `70p` (one step deeper), `75m` (one step shallower) and `75`.

## 5. Life of an entry zone

| From | Event | To | Decided by |
|---|---|---|---|
| Formed | One closed setup candle lies fully above the zone | **Left** | YOU ("must first leave"); one full candle is ASSUMED |
| Formed or left | A wick trades below the zone's far edge | **Invalid** | SOURCE |
| Left, setup **not yet confirmed** | First later candle touches the near edge | **Used up.** A later confirmation does not revive it | YOU |
| Left | Setup confirmed | **Live** | YOU |
| Live | First later candle touches the near edge | **Returned.** Entry scan starts inside that same candle. The zone cannot be used again | YOU |
| Live | 300 setup candles without a return | **Expired** | SOURCE |
| Returned | Price trades beyond the structural level | **Cancelled** | YOU ("slightly beyond the relevant low"); ending the scan there is ASSUMED |
| Returned | 1,200 entry candles without confirmation | **Timed out** | SOURCE |
| Returned | Entry timeframe confirms, target found | **Plan** | YOU, SOURCE |
| Returned | Entry timeframe confirms, no level between 10R and 20R | **No plan** | SOURCE |

If a candle both touches the near edge and breaks the far edge, the zone is invalid, not returned (SOURCE).

An order block and an imbalance of the same setup are two zones with separate lives. Together they give at most one plan (YOU: "no repeated entries").

**A breaker block is something else.** It is an old block that price has broken and now meets from the other side. It has its own life, shown in charts 08A and 08B, and never gives, cancels or prices an entry.

## 6. What ends what

| Event | Ends | Does not end |
|---|---|---|
| Pullback of 75% or more | Zones of leg 1 | The setup idea, if leg 2 may supply the entry |
| First return | That zone | The other zone of the setup, until a plan exists |
| Price below the protected higher low (leg-2 entry) | The leg-2 zone | – |
| A plan is made | All zones of that setup | Other setups |
| More legs before the return | **Nothing.** How far is "too far" is UNRESOLVED | – |
| A deeper low after the grab, before leg 1 | Nothing | – |
