import os,re,glob,sys
sys.path.insert(0,'.'); import rules,register as G
A='../atlas3/'; F={os.path.basename(p).split('_')[0]:os.path.basename(p) for p in sorted(glob.glob(A+'charts/*.png'))}
L=lambda c:f'[{c}](charts/{F[c]})' if c in F else c
def lk(t): return re.sub(r'\b(R\d\d[AB]?|0[1-9][A-F]?|1[0-5][A-F])\b',lambda m:L(m[1]),t)
T={k:re.search(r"fig\('%s',f?(['\"])(.*?)\1,"%k,open('../work2/'+f).read()) for k in F for f in()}
w=lambda n,s:open(A+n,'w').write(s.rstrip()+'\n')
def block(r):
    i,n,ru,lo,sh,yo,ok,no,ch,te,st=r; p,_,q=te.partition(' / ')
    return f'''### {i} · {n}

| | |
|---|---|
| **Rule** | {ru} |
| **Long** | {lo} |
| **Short** | {sh} |
| **Where it comes from** | {yo} |
| **Valid example** | {ok} |
| **Refused example** | {no} |
| **Charts** | {lk(ch)} |
| **Tests that must pass** | {p} |
| **Tests that must refuse** | {q or '–'} |
| **Status** | {st} |
'''
S=[r for r in rules.R if r[0][0]=='S'];E=[r for r in rules.R if r[0][0]=='E'];O=[r for r in rules.R if r[0][0]=='O']
w('1_STRATEGY_SPECIFICATION.md','''# Strategy specification

This is the strategy as you described it. Every rule has the same ten lines. The canonical Pine Script has **not** been changed; the rules run in a separate research copy. The decision not to build an EA stands.

**The strategy in seven steps (long; a short is the mirror)**

1. Price takes an important old low: a wick, one significant close below, or several closes below.
2. Leg 1 goes up. A higher low forms. Leg 2 goes up.
3. Leg 2 closes clearly above leg 1, and one of the legs closes above the last high of the down-move.
4. The entry zone comes from leg 1, or from leg 2 when leg 1 has no imbalance and, in addition, the pullback was over 70% of leg 1 or only leg 2 broke the old high.
5. Price comes back to the zone for the first time.
6. The entry timeframe shows the same story in small.
7. Entry at the block edge or the end of the imbalance. Stop behind the structure plus a small buffer.

Test names refer to `research/tests.py` and `research/acheck.py`. Every test also runs as a mirrored short, except the older ones in `acheck.py`.

## Part 1: the setup

'''+'\n'.join(map(block,S))+'\n## Part 2: the entry\n\n'+'\n'.join(map(block,E))+'\n## Part 3: the order\n\n'+'\n'.join(map(block,O))+'''
## Not part of the strategy

- **Breaker blocks** (08A, 08B) and mitigation source blocks are drawn for context. They never create, cancel or price an entry. Their life is separate from the entry zone's life.
- **Not defined yet:** order type, how long an order waits, how much to close at 3R, break-even, trailing, position size. The study uses stated assumptions for these; they are not rules.
'''.replace('08A',L('08A')).replace('08B',L('08B')))
src={'E6':'1945–1949, 1135–1138','S1':'1166–1172, 1254–1259','S2':'2514–2558','S3':'2664–2773; 1836–1849','S4':'3392–3421','S5':'989–992','S6':'3467–3483','S7':'794–815','S8':'3505','S9':'none','S10':'3507','S11':'3485–3500, 3790–3795','S12':'3511–3526','E1':'3558–3570, 1612–1623','E2':'3560–3575, 3762–3833','E3':'1900–1931','E4':'none','E5':'1836–1896','O1':'1632–1633, 1919–1922','O2':'1919–1922','O3':'1923–1933','O4':'1934–1960','O5':'1919–1922, 1950–1953','O6':'1623, 1964','O7':'none'}
dif={'E6':'**Missing.** Equal lows are context only; session opens can never be a target','S1':'Same','S2':'Same','S3':'Wick only; a deeper low cancelled it','S4':'Same','S5':'Any break, wick included','S6':'Break of structure only, wick included','S7':'Same','S8':'Same','S9':'No limit','S10':'Refused if leg 1 had any strong candle','S11':'Same','S12':'Same','E1':'The candle next to the block already counted as a return, so almost every block died; the scan never started','E2':'Same','E3':'Upper edge of a 1-minute gap, or the block edge','E4':'Did not exist','E5':'Wick grab only; any close beyond','O1':'No buffer; plan still issued after the level broke','O2':'Only for scalps','O3':'Refused over 8 pips or 1 × ATR','O4':'Session opens are never used as a target','O5':'Second 1-minute low only, often on the wrong side','O6':'Same','O7':'Same'}
w('2_COVERAGE_MATRIX.md','''# Rule-to-chart coverage

"Canonical lines" are the places in `pine/liquidity_structure_engine.pine` that a change would touch. Tests before the slash must pass; tests after it must refuse.

| Rule | Canonical lines | Canonical code today | Charts | Tests | Status |
|---|---|---|---|---|---|
'''+'\n'.join(f'| **{r[0]}** {r[1]} | {src[r[0]]} | {dif[r[0]]} | {lk(r[8])} | {r[9]} | {r[10].split(".")[0]} |' for r in rules.R)+'''

## The images you asked for

| You asked for | Chart |
|---|---|
'''+'\n'.join(f'| {a} | {lk(b)} |' for a,b in [('Wick liquidity grab','R01 A'),('Two-leg break that fails, wick only','R02'),('Break that qualifies by close','R03'),('Zone used up before confirmation','R04'),('Later confirmation cannot bring it back','R05'),('Order block entry','R06'),('End of the imbalance','R07'),('Midpoint of a narrow imbalance','R08'),('Strong block inside the imbalance','R09'),('Preferred entry against the beginning','R10'),('Long stop with buffer','R11'),('Short stop with buffer','R12'),('Forex buffer sizes','R13'),('Gold buffer sizes','R14'),('Full long and short life','R15A R15B'),('Leg 2 entry, your three conditions','R16'),('75% pullback','R17')]))
def q(rows): return '\n'.join(f'| {i+1} | {a} | {lk(b)} | {lk(c)} |' for i,(a,b,c) in enumerate(rows))
w('3_OPEN_QUESTIONS.md','''# Open questions

Nothing here was decided for you. The middle column is what the tests used so they could run.

## Numbers you described in words

| # | Question | Used in the tests | Chart |
|---|---|---|---|
'''+q([('How big is a "significant" candle through the low?','Body at least 1 × ATR(14) and 65% of the candle. This is the source\'s own strong-candle test','R01'),('How many closes are "plenty"?','3 in a row','R01'),('Clear break of leg 1: 15% or 25%?','15%. The 25% group is shown beside it','R03'),('How narrow is a "narrow" imbalance?','Up to half of ATR(14)','R08'),('What makes a block "strong"?','A displacement candle within three candles','R09'),('How far is "too far" for extra legs?','No limit. Only the 300-candle life','15E'),('How long after the low is taken may leg 1 start?','500 candles, from the source','R01')])+'''

## Readings to confirm

| # | Question | Used in the tests | Chart |
|---|---|---|---|
'''+q([('Same case, but the pullback reaches 75%: leg 1 is finished and leg 2 is not allowed. No entry at all?','Yes, no entry','R17'),('One small close below the low, and the next candle closes back above: a grab or only a little break?','Not a grab. The level is spent','R01'),('Closes below, one back above, closes below again: does the count go on?','No. The count ends','R01'),('A small break, then a clean retest from below and a reversal?','Not enough without a wick, a significant close or 3 closes','R01'),('Does a very small imbalance in leg 1 still count as an imbalance?','Yes, any size','R16'),('Entry from leg 1 when only a small internal break happened and the old high was never broken?','Allowed, as in the source documents','05A'),('Does a wick count for the 70% and 75% pullback?','Yes. Measured from high to low','R17'),('Does the 75% rule also apply on the entry timeframe?','No','R17'),('Enter at the edge of the block, or deeper inside?','Edge. Your gold trade entered about 40% inside','15F R06'),('"The relevant low" for the stop: the far edge of the zone?','Yes. All four of your position tools fit that','R11 15F'),('One gold pip = $0.10?','Yes. 10 pips = $1, as in your gold trade','R14'),('Countertrend scalp: zone stop when the 1-minute stop is on the wrong side?','Yes','10D'),('A close exactly on the level','Not a break','R02'),('4h setups need a daily trend filter, because the 4h filter cannot judge a 4h chart','Daily filter, results reported apart','01C'),('May one taken low start several setups?','Yes, as in the source','13C'),('A setup with an imbalance but no block','Allowed','R07'),('How near may untouched equal lows lie below a long before the trade is refused?','Not in the tests. Suggestion: refuse when they lie within one risk (1R) below the stop','R15A'),('How equal must equal lows be?','Within 0.10 × ATR(14), as in the source','02B'),('Do session opens and daily lows also forbid an entry, or only equal lows? Some daily low lies below almost every long','Not in the tests','02B'),('May equal highs nearer than 10R be the final target?','No. Only 10R to 20R','02B'),('May taking equal lows, or a session level, start a setup by itself?','No','02B')])+'''

## Sessions and time

| # | Question | Used in the tests |
|---|---|---|
| 1 | Which hours do you really trade? | None are blocked. The usual session hours are used only to group results |
| 2 | The source's Asia session is 00:00 to 09:00 **Tokyo** time, which is 15:00 to 24:00 UTC. That looks like UTC hours typed in with a Tokyo clock. Which did you mean? | The source value inside the code; 09:00 to 18:00 Tokyo in the session study |
| 3 | When does a trading day start: 00:00 UTC, 17:00 New York, or your broker's midnight? | 00:00 UTC |

## Still undefined

Order type, order lifetime, partial size at 3R, break-even, trailing, position size, and what to do when two pairs signal together.

## Conflicts inside the old documents

- **Same candle expires and breaks a block:** the code says expired, your recorded decision says invalidated. No effect on entries.
- **Custom "Open" level as a trigger:** a test accepts it, the text forbids it. Left as it is.
- **Breaker blocks** have one ending ("failed retest") that is not in the documents. Context only.
- **A custom "High" typed in below the current price** is read as broken at once. Only possible with manual levels, which are off by default.
''')
o=['# Register of the documented scenarios','',f'You asked me to check all documented scenarios. `docs/TEST_PLAN.md` holds **{len(G.D)}**. Each has one verdict. "Read in source only" means exactly that: it was not run.','','| Verdict | Count |','|---|---|']
from collections import Counter
C=Counter(G.V[k][0] for k in G.D); o+=[f'| {G.NAME[k]} | {C[k]} |' for k in G.NAME]+['','"The source" in the evidence column means the run used the unmodified code, in a part the research copy does not change. Other runs used the final research copy.']
for f,n in G.FAM.items():
    ks=[k for k in G.D if k[0]==f]; o+=['',f'## {n} ({f})','','| ID | Documented scenario | Verdict | Evidence |','|---|---|---|---|']
    for k in ks:
        t=G.D[k].replace('|','/').replace('**',''); t=t if len(t)<=170 else t[:t.rfind(' ',0,165)]+' …'; o.append(f'| {k} | {t} | {G.NAME[G.V[k][0]]} | {G.V[k][1]} |')
w('6_SCENARIO_REGISTER.md','\n'.join(o))
print({k:v for k,v in C.items()})
