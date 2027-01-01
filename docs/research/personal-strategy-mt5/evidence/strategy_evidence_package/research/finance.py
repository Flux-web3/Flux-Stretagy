"""Overnight financing and cost sensitivity on the final trade lists. Financing is NOT in the main results: no historical swap table was available. Every night is charged against the trade (Wednesday counts three), none is ever credited."""
import csv,json,datetime as D,numpy as np
from zoneinfo import ZoneInfo
NY=ZoneInfo('America/New_York'); U=D.timezone.utc; out={}
def nights(a,b):
    x=D.datetime.fromtimestamp(a/1000,U).astimezone(NY); y=D.datetime.fromtimestamp(b/1000,U).astimezone(NY); n=0; d=x.date()
    while d<=y.date():
        r=D.datetime(d.year,d.month,d.day,17,tzinfo=NY)
        if x<r<=y and d.weekday()<5: n+=3 if d.weekday()==2 else 1
        d+=D.timedelta(1)
    return n
for nm,ex in(('fx_primary','doc'),('fx_primary','3R'),('gold','doc'),('gold','3R')):
    R=list(csv.DictReader(open(f'snap/final_results_2/trades_{nm}_{ex}.csv'))); g=lambda k:np.array([float(r[k]) for r in R]); n=np.array([nights(int(r['fill_ms']),int(r['exit_ms'])) for r in R]); net,gro,rk,sp=g('net_r'),g('gross_r'),g('risk_pips'),g('spread_pips'); h=(g('exit_ms')-g('fill_ms'))/36e5
    o=out[nm+' '+ex]=dict(n=len(R),night_share=100*float((n>0).mean()),nights_mean=float(n.mean()),nights_max=int(n.max()),hold_med=float(np.median(h)),hold95=float(np.percentile(h,95)),net=float(net.mean()),after_spread=float(gro.mean()),spread_r=float((sp/rk).mean()),comm_r=float((.7/rk).mean()),before_all=float((gro+sp/rk).mean()))
    for c in((.5,1,2) if nm!='gold' else (2.5,5,10)): o[f'swap{c}']=float((net-n*c/rk).mean())
    print(nm,ex,{k:round(v,3) for k,v in o.items()})
json.dump(out,open('out/res_finance.json','w'))
