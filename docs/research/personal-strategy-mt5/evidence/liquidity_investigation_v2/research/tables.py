"""tables/ : every level per order; distances; outcomes"""
import simx as X,json,csv,numpy as np,datetime as D,sys
from multiprocessing import Pool
R=X.R; H=X.HERE; T_=H+'tables/'; CN=dict(EQC='equal, both intact',EQ='equal, as stored',SW='swing 20/50',PD='previous day',PWM='previous week/month',W52='52 weeks',HTF='4h/daily/weekly swing',SES='session high/low',OPEN='session open')
f=lambda t:D.datetime.fromtimestamp(t/1000,D.timezone.utc).strftime('%Y-%m-%d %H:%M')
def rows(a):
    s,tf,buf=a; o=[]; pip=R.P(s)
    for g in X.prep(s,tf,buf):
        if not g['plan']: continue
        e,st,t1,fin=g['plan']; d=g['d']; r=g['r']
        full={(x[2],round(x[0],7),x[3]) for x in g['full']}; sto={(x[2],round(x[0],7),x[3]) for x in g['store']}
        for src,L in(('store',g['store']),('forgotten',[x for x in g['full'] if (x[2],round(x[0],7),x[3]) not in sto])):
            for x in L:
                p,k,c=x[0],x[1],X.cat(x[2]); side='behind entry' if k in(-d,0) and d*(e-p)>0 else 'target side' if k in(d,0) and d*(p-e)>0 else None
                if not side: continue
                m=d*(p-e)/r
                if abs(m)>25: continue
                o.append([s,tf,f(g['t']),'long' if d==1 else 'short',f'{e:.6f}',f'{st:.6f}',f'{r/pip:.2f}','' if fin is None else f'{fin:.6f}',src,side,CN[c],x[2],f'{p:.6f}',f(x[3]),f(x[4]),f'{abs(p-e):.6f}',f'{abs(p-e)/pip:.2f}',f'{abs(m):.3f}',f'{d*(st-p)/pip:.2f}' if side[0]=='b' else '',f'{d*(st-p)/r:.3f}' if side[0]=='b' else '','' if fin is None else f'{abs(fin-p)/pip:.2f}'])
    return o
HD='symbol,timeframes,signal_utc,direction,entry,stop,risk_pips,final_target,record,side,category,name,price,made_utc,known_utc,distance_from_entry_price,distance_from_entry_pips,distance_from_entry_R,beyond_stop_pips,beyond_stop_R,distance_to_final_target_pips'.split(',')
BANDS=(0,.25,.5,1.,1.5,2.)
def dist():
    o=[]
    for tag,name in(('15_1','Forex 15m/1m'),('30_1','Forex 30m/1m'),('30_5','Forex 30m/5m'),('60_1','Forex 1h/1m'),('60_5','Forex 1h/5m'),('240_15','Forex 4h/15m'),('240_30','Forex 4h/30m'),('gold','Gold 15m/1m')):
        D_=json.load(open(H+f'out/dist_{tag}.json'))['row']
        for mem in('store','full'):
            for tc in('all orders (3R test)','orders with a 10-20R target'):
                for dr in('both','long','short'):
                    M=[r for r in D_ if r['mem']==mem and (tc[0]=='a' or r['fin'] is not None) and (dr=='both' or r['d']==(1 if dr=='long' else -1))]
                    if not M: continue
                    wk=np.array([r['t']//604800000 for r in M]); U,ix=np.unique(wk,return_inverse=True); n=np.bincount(ix); z=np.random.default_rng(3).integers(0,len(U),(800,len(U)))
                    for k in CN:
                        v=np.array([1e9 if r['st_'+k] is None else r['st_'+k] for r in M]); u=np.array([1e9 if r['tg_'+k] is None else r['tg_'+k] for r in M]); a=np.bincount(ix,v<=1); q=100*a[z].sum(1)/n[z].sum(1)
                        o.append([name,'as in the test' if mem=='store' else 'nothing forgotten',tc,dr,CN[k],len(M)]+[f'{100*(v<=b).mean():.1f}' for b in BANDS]+[f'{np.percentile(q,2.5):.0f} to {np.percentile(q,97.5):.0f}']+[f'{100*(u<b).mean():.1f}' for b in(1,2,3,10)])
    with open(T_+'distance_bands.csv','w') as h: w=csv.writer(h); w.writerow('market,memory,target_setup,direction,category,orders,pct_between_entry_and_stop,pct_within_0.25R_beyond_stop,pct_within_0.5R,pct_within_1R,pct_within_1.5R,pct_within_2R,range95_of_1R,pct_target_side_nearer_than_1R,pct_nearer_than_2R,pct_nearer_than_3R,pct_nearer_than_10R'.split(',')); w.writerows(o)
EXN=dict(T0='half 3R, half 10-20R',R3='all at 3R',T0F='half 3R, half 10-20R, nothing forgotten',T1='all at nearest level',T2='half nearest level, half 10-20R')
def out():
    o=[]
    for tag,name in(('15_1','Forex 15m/1m'),('30_1','Forex 30m/1m'),('30_5','Forex 30m/5m'),('60_1','Forex 1h/1m'),('60_5','Forex 1h/5m'),('240_15','Forex 4h/15m'),('240_30','Forex 4h/30m'),('gold1','Gold, 1-pip buffer'),('gold5','Gold, 5-pip buffer'),('gold10','Gold, 10-pip buffer')):
        for r in json.load(open(H+f'out/grid_{tag}.json')):
            e,rf=r['ex'],r['rf']; g=lambda a,k,s='%.3f': '' if a.get(k) is None else s%a[k]
            for sd in('all','long','short'):
                a=r[sd]; o.append([name,sd,EXN[e[0]],e[1] if len(e)>1 else '',e[2] if len(e)>1 else '','none' if not rf else 'behind entry' if rf[0]=='st' else 'target side',rf[1] if rf else '',rf[2] if rf else '',rf[3] if rf else '','' if not rf else 'setup lost' if r['drop'] else 'may signal again',g(a,'orders','%d'),g(a,'refused','%d'),g(a,'notarget','%d'),g(a,'fillrate','%.1f'),int(a['n'])]+[g(a,k,z) for k,z in(('stopped','%.1f'),('t1','%.1f'),('t2','%.1f'),('gross','%.3f'),('net','%.3f'),('lo','%.3f'),('hi','%.3f'),('pf','%.3f'),('dd','%.1f'),('cost','%.3f'),('spread','%.3f'))])
    with open(T_+'outcomes_all_readings.csv','w') as h: w=csv.writer(h); w.writerow('market,direction,exit,target_levels,target_min_R,refusal,refusal_levels,refusal_distance_R,refusal_memory,after_refusal,orders,refused,no_target,fill_rate_pct,trades,ended_at_stop_pct,first_target_pct,last_target_pct,average_R_before_costs,average_R_after_costs,range_low,range_high,profit_factor,worst_drop_R,costs_R,spread_R'.split(',')); w.writerows(o)
if __name__=='__main__':
    dist(); out()
    J=[(s,'15_1',1) for s in R.FX]+[('XAUUSD','15_1',5)]+[(s,t,1) for t in('30_1','30_5','60_1','60_5','240_15','240_30') for s in R.FX if __import__('os').path.exists(H+f'out/sig_{s}_{t}.pkl')]
    n=0
    with Pool(4) as p,open(T_+'levels_per_signal.csv','w') as h:
        w=csv.writer(h); w.writerow(HD)
        for x in p.imap(rows,J): w.writerows(x); n+=len(x)
    print('level rows',n)
