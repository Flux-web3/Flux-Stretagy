"""One verdict for each documented scenario in docs/TEST_PLAN.md. Every scenario is listed; nothing is hidden."""
import re
SRC='/home/user/Flux-Stretagy/docs/TEST_PLAN.md'
D={}
for l in open(SRC):
    m=re.match(r'\s*-\s+([ABDFHLMPST]-\d+):\s*(.*)',l)
    if m: D.setdefault(m[1],m[2].strip())
V={}
def s(ids,st,ev):
    for part in ids.split():
        if '..' in part:
            a,b=part.split('..'); p=a[0]
            for n in range(int(a[2:]),int(b)+1): V[f'{p}-{n:02d}']=(st,ev)
        else: V[part]=(st,ev)
# default for whole families first, then the specific verdicts
s('S-01..19','CODE','Structure code is unchanged except that setups now ignore wick breaks')
s('D-01..44','CODE','Setup code'); s('B-01..32','CODE','Breaker blocks never affect an entry. Code unchanged')
s('L-01..22','CODE','Liquidity code'); s('M-01..32','CONTEXT','Mitigation source blocks never affect an entry. Code unchanged, not run')
s('A-01..17','PLATFORM','Drawing, settings or TradingView limits. Needs TradingView'); s('T-01..58','CODE','Read in source')
s('H-01..16','CONTEXT','Higher-timeframe labels. They never affect an entry unless a level is promoted'); s('F-01..17','CONTEXT','Higher-timeframe gap boxes. They never affect an entry')
s('P-01..84','CONTEXT','Projected lower-timeframe gap boxes. They never affect an entry (P-49). Repo Python tests cover the model only'); s('P-85..128','CODE','Read in source')
s('S-02 S-03 S-04','RUN','wickonly, closejust and their shorts'); s('S-05','RUN','st_choch, on the source'); s('S-13 S-15','RUN','st_two, on the source')
s('S-19','PLATFORM','Needs the TradingView compiler')
s('D-01 D-02','RUN','long, ok and shorts'); s('D-03 D-27 D-29','RUN','downA: leg 1 only stays below the old high; long: break in leg 2. A leg-1-only break was not run separately'); V['D-03']=V['D-27']=V['D-29']=('PART','Break in leg 1 alone was not isolated in a run')
s('D-04 D-28 D-40','RUN','ok, long and shorts'); s('D-05','CHANGED','Close beyond the last high (low) before the grab also counts: downA, optB2 and shorts')
s('D-06 D-08','PART','Read in source. The window is the same function for all legs'); s('D-07','RUN','ok: the setup appears only after the fourth pivot')
s('D-09','CHANGED','Same measure, now with a 75% limit: r74, r76, b83'); s('D-10','CODE','The 50% line is a drawing. It is not a rule')
s('D-13 D-36','RUN','fvgonly, noblock, optB2'); s('D-14 D-15','CHANGED','As a drawing: unchanged. As an entry zone the first-return rule applies: pregap'); s('D-21','OPEN','Marked "pending" in the document. Not built')
s('D-23','CHANGED','A change of character counts when it closes beyond the last high before the grab: downA, downB, wickfirst, n_nobos'); s('D-24','CHANGED','Same addition as D-23')
s('D-25 D-26','RUN','p2low and short'); s('D-30 D-31','CHANGED','Leg 1 without an imbalance, plus one more of your conditions: b72, b83, optB2, optB2disp, b12, b77; refused: b69'); s('D-32','CHANGED','If leg 1 broke the old high, leg 2 is used only after a pullback over 70%: optB2bos1 (refused), b12 (used) and shorts')
s('D-33','RUN','optB2weak, bflat and shorts'); s('D-34','RUN','ok (leg 1), optB2 (leg 2) and shorts'); s('D-35','RUN','ok with A off; optB2 with B off'); s('D-39','PART','bflat, optB2weak'); s('D-42 D-43 D-44','RUN','Setup number is the same in zone, scan and plan messages')
s('B-01 B-02 B-03 B-04 B-05','RUN','brk_cont, on the source'); s('B-06','RUN','brk_fail, on the source'); s('B-17 B-18','RUN','brk_exp2, brk_expR, on the source'); s('B-19 B-20','RUN','brk_inv, on the source')
s('L-01 L-21','RUN','n_context with a promoted level; long (previous day low); ok (swing low). Week, month and 52-week levels share the code and were not run one by one'); s('L-05','CHANGED','A real break now also counts: closebreak, three, retestlow, little, two and shorts'); s('L-06 L-07','RUN','sw_valid, on the source'); s('L-08','PART','sw_valid: mitigated. Expiry not run. In setups a deeper low no longer ends the grab: deeper')
s('L-12 L-22','RUN','n_context'); s('L-16 L-17 L-18','RUN','n_context with custom levels, right and wrong side'); s('L-17','PART','Custom level: run. Custom Open: the source contradicts the document. Open question'); s('L-13 L-15','PART','Equal low printed in long; no setup came from it')
s('M-23 M-24 M-25','PART','The first valid return and invalidation were run: ok, n_inv, optB2')
s('T-05','PART','Equal or higher timeframe is refused: long'); s('T-07','CHANGED','Also starts on an imbalance, and stops when the stop level trades: ok, noblock, breach, n_stopbreach and shorts'); s('T-08','CHANGED','The low may also be taken by a real break, and leg 2 must close clearly beyond leg 1: ltfnosweep, ltfnomom, ltfwick, ltfsmall and shorts')
s('T-09 T-10 T-25 T-26','CHANGED','Entry now comes from the zone (block edge, imbalance end or narrow midpoint), not from a 1-minute gap: modes A to E'); s('T-36 T-37 T-38 T-39 T-40','CHANGED','The 1-minute gap no longer sets the entry price')
s('T-11','RUN','Timeout reported (first rule version)'); V['T-11']=('PART','Timeout seen in an earlier run with the limit lowered. Now also reported in a message'); s('T-12','RUN','repeat, samehost, n_dup'); s('T-24','RUN','ltfnosweep and short'); s('T-28','CHANGED','Close only: ltfwick and short'); s('T-29 T-32','RUN','Messages of all runs'); s('T-30','RUN','afterpivot, samehost'); s('T-31','PART','samehost')
s('T-22 T-23 T-33 T-34 T-35','CODE','Read in source; unchanged order'); s('T-55 T-56 T-57','CODE','Repo Python tests cover the model')
s('T-13','PLATFORM','TradingView data limits'); s('T-01 T-04 T-49','PLATFORM','Settings screen'); s('T-14 T-15 T-16 T-17 T-18 T-19 T-20 T-21 T-46 T-47 T-50 T-51 T-52','CONTEXT','Higher-timeframe or projection boxes')
s('P-85..86','PART','htf_up and htf_down: strong trend found'); s('P-87','RUN','htf_up'); s('P-88 P-104','RUN','long, ok: neutral trend'); s('P-89 P-90 P-91','RUN','htf_down; the three missing parts were not separated'); V['P-90']=V['P-91']=('PART','htf_down has none of the three parts; not isolated'); s('P-92','PART','Correct order: scalp. Wrong order: repo Python test only')
s('P-93','RUN','scalp and short'); s('P-94','RUN','4-hour chart with a 4-hour filter is refused'); s('P-95','RUN','htf_down with the filter off'); s('P-96 P-97','RUN','n_nosweep, n_nomom, optB'); s('P-102 P-103','RUN','scalp with permission off'); V['P-103']=('PART','Bullish side only')
s('P-107 P-108 P-111','CHANGED','If the 1-minute stop is on the wrong side of the entry, the zone stop is used: scalp, scalp_S'); s('P-109','RUN','Pip sizes in real USDJPY, EURUSD and gold data'); s('P-110','RUN','Buffer tests, long and short'); s('P-112 P-120','RUN','3R in every plan'); s('P-113','RUN','scalp, ok, n_notarget'); s('P-115 P-116 P-124 P-125','RUN','n_wide, midpoint in a wide gap: signal without a plan')
s('P-118 P-119','CHANGED','No hidden maximum stop: your answer 3. Large stops are reported'); s('P-121 P-122','RUN','n_wide, n_notarget, optAleg2'); s('P-123','RUN','scalp'); s('P-127','CODE','Read in source'); s('P-126','PLATFORM','Drawing')
s('D-03 D-06 D-08 D-27 D-29','CHANGED','This case can no longer decide a setup: leg 2 must itself close clearly beyond leg 1 (share149, share151, wickonly, bflat)')
NAME={'RUN':'Confirmed by a run','CHANGED':'Changed by your answers, then run','PART':'Partly run','CODE':'Read in source only','CONTEXT':'Never affects an entry; not run','PLATFORM':'Needs TradingView','OPEN':'Not built'}
FAM={'S':'Structure','D':'Two-leg setups','B':'Breaker blocks','L':'Liquidity','M':'Mitigation source blocks','T':'Timeframes and entry scan','P':'Projection, trend filter, order plan','H':'Higher-timeframe structure','F':'Higher-timeframe gaps','A':'Drawings and limits'}
if __name__=='__main__':
    from collections import Counter
    print(len(D),'missing verdict',[k for k in D if k not in V],'extra',[k for k in V if k not in D]); print(Counter(V[k][0] for k in D if k in V))
