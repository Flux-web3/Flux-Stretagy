import json
g={r['cfg']:r for r in json.load(open('out/grid_15_1.json'))}; G5={r['cfg']:r for r in json.load(open('out/grid_gold5.json'))}
def a(*c,s=None): return (s or g)[repr(c)]['all']
n=lambda v:f'{v:+.2f}R'.replace('-','−'); rg=lambda x:f"{n(x['lo'])} to {n(x['hi'])}"
def row(l,x): return f"| {l} | {int(x['orders'])} | {x['fillrate']:.0f}% | {int(x['n'])} | {x['stopped']:.0f}% | {x['t1']:.0f}% / {x['t2']:.0f}% | {n(x['gross'])} | {n(x['net'])} | {rg(x)} | {x['pf']:.2f} | {x['dd']:.0f}R | {x['cost']:.2f}R |"
H='| Reading | Orders | Filled | Trades | Ended at the stop | First / last target reached | Average before costs | Average after costs | 95% range | Profit factor | Worst drop | Costs per trade |\n|---|---|---|---|---|---|---|---|---|---|---|---|'
T0=('T0',);R3=('R3',);t=lambda s,m,k='T1':(k,s,m,'store')
TG='\n'.join([H,row('**Used in the test:** half at 3R, half at nearest level 10–20R',a(T0,None,False)),row('Same, but no level is forgotten',a(('T0F',),None,False)),row('**Comparison in the test:** all at 3R',a(R3,None,False))]+[row(f'All at nearest level of any kind, at least {m}R away',a(t('ALL',float(m)),None,False)) for m in(0,1,3)]+[row(f'All at nearest equal highs/lows (both intact), at least {m}R away',a(t('EQC',float(m)),None,False)) for m in(1,3)]+[row('Half at nearest level of any kind (at least 1R), half at 10–20R',a(t('ALL',1.,'T2'),None,False)),row('Half at nearest equal highs/lows (at least 1R), half at 10–20R',a(t('EQC',1.,'T2'),None,False))])
S=[('EQC','Equal, both intact'),('EQ','Equal, as stored'),('SW','Swings'),('PD','Previous day'),('PWM','Previous week, month'),('HTF','4h, daily, weekly swings'),('SES','Session highs, lows'),('OPEN','Session opens'),('EQC+PD+SES+OPEN','The four you named together'),('ALL','All except opens')]
def ref(ex):
    o=['| Levels that refuse | '+' | '.join(f'{b:g}R' for b in(.25,.5,1.,1.5,2.))+' |','|---|---|---|---|---|---|']
    for s,l in S: o.append(f'| {l} | '+' | '.join(f"{int(x['n'])}: {n(x['net'])}"+('' if x['hi']<0 else ' °') for x in(a(ex,('st',s,b,'store'),False) for b in(.25,.5,1.,1.5,2.)))+' |')
    return '\n'.join(o)
def refd(ex):
    o=[H]
    for s,l in S[:4]+S[6:]: o.append(row(l,a(ex,('st',s,1.,'store'),False)))
    return '\n'.join(o)
tgr='\n'.join([H]+[row(f'{l}, nearer than {m}R',a(T0,('tg',s,float(m),'store'),False)) for s,l in(('EQC','Equal, both intact'),('ALL','Any level except opens')) for m in(1,2,3)])
gold='\n'.join([H]+[row(l,a(*c,s=G5)) for l,c in(('Half 3R, half 10–20R',(T0,None,False)),('All at 3R',(R3,None,False)),('All at nearest level, at least 3R',(t('ALL',3.),None,False)),('All at 3R, refuse equal (both intact) within 1R',(R3,('st','EQC',1.,'store'),False)),('All at 3R, refuse equal (as stored) within 1R',(R3,('st','EQ',1.,'store'),False)))])
import csv
D=list(csv.DictReader(open('tables/distance_bands.csv')))
def d(m,dr,c,k='pct_within_1R'): return next(x[k] for x in D if x['market']==m and x['direction']==dr and x['category']==c and x['memory'][0]=='a' and x['target_setup'][0]=='a')
CN=['equal, both intact','equal, as stored','swing 20/50','previous day','previous week/month','4h/daily/weekly swing','session high/low','session open']
P='Forex 15m/1m'; pc=lambda v:f'{float(v):.0f}%'
b1='| Category | Between entry and stop | Up to 0.25R | 0.5R | 1R | 1.5R | 2R | Long, 1R | Short, 1R |\n|---|---|---|---|---|---|---|---|---|\n'+'\n'.join(f'| {c.capitalize()} | '+' | '.join(pc(d(P,'both',c,k)) for k in('pct_between_entry_and_stop','pct_within_0.25R_beyond_stop','pct_within_0.5R','pct_within_1R','pct_within_1.5R','pct_within_2R'))+f" | {pc(d(P,'long',c))} | {pc(d(P,'short',c))} |" for c in CN)
MK=['Forex 15m/1m','Forex 30m/1m','Forex 30m/5m','Forex 1h/1m','Forex 1h/5m','Forex 4h/15m','Forex 4h/30m','Gold 15m/1m']
b2='| Market | Orders | '+' | '.join(c.capitalize() for c in CN)+' |\n|'+'---|'*(len(CN)+2)+'\n'+'\n'.join(f"| {m} | {d(m,'both',CN[0],'orders')} | "+' | '.join(pc(d(m,'both',c)) for c in CN)+' |' for m in MK)
b3='| Target setup | '+' | '.join(c.capitalize() for c in CN)+' |\n|'+'---|'*(len(CN)+1)+'\n'+'\n'.join(f"| {tc} | "+' | '.join(pc(next(x['pct_within_1R'] for x in D if x['market']==P and x['direction']=='both' and x['category']==c and x['memory'][0]=='a' and x['target_setup']==tc)) for c in CN)+' |' for tc in('all orders (3R test)','orders with a 10-20R target'))
TF='| Setup / entry | Half 3R, half 10–20R | All at 3R | All at nearest level, at least 3R |\n|---|---|---|---|\n'
for k,l in(('15_1','15m / 1m'),('30_1','30m / 1m'),('30_5','30m / 5m'),('60_1','1h / 1m'),('60_5','1h / 5m'),('240_15','4h / 15m'),('240_30','4h / 30m')):
    q={r['cfg']:r for r in json.load(open(f'out/grid_{k}.json'))}; TF+=f'| {l} | '+' | '.join(f"{int(x['n'])}: {n(x['net'])} ({rg(x)})" for x in(a(c,None,False,s=q) for c in(T0,R3,t('ALL',3.))))+' |\n'
C=dict(L1='charts/L1_the_refused_long_rebuilt_from_raw_prices.png',L2='charts/L2_the_same_situation_for_a_short.png',L3='charts/L3_three_cases_your_decision_must_cover.png',L4='charts/L4_how_close_is_the_nearest_untouched_level_behind_the_entry.png',L5='charts/L5_does_price_go_to_these_levels_more_often_than_elsewhere.png',L6='charts/L6_what_different_readings_would_have_done.png')
import re
src=open('doc_src_dec.md').read(),open('doc_src_inv.md').read()
for s,o in zip(src,('1_DECISIONS.md','2_INVESTIGATION.md')):
    s=re.sub(r'\{\{(.+?)\}\}',lambda m:str(eval(m[1])),s); s=re.sub(r'\[\[(L\d)\]\]',lambda m:f'[{m[1]}]({C[m[1]]})',s); s=re.sub(r'!!(L\d)',lambda m:f'![{m[1]}]({C[m[1]]})',s); open('doc/'+o,'w').write(s)
