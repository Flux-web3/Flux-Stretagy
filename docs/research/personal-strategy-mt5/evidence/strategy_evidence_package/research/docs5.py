"""Tables of 5_RESULTS from out/res_*.json. The text parts are added by hand after the numbers exist."""
import json
M,TF,G=[json.load(open(f'out/res_{k}.json')) for k in('main','tf','gold')]
f=lambda v,n=2,s='':'–' if v is None else f'{v:+.{n}f}{s}' if n==2 else f'{v:.{n}f}{s}'
H='| {} | Trades | Won | Average per trade | 95% range | Profit factor | Total | Worst drop |\n|---|---|---|---|---|---|---|---|'
def r(name,x):
    if not x or x['n']<1: return f'| {name} | 0 | – | – | – | – | – | – |'
    return f"| {name} | {x['n']:.0f} | {x['win']:.0f}% | {f(x['exp'])}R | {f(x['lo'])} to {f(x['hi'])} | {x['pf'] if x['pf'] is None else round(x['pf'],2)} | {f(x['tot'],1)}R | {x['dd']:.1f}R |".replace('None','–')
def tab(h,rows): return H.format(h)+'\n'+'\n'.join(rows)
MODE={'A':'A · Order block only','B':'B · End of the imbalance only','C':'C · Midpoint, narrow only','D':'D · Your rule: block first, else imbalance','E':'E · Imbalance with a strong block'}
EX={'doc':'documented target (10R to 20R level)','3R':'every signal, exit at 3R'}
T={}
for e in EX:
    T['modes'+e]=tab('Entry',[r(MODE[x['mode']],x) for x in M['modes'] if x['exit']==e])
    T['buf'+e]='| Buffer | Trades | Lost before +1R | Median stop | Median spread | Average per trade | 95% range | Profit factor |\n|---|---|---|---|---|---|---|---|\n'+'\n'.join(f"| {x['buf']:g} pips | {x['n']:.0f} | {f(x['stop1'],0)}% | {f(x.get('risk'),1)} pips | {f(x['spr'],1)} pips | {f(x.get('exp'))}R | {f(x.get('lo'))} to {f(x.get('hi'))} | {f(x.get('pf'),1) if x.get('pf') is None else round(x['pf'],2)} |" for x in M['buf'] if x['exit']==e)
    T['sets'+e]=tab('Data',[r({'new':'8 new pairs, 2023–2025','time':'All 11 pairs, 2026','primary':'Main test, both together','exposed':'Old pairs, 2021–2025 (seen before)'}[k],v) for k,v in M['sets'+e].items()]+[r('Main test with higher costs',M['stress'+e])])
    for k,h in(('pair','Pair'),('year','Year'),('dir','Direction'),('opt','Source leg'),('share25','Break of 25% or more'),('ret70B','Leg 2 entry: pullback over 70%'),('brk','Break / conditions'),('atlow','Leg 1 starts at or beyond the grab candle extreme'),('scalp','Countertrend scalp')): T[k+e]=tab(h,[r({'1':'Long','-1':'Short','A':'Leg 1','B':'Leg 2','True':'Yes','False':'No','bos':'Leg 1 entry, documented break','prior':'Leg 1 entry, old high broken','B123':'Leg 2 entry, 1+2+3','B13':'Leg 2 entry, 1+3','B12':'Leg 2 entry, 1+2'}.get(a,a),v) for a,v in M[k+e].items()])
    T['tf'+e]='| Setup / entry | Zones | Signals | Trades | Average per trade | 95% range | Reached +3R | Random entry |\n|---|---|---|---|---|---|---|---|\n'+'\n'.join(f"| {x['tf'].replace('_',' / ')}{' (daily filter)' if x['tag']=='pD' else ' (4h filter)' if x['tag']=='pdef' else ''} | {x['zones']} | {x['signals']} | {x['n']:.0f} | {f(x.get('exp'))}R | {f(x.get('lo'))} to {f(x.get('hi'))} | {f(x.get('w3'),0)}% | {f((x['rand'] or {}).get('rnd'),0)}% |" for x in TF['tf'] if x['exit']==e)
    T['gold'+e]='| Buffer | Trades | Lost before +1R | Median stop | Average per trade | 95% range | Reached +3R | Random entry |\n|---|---|---|---|---|---|---|---|\n'+'\n'.join(f"| {x['buf']} pips (${x['buf']/10:.2f}) | {x['n']:.0f} | {f(x['stop1'],0)}% | {f(x.get('risk'),0)} pips | {f(x.get('exp'))}R | {f(x.get('lo'))} to {f(x.get('hi'))} | {f(x.get('w3'),0)}% | {f((x['rand'] or {}).get('rnd'),0)}% |" for x in G['buf'] if x['exit']==e)
    T['goldm'+e]=tab('Entry, 5-pip buffer',[r(MODE[x['mode']],x) for x in G['modes'] if x['exit']==e])
if __name__=='__main__':
    for k,v in T.items(): print('##',k); print(v)
    print(json.dumps({k:M[k] for k in('events','zones','signals','funnel','stops','pairAB','randdoc','rand3R','exposed_randdoc','exposed_rand3R')},indent=0)); print(G['zones'],G['signals'],[x['fun'] for x in G['buf']])
