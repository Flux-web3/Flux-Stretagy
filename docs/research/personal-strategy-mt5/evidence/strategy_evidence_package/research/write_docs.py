import json,csv,docs5 as F,docs10 as S,numpy as np
A='../atlas3/'; T=F.T; J=lambda n:json.load(open('snap/final_results_2/'+n+'.json')); FN=json.load(open('out/res_finance.json'))
w=lambda n,s:open(A+n,'w').write(s.strip()+'\n')
sd={e:np.std([float(r['net_r']) for r in csv.DictReader(open(f'snap/final_results_2/trades_fx_primary_{e}.csv'))]) for e in('doc','3R')}; print(sd)
SP=J('res_spread'); GP=J('res_gap')['gap']; DT=J('res_data'); CV=J('res_cov')
def swapt(): 
    o='| Test | Before all costs | After spread | After commission and slippage: **main result** | Plus 0.5 pip a night | 1 pip | 2 pips | Trades held overnight |\n|---|---|---|---|---|---|---|---|\n'
    for k,n in(('fx_primary doc','Forex, your targets'),('fx_primary 3R','Forex, all out at 3R')): d=FN[k]; o+=f"| {n} | {d['before_all']:+.2f}R | {d['after_spread']:+.2f}R | **{d['net']:+.2f}R** | {d['swap0.5']:+.2f}R | {d['swap1']:+.2f}R | {d['swap2']:+.2f}R | {d['night_share']:.0f}% |\n"
    o+='\n| Test | Before all costs | After spread | **Main result** | Plus $0.25 a night | $0.50 | $1.00 | Trades held overnight |\n|---|---|---|---|---|---|---|---|\n'
    for k,n in(('gold doc','Gold, your targets'),('gold 3R','Gold, all out at 3R')): d=FN[k]; o+=f"| {n} | {d['before_all']:+.2f}R | {d['after_spread']:+.2f}R | **{d['net']:+.2f}R** | {d['swap2.5']:+.2f}R | {d['swap5']:+.2f}R | {d['swap10']:+.2f}R | {d['night_share']:.0f}% |\n"
    return o
def spt():
    o='| | Buffer | Short orders | Refused at placement, only because of the spread | Shorts stopped | Stopped while the chart (bid) stayed below the stop | Bid never got there in the next 24 h |\n|---|---|---|---|---|---|---|\n'
    for n,v in SP.items():
        for r in v:
            if r['d']==-1: o+=f"| {'Forex' if n=='fx' else 'Gold'} | {r['buf']:g} pips | {r['signals']} | {r['invalid_spread']} | {r['stopped']} | {r['spread_only']} ({100*r['spread_only']/r['stopped']:.0f}%) | {r['never24']} |\n"
    return o
g=GP
w('5_RESULTS_AND_RECOMMENDATION.md',f"""# Results on real prices

**The rules, as written down and tested, lost money.** On Forex the average trade lost 0.39R with your targets and 0.26R when everything was closed at 3R. Entries reached +3R as often as random entries did. The result does **not** justify building the EA.

R is the amount risked on one trade. "95% range" is where the true average plausibly lies. It treats each week as one block, because trades in the same week move together. All numbers come from the snapshot `research/results/`. They were opened only after the trade-by-trade check and the first table check had passed. The remaining columns were checked afterwards; no trade or result changed (`12_RECONCILIATION_REPORT.md`).

## 1. The main test, fixed in advance

Your entry rule (block first, else imbalance), 1-pip buffer, 15-minute setups, 1-minute entries. The data was never used before: 8 new pairs in 2023–2025 and all 11 pairs in 2026.

| Question fixed before the run | Your targets | All out at 3R |
|---|---|---|
| Trades | 400 | 823 |
| Average per trade | **−0.39R** (−0.58 to −0.19) | **−0.26R** (−0.36 to −0.14) |
| Reached +3R | 22.0% | 22.1% |
| Random entries, same pair, direction, risk and hour | 22.3% | 22.1% |
| Difference from random | −0.3 points (−4.5 to +4.1) | 0.0 points (−2.7 to +2.9) |

The plan allowed another research cycle only if the average was above zero, or +3R came clearly more often than at random. **Neither happened.** Both ranges for the average lie fully below zero.

## 2. How many setups there were

Forex main test: 6,956 confirmed setups (4,884 from leg 1, 2,072 from leg 2). They gave 1,588 entry signals.

| | Your targets | All out at 3R |
|---|---|---|
| Signals | 1,588 | 1,588 |
| No untouched level between 10R and 20R | −801 | not needed |
| Second signal of the same setup | −162 | −340 |
| Zone already broken | −9 | −9 |
| **Orders** | **616** | **1,239** |
| Not filled within 24 hours | −198 | −377 |
| Another trade open on that pair | −18 | −38 |
| No prices in the next 24 hours | 0 | −1 |
| **Trades** | **400** | **823** |

A further 2,103 possible setups were refused because the pullback took 75% or more of leg 1 and leg 2 did not qualify.

## 3. Two target rules, by data set, direction, pair and year

### Your targets: half at 3R, the rest at a level between 10R and 20R
{T['setsdoc']}

{T['dirdoc']}

{T['pairdoc']}

{T['yeardoc']}

### Every signal, all out at 3R
{T['sets3R']}

{T['dir3R']}

{T['pair3R']}

{T['year3R']}

- Every year lost under both rules.
- With your targets GBPUSD and USDJPY were above zero, with 15 and 14 trades. Their ranges run from about −1R to +2R, so this says nothing. At 3R both lost.
- The older data was already used in the earlier study. It is shown for comparison and proves nothing new.

## 4. Entry modes: is preferring the block a benefit?

{T['modesdoc']}

{T['modes3R']}

**No benefit was found.** On the 218 setups where both entries were filled, the block averaged −0.32R and the end of the imbalance −0.16R. The block was worse by 0.02 to 0.32R. This is not a reason to change your rule: every mode lost.

## 5. Stop buffers and stop sizes

{T['bufdoc']}

{T['buf3R']}

- At 3R, larger buffers lost less. The reason fits the costs: a wider stop makes the fixed costs smaller in R. No buffer brought the average to zero, so **no size is recommended from these results**.
- With your targets there is no clear order between the sizes.
- Stop sizes in the main test: half were under 9.7 pips, 95% under 31 pips, the largest 177 pips. 62% were wider than the old 8-pip limit. Nothing was refused for being wide.

## 6. Groups inside the main test

These groups were listed before the run. They describe; they do not select.

{T['optdoc']}

{T['share25doc']}

{T['brkdoc']}

{T['opt3R']}

{T['share253R']}

{T['brk3R']}

- One group is above zero with your targets: leg 2 entries under conditions 1 + 3, +0.23R. It has 28 trades and a range from −0.63 to +1.34R. The same setups lost at 3R (66 trades, −0.08R). With this many groups, one such number is expected by chance.
- Asking for a 25% break instead of 15% did not help.
- No countertrend scalp was traded in the main test, so that rule has **no** market evidence.

## 7. Timeframes

{T['tfdoc']}

{T['tf3R']}

- No pair of timeframes has a range above zero. 30/1 and 30/5 are closest to zero.
- 4h setups with the daily filter: 28 trades at most. Too few to judge.
- 4h setups with the 4h filter: none pass. That filter cannot judge its own timeframe.

## 8. Gold

One gold pip = $0.10 (to confirm). Exness prices, 2024–2026, 625 setups and 134 signals. Kept apart from Forex.

{T['golddoc']}

{T['gold3R']}

{T['goldmdoc']}

{T['goldm3R']}

**Inconclusive.** The plan called fewer than 100 trades inconclusive; gold has 34 and 73. At 3R the average is +0.04 to +0.10R, but the range runs from about −0.4 to +0.6R and +3R came as often as at random (25–26% against 25%). It is no evidence of an advantage, and none against one.

**Precision.** This feed quotes to $0.001 (point and tick). The median spread at the fills was 1.1 to 1.8 pips by session window, so a 1-pip buffer is about as large as the spread. The stop itself is about 60 to 80 pips from the entry, which is why the buffer changes little. See chart R14.

## 9. Execution realism

{swapt()}
- **Costs are not the only problem.** With your targets the average is already −0.16R before any cost.
- **Financing was not in the test.** No past swap table was available. The columns charge every night against the trade, three nights on Wednesday, and never credit it. The amounts are my assumptions, not broker rates. They show direction and size only.
- **Higher costs** (+0.3 pip spread, 1.0 pip stop slippage): −0.52R and −0.38R, see section 3.
- **Slippage** is assumed: 0.2 pip on Forex stops, 0.5 pip on gold stops. Minute prices cannot show real slippage.
- **Weekend jumps** passed the stop by far in three trades of the 3R test: 13.6, 17.9 and 45.2 pips. They cost −1.7R, −2.9R and −5.9R instead of about −1R (USDCAD twice, AUDUSD once). Whether to hold over a weekend is not in your rules.
- **Limit orders** count as filled when the price is touched. A real broker may fill fewer.

### What the spread does to shorts

Read with MT5 rules: stop placed from the bid chart, triggered by ask. The buffer was never changed.

{spt()}
- **No short was refused at placement only because of the spread.**
- On Forex about four in ten short stops were triggered while the bid chart was still below the stop in that minute. Nearly always the bid followed within a day: with a 1-pip buffer only 9 of 141 cases never did.
- So the spread mostly brings the stop forward. It rarely decides whether the trade is stopped at all.

### Data gaps

All 11 Forex pairs miss the same weeks. The longest gap is 1 May to 9 August 2026. Exact times per pair are in `research/results/res_cov.json`.

| | Trades | Held across a gap | Setup within 14 days after a gap | Average without both |
|---|---|---|---|---|
| Your targets | 400 | {g['doc']['held']} | {g['doc']['warm']} | {g['doc']['clean']['exp']:+.2f}R ({g['doc']['clean']['lo']:+.2f} to {g['doc']['clean']['hi']:+.2f}), {g['doc']['clean']['n']:.0f} trades |
| All out at 3R | 823 | {g['3R']['held']} | {g['3R']['warm']} | {g['3R']['clean']['exp']:+.2f}R ({g['3R']['clean']['lo']:+.2f} to {g['3R']['clean']['hi']:+.2f}), {g['3R']['clean']['n']:.0f} trades |

| Pair | Trades (targets / 3R) | Held across a gap | Within 14 days after one | 2026 trades before 1 May / after 9 August, 3R |
|---|---|---|---|---|
"""+'\n'.join(f"| {k} | {a['trades']} / {b['trades']} | {a['held']} / {b['held']} | {a['warm']} / {b['warm']} | {b['t26a']:.0f} / {b['t26b']:.0f} |" for (k,a),b in zip(g['doc']['bysym'].items(),g['3R']['bysym'].values()))+f"""

The gaps do not explain the loss. Gold has no such gap.

## 10. How sure is this?

| Question | Answer |
|---|---|
| Could the loss be bad luck? | Unlikely for the rules as coded. Both main ranges lie below zero, every year lost, and two separate parts of the data agree |
| Is there a small hidden advantage? | None seen. The +3R rate equals random to within about ±3 points |
| Are the 11 pairs independent? | No. They share currencies and dates, so the real evidence is thinner than 823 trades sounds |
| What does it prove about **your own** trading? | Nothing directly. It tests the written rules with my numbers for "significant", "plenty" and "narrow" |
| Comparison with the earlier study | That study also ended with NO-GO. Its rules differed, so the averages cannot be compared one for one |

## 11. Recommendation

**Do not start the MT5 EA, and do not run another cycle of the same kind.** Changing numbers until this data looks good would only fit the past.

If you want to go on, the useful next evidence is your own: a list of trades you really took, with entry, stop and exit, including the losses. Comparing them with the coded rules would show whether something in your judgement is missing from the written rules. That is your choice, not a step I have started.

## 12. Added later: trades in front of equal lows

You corrected the rules after these results were known: no entry against untouched equal lows (highs). The tested code did not have this rule. So I counted how many simulated trades broke it. This is a **look back, not a new test**: the data is already used, and "within 1R" is my number.

| Test | Trades | Untouched equal lows (highs) within 1R beyond the stop | Their average | All other trades | Their average |
|---|---|---|---|---|---|
| Forex, your targets | 400 | 99 | -0.27R (-0.61 to +0.13) | 301 | -0.44R (-0.64 to -0.21) |
| Forex, out at 3R | 823 | 232 | -0.23R (-0.43 to -0.01) | 591 | -0.27R (-0.41 to -0.11) |
| Gold, your targets | 34 | 7 | -0.74R (-1.03 to -0.02) | 27 | -0.04R (-0.75 to +0.89) |
| Gold, out at 3R | 73 | 13 | -0.10R (-1.02 to +0.98) | 60 | +0.14R (-0.33 to +0.64) |

- About one Forex trade in four would have been refused.
- **The remaining trades still lost.** At 2R, 3R and 10R beyond the stop the Forex picture is the same.
- The refused Forex trades did not do worse than the others. Gold has too few trades to say.
- Refusing a trade can free the pair for a later one. That is not included.
- Not covered: session opens and daily levels as a reason to refuse, and session opens as targets.
""")
R=S.R
def data():
    o='| Window | Median spread by pair, pips | 95% point of the spread by pair | Median 15-minute range by pair, pips | Gold: spread / 95% / range |\n|---|---|---|---|---|\n'
    for x in S.W:
        v=[DT[p]['win'][x] for p in DT if p!='XAUUSD']; a=DT['XAUUSD']['win'][x]; r=lambda k:f"{min(i[k] for i in v):.1f} to {max(i[k] for i in v):.1f}"; o+=f"| {x} | {r('spread')} | {r('s95')} | {r('r15')} | {a['spread']:.1f} / {a['s95']:.1f} / {a['r15']:.1f} |\n"
    return o
cr=lambda k,a,b:S.cross(R['fx'],'3R',k,a,b)
def dirs(o,x): return S.T(['Window at fill','Long trades','Long average','Short trades','Short average','2023–2025 average (new pairs)','2026 average'],[[w_,a['n'],S.s(a.get('exp'))+'R',b['n'],S.s(b.get('exp'))+'R',S.s(c.get('exp'))+'R',S.s(d.get('exp'))+'R'] for w_,a,b,c,d in zip(S.W,o[x]['dir']['1'],o[x]['dir']['-1'],o[x]['sets']['new'],o[x]['sets']['time'])])
ob=J('res_ses')
fix=lambda s:s.replace('.0 |',' |').replace('| –% ','| – ').replace('| –R ','| – ').replace('| – to – ','| – ')
w('10_SESSIONS_AND_TIMING.md',fix(f"""# Sessions and timing

Part A shows when setups form, confirm, signal and fill. It contains no profit figure. Part B holds performance. **No session filter was added to your strategy, and none is recommended.**

## Windows used

| Session | Local hours | Clock |
|---|---|---|
| Asia | 09:00–18:00 | Tokyo |
| London | 08:00–17:00 | London |
| New York | 08:00–17:00 | New York |

Start included, end excluded, weekdays only. Each keeps its own daylight saving time. These are usual hours, **not your confirmed trading windows**. Every moment falls in exactly one row of the tables. London and New York normally overlap for four hours, and for five in the weeks when only one of them has changed its clock.

The source's own Asia session is 00:00–09:00 Tokyo, which is 15:00–24:00 UTC. That looks like a typing error. It was left unchanged and is a question for you.

**Broker time.** The study starts its day at 00:00 UTC. With a day starting at 17:00 New York, the previous-day high or low differs by more than half a pip on 29 to 53% of days, depending on the pair (gold 38%). Your broker's midnight therefore changes setups.

# Part A: timing, without profit figures

## Forex, all signals (823 trades)
{S.A(R['fx'],'3R')}
## Forex, only signals with your targets (400 trades)
{S.A(R['fx'],'doc')}
Notes: "Opened beyond the stop" and "price beyond the stop" are upper limits for slippage. Minute prices cannot show the real fill. Orders are counted by the time they were placed, trades by the time they were filled. "Largest gap" of 45.2 pips is one trade held over a weekend. A stop does not limit the loss when price jumps over it.

## Hour of the fill, Forex, all signals
{S.hours(R['fx'],'3R')}
## From one session to the next, Forex, all signals
Each number is a count of trades.

{cr('origin>confirm','Zone began','Confirmed')}
{cr('confirm>signal','Confirmed','Signal')}
{cr('signal>fill','Signal','Filled')}
- Only 23 of 823 trades begin, confirm, signal and fill in one window. **Almost every trade crosses sessions.** An EA with a session rule must therefore say which of the four moments the rule applies to.
- Fills are most frequent in the Asia-only window (274) and the London–New York overlap (221). The Asia-only window is also the longest.
- Quick stops are most frequent in the London–New York overlap: 41% of its trades were stopped within 30 minutes, against 16 to 26% elsewhere.

## Market conditions, 2023–2026
{data()}
"Outside all" holds the hour around the daily rollover, where spreads jump.

## Gold, all signals (73 trades)
{S.A(R['gold'],'3R')}
With your targets gold has 34 trades. Those rows are in `research/results/res_ses.json`; they are too few to read.

# Part B: performance by session

With six windows, two directions and two target rules, some rows will look good by chance. The plan asked for three things before calling a window different: a 99.2% range that excludes the other windows' average, the same sign in both data sets, and enough trades.

## Forex, all signals, out at 3R
{S.perf(R['fx'],'3R')}
{dirs(R['fx'],'3R')}
## Forex, your targets
{S.perf(R['fx'],'doc')}
{dirs(R['fx'],'doc')}
- **No window passes.** London only is slightly above zero at 3R (+0.08R), but its range runs from −0.27 to +0.44R. It was +0.20R in 2023–2025 and −0.17R in 2026, and with your targets it lost.
- The row with one window from start to fill has 23 trades. Too few.
- The London–New York overlap lost under both rules.

## Gold, all signals, out at 3R
{S.perf(R['gold'],'3R')}
No window has more than 25 trades. Nothing can be concluded.
"""))
