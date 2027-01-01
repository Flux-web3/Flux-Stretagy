"""Plan Amendment 6: gap sensitivity and spread at the stop. Writes out/res_gap.json."""
import evalr as E,sim,json,collections,numpy as np
from ses import prim,FX,nn
def gaps(s):
    t=E.quotes(s).t; g=np.where(np.diff(t)>4*864e5)[0]; return [(t[i],t[i+1]) for i in g if t[i+1]>=E.u('2021-01-01')]
def held(x,G): return any(x['t']<=b and E.quotes(x['sym']).t[x['j']]>=b for a,b in G)
def after(t,G): return any(b<=t<b+14*864e5 for a,b in G)
def st(tr): return {k:nn(v) for k,v in E.stats(tr).items()}
out=dict(gap={},spread={}); G={s:gaps(s) for s in FX}; S=[];Zt={}; C=collections.Counter(); Cs=collections.defaultdict(collections.Counter)
for s in FX:
    a,_,z=E.load(s,'15_1'); S+=[x for x in a if prim(x)]
    for y in z:
        if prim(y):
            if y['typ']==1 or y['key'] not in Zt: Zt[y['key']]=min(y['t'],Zt.get(y['key'],1e18))
            big=E.u('2026-08-09')<=y['t']<E.u('2026-08-24'); Cs[s]['zones']+=1; Cs[s]['zones14']+=after(y['t'],G[s]); Cs[s]['zones14big']+=big
S.sort(key=lambda s:(s['it'],s['slot']))
for ex in('doc','3R'):
    tr,_=E.run(S,'D',1,exitmode=ex); bad=[x for x in tr if held(x,G[x['sym']])]; warm=[x for x in tr if after(Zt.get(x['key'],x['it']),G[x['sym']])]; ids={id(x) for x in bad+warm}
    out['gap'][ex]=dict(all=st(tr),held=len(bad),warm=len(warm),clean=st([x for x in tr if id(x) not in ids]),list=[[x['sym'],int(x['key'][1]),x['d'],int(id(x) in {id(y) for y in bad}),int(id(x) in {id(y) for y in warm})] for x in bad+warm],bysym={s:dict(trades=sum(x['sym']==s for x in tr),held=sum(x['sym']==s for x in bad),warm=sum(x['sym']==s for x in warm),t26a=sum(x['sym']==s and E.Y26<=x['t']<E.u('2026-05-02') for x in tr),t26b=sum(x['sym']==s and x['t']>=E.u('2026-08-09') for x in tr)) for s in FX})
out['zones']={s:dict(c) for s,c in Cs.items()}
def spr(S,bufs,name):
    r=[]
    for b in bufs:
        tr,_=E.run(S,'D',b,exitmode='3R')
        for d in(1,-1):
            t=[x for x in tr if x['d']==d]; h=[];only=0;sp=[]
            for x in t:
                q=E.quotes(x['sym']); e,xs=q._e[d]; j=x['j']; p=sim.PIP(x['sym'])
                if xs[j,2]>d*x['st']: continue
                h.append(x); a=q.b[j,1]<x['st'] if d==-1 else False; only+=bool(a); sp.append((q.a[j,0]-q.b[j,0])/p)
            r.append(dict(buf=b,d=d,n=len(t),stops=len(h),only=only,spr=nn(np.median(sp)) if sp else None,spr95=nn(np.percentile(sp,95)) if sp else None))
    out['spread'][name]=r

json.dump(out,open('out/res_gap.json','w'),default=float); print('done')
