"""Runs the fixed list of tests in doc/RESEARCH_PLAN.md and writes out/results.json. No parameter is chosen here."""
import evalr as E,json,sys,collections,numpy as np
FX=E.OLD+E.NEW; Q=lambda *a:None
def ld(syms,tf,tag='p'):
    S=[];C=collections.Counter();Z=[]
    for s in syms:
        a,b,c=E.load(s,tf,tag); S+=a; C.update(b); Z+=c
    return S,C,Z
SETS={'new':lambda x:x['sym'] in E.NEW and x['t']<E.Y26,'time':lambda x:x['sym'] in FX and x['t']>=E.Y26,'exposed':lambda x:x['sym'] in E.OLD and x['t']<E.Y26,'primary':lambda x:x['sym'] in FX and not(x['sym'] in E.OLD and x['t']<E.Y26)}
def row(tr,**k): 
    r=E.stats(tr); return {**{a:(None if isinstance(b,float) and not np.isfinite(b) else float(b)) for a,b in r.items()},**k}
def rand(tr,win):
    o=E.rnd(tr,win=win)
    if len(o)<2: return None
    d=[dict(t=x['t'],net=float(x['win'][2])-float(w[2])) for x,w in o]; lo,hi=E.ci(d); return dict(n=len(o),act=100*np.mean([x['win'][2] for x,_ in o]),rnd=100*np.mean([w[2] for _,w in o]),diff=100*np.mean([y['net'] for y in d]),lo=100*lo,hi=100*hi,act1=100*np.mean([x['win'][0] for x,_ in o]),rnd1=100*np.mean([w[0] for _,w in o]))
def go(sig,mode,buf,**k): return E.run(sig,mode,buf,**k)
def main(part):
    out={}
    if part=='main':
        S,C,Z=ld(FX,'15_1'); P=[s for s in S if SETS['primary'](s)]; X=[s for s in S if SETS['exposed'](s)]
        out['events']={k:dict(collections.Counter(z['opt'] for z in Z if f(z) and z['typ']==1)) for k,f in SETS.items()}
        zz=[z for z in Z if SETS['primary'](z)]; out['zones']=dict(collections.Counter((f"{z['typ']}.{z['state']}") for z in zz)); out['counts']=dict(C); out['signals']=dict(primary=len(P),exposed=len(X))
        out['modes']=[];out['buf']=[];out['funnel']={};keep={}
        for m in 'ABCDE':
            for ex in('doc','3R'):
                t,f=go(P,m,1,exitmode=ex); out['modes'].append(row(t,mode=m,exit=ex,set='primary')); out['funnel'][m+ex]=dict(f); keep[m+ex]=t
        for b in(0,.5,1,1.5,2,2.5,3):
            for ex in('doc','3R'):
                t,f=go(P,'D',b,exitmode=ex); u=[max(1e-9,x['risk']) for x in t]; out['buf'].append(row(t,buf=b,exit=ex,stop1=100*np.mean([not x['win'][0] for x in t]) if t else None,spr=float(np.median([x['spread'] for x in t])) if t else None,final=float(np.mean([f['no liquidity target at 10-20R']])) if ex=='doc' else None))
        for ex in('doc','3R'):
            t=keep['D'+ex]; W=(E.u('2023-01-01'),E.u('2027-01-01'))
            out['stress'+ex]=row(go(P,'D',1,stress=True,exitmode=ex)[0]); out['rand'+ex]=rand(t,W)
            out['sets'+ex]={k:row([x for x in t if f(x)]) for k,f in SETS.items() if k!='exposed'}; tx,fx=go(X,'D',1,exitmode=ex); out['sets'+ex]['exposed']=row(tx); out['exposed_rand'+ex]=rand(tx,(E.u('2021-01-01'),E.Y26)); out['exposed_modes'+ex]=[row(go(X,m,1,exitmode=ex)[0],mode=m) for m in 'ABE']
            g=lambda key:{str(k):row([x for x in t if key(x)==k]) for k in sorted({key(x) for x in t},key=str)}
            out['pair'+ex]=g(lambda x:x['sym']); out['year'+ex]=g(lambda x:E.D.datetime.fromtimestamp(x['t']/1000,E.D.timezone.utc).year); out['dir'+ex]=g(lambda x:x['d']); out['opt'+ex]=g(lambda x:x['opt']); out['share25'+ex]=g(lambda x:x['share'] is not None and x['share']>=.25); out['ret70B'+ex]={str(k):row([x for x in t if x['opt']=='B' and (x['ret'] is not None and x['ret']>.7)==k]) for k in(True,False)}; out['brk'+ex]=g(lambda x:x['brk']); out['atlow'+ex]=g(lambda x:x['atlow']); out['scalp'+ex]=g(lambda x:x['scalp'])
        t=keep['D3R']; r=np.array([x['risk'] for x in t]); sp=np.array([x['spread'] for x in t]); out['stops']=dict(q=[float(np.percentile(r,q)) for q in(5,25,50,75,95,100)] if len(r) else None,over8=float((r>8).mean()*100) if len(r) else None,under2=float((r<2).mean()*100) if len(r) else None,under3spread=float((r<3*sp).mean()*100) if len(r) else None)
        # same setup, block entry against imbalance entry
        a={x['key']:x for x in keep['A3R']}; b={x['key']:x for x in keep['B3R']}; both=[k for k in a if k in b]; d=[dict(t=a[k]['t'],net=a[k]['net']-b[k]['net']) for k in both]; lo,hi=E.ci(d); out['pairAB']=dict(n=len(both),a=float(np.mean([a[k]['net'] for k in both])) if both else None,b=float(np.mean([b[k]['net'] for k in both])) if both else None,lo=lo,hi=hi)
        json.dump(dict(sig=[{k:v for k,v in s.items()} for s in P]),open('out/sig_primary.json','w'),default=str)
    if part=='tf':
        out['tf']=[]
        for tf,tag in(('15_1','p'),('30_1','p'),('30_5','p'),('60_1','p'),('60_5','p'),('240_15','pD'),('240_30','pD'),('240_15','pdef')):
            S,C,Z=ld(FX,tf,tag); P=[s for s in S if SETS['primary'](s)]
            for ex in('doc','3R'):
                t,f=go(P,'D',1,exitmode=ex); out['tf'].append(row(t,tf=tf,tag=tag,exit=ex,zones=sum(z['typ']==1 for z in Z if SETS['primary'](z)),signals=len(P),htfrej=C['HTFREJ'],rand=rand(t,(E.u('2023-01-01'),E.u('2027-01-01')))))
    if part=='gold':
        S,C,Z=ld(['XAUUSD'],'15_1'); out['zones']=sum(z['typ']==1 for z in Z); out['signals']=len(S); W=(E.u('2024-01-01'),E.u('2027-01-01')); out['buf']=[];out['modes']=[]
        for ex in('doc','3R'):
            for b in(1,5,10):
                t,f=go(S,'D',b,exitmode=ex); out['buf'].append(row(t,buf=b,exit=ex,fun=dict(f),rand=rand(t,W),stress=row(go(S,'D',b,exitmode=ex,stress=True)[0]),stop1=100*np.mean([not x['win'][0] for x in t]) if t else None,spr=float(np.median([x['spread'] for x in t])) if t else None))
            for m in 'ABCDE': out['modes'].append(row(go(S,m,5,exitmode=ex)[0],mode=m,exit=ex))
    json.dump(out,open(f'out/res_{part}.json','w'),default=float); print(part,'done')
main(sys.argv[1])
