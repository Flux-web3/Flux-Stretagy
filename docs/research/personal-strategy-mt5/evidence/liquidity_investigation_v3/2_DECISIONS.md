# Open decisions on liquidity

**Third version.** Everything you answered is out. **Six questions** are needed for the liquidity rules. **Five smaller ones** are left from before. I suggest no answers.

**Answered, not asked again**

| Topic | Your answer |
|---|---|
| Moved away | Price breaks a longer-term range, not just the local high or low |
| When it is liquidity | After at least two retests with a move away, when price returns |
| Number of touches before it is taken | Not fixed |
| Which way of taking counts | Wick, significant close, or multiple closes |
| Is a double high required for every setup? | No. It is one valid start |
| Triple level | Must be taken before the setup that follows it |
| Order "taken, then setup" | Strict |
| Triple as target | Possible, but so is a closer level that is more likely to be reached. Nearest does not win automatically |

## Needed for the liquidity rules

### 1. Which range must price break?

"Longer-term price-range structure" can mean different things in the source:

- **A** the last bigger swing on the same chart (20 or 50 candles each side)
- **B** the last swing on a larger chart, such as 4 hours
- **C** the previous day's, week's or month's high or low
- **D** something else you can show me

**Also:** is a wick through it enough, or must a candle close beyond it?

**Example:** in [L1](charts/L1_r15a_under_your_clarified_rules.png), A, B with the 4-hour chart, and C with the previous day all point to the same high, 0.867400.

### 2. How do you count the visits?

You wrote "retested and moved away ... at least twice". This can be read in two ways:

| | Double high | Triple high |
|---|---|---|
| **A** The first high counts | Two highs | Three highs |
| **B** Only retests count | First high and two retests | One more than that |

**Also:** must price break the longer-term range after **every** visit, or only once, before the return?

### 3. When is it "the same price position"?

- How far apart may two highs be? The source allows 0.10 ATR.
- Is it a **line** or a **zone**? You call it a zone. The source uses one line, the average of the two highs.
- If it is a zone: is it taken when price passes its **outer** edge?

**Why it matters:** with the average line, a third high at the same price as the higher of the first two already counts as "taken".

### 4. Which setups must wait for a triple?

A triple must be taken before the setup that follows. But a setup can also start from another level. Suppose there is an untaken triple low below price, and a long setup starts because the previous day low was taken.

- **A** That setup may count. The triple rule applies only to setups that start from the triple.
- **B** That setup must wait until the triple low is taken too.

**If B:** which triples count? Any distance and any age? You rejected refusing trades because a level is near, so I will not set a limit myself.

### 5. What are "significant" and "multiple"?

- What do you look at to call a close **significant**?
- How many closes are **multiple**? Must they be in a row?

The finished test used a body of at least 1 ATR and 65% of the candle, and three closes in a row. **Those were my numbers, not yours.** Two or three chart examples from you would help more than a number.

### 6. How do you judge which target is more likely to be reached?

- **What do you look at?** For example the trend, how often a level was visited, what lies in between, the session. Please name your own signs.
- **Do the present limits stay?** Today half closes at 3R, and the other half goes to a level between 10R and 20R. May a more likely level **nearer than 10R** replace it?

Until this can be described, a program cannot choose between two targets.

## Smaller questions from before

| No. | Question | What the source does today |
|---|---|---|
| 7 | **Session levels:** can a taken session high, low or open start a setup? How long is an open valid? | None of them can start a setup. An open is used up on its first candle |
| 8 | **Age:** how old may a level be, and do levels from other charts count? | No age limit. The two highs may be up to 500 candles apart. Only the setup chart is searched |
| 9 | **Memory:** should the code remember every untaken level? | It keeps the newest 150 records |
| 10 | **Stop buffer:** fixed, widened by eye, or a rule you can describe? | Fixed. This is only about the stop, not about refusing a trade |
| 11 | **Clock:** when does your day start, and when do the sessions run? | Day from 00:00 UTC. Asia from 15:00 to 24:00 UTC |

## Two readings of mine to correct if wrong

- Taking highs prepares a short, and taking lows a long.
- An established level can already be a **target** before price returns to it. You said it counts as a liquidity zone "when price returns". A target must be known earlier, so I read the return as the moment it matters for a **setup**.
