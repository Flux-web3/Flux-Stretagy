"""Raw results as CSV: every signal decision source is ev2/*.json; every order and trade of the primary tests is written here."""
import evalr as E,csv,json
from ses import prim,FX,win
def w(name,S,buf):
    for ex in('doc','3R'):
        tr,f=E.run(S,'D',buf,exitmode=ex)
        with open(f'out/trades_{name}_{ex}.csv','w',newline='') as h:
            c=csv.writer(h); c.writerow('symbol,direction,leg2_end_ms,signal_ms,order_ms,fill_ms,exit_ms,limit,fill_price,stop,risk_pips,spread_pips,gross_r,net_r,source_leg,break_kind,pullback_share,break_share,scalp,fill_session'.split(','))
            for x in tr: q=E.quotes(x['sym']); c.writerow([x['sym'],x['d'],x['key'][1],x['it'],int(x['place']),int(x['t']),int(q.t[x['j']]),repr(float(x['e'])),repr(float(x['d']*x['px'])),repr(float(x['st'])),x['risk'],x['spread'],repr(float(x['gross'])),repr(float(x['net'])),x['opt'],x['brk'],x['ret'],x['share'],int(x['scalp']),win(x['t'])])
        json.dump(dict(f),open(f'out/funnel_{name}_{ex}.json','w'))
S=[]
for s in FX: S+=[x for x in E.load(s,'15_1')[0] if prim(x)]
S.sort(key=lambda s:(s['it'],s['slot'])); w('fx_primary',S,1); w('gold',E.load('XAUUSD','15_1')[0],5); print('done')
