import sys,json,simx as X,numpy as np
from multiprocessing import Pool
R=X.R; BANDS=(.25,.5,1.,1.5,2.); RSETS=('EQC','EQ','SW','PD','PWM','HTF','SES','OPEN','EQC+PD+SES+OPEN','ALL','ALL+OPEN')
def configs():
    c=[]
    for b in('T0','R3','T0F'): c.append(((b,),None,False))
    for s in('ALL','ALL+OPEN','EQ','EQC','EQC+PD+SES+OPEN'):
        for m in(0.,1.,3.): c.append((('T1',s,m,'store'),None,False))
        c.append((('T2',s,1.,'store'),None,False))
    for b in('T0','R3'):
        for s in RSETS:
            for x in BANDS:
                for mem in('store','full'): c.append(((b,),('st',s,x,mem),False))
        for s in('EQC','EQ'):
            for x in BANDS: c.append(((b,),('st',s,x,'store'),True))
        for s in('EQC','EQ','ALL','ALL+OPEN'):
            for x in(1.,2.,3.): c.append(((b,),('tg',s,x,'store'),False))
    for b in(('T1','ALL',3.,'store'),('T1','ALL',1.,'store'),('T2','ALL',1.,'store')):
        for s in('EQC','EQ'):
            for x in BANDS: c.append((b,('st',s,x,'store'),False))
    return c
def slim(t): return dict(sym=t['sym'],d=t['d'],fill=t['fill'],net=t['net'],gross=t['gross'],spread=t['spread'],stopped=t['stopped'],got=t['got'])
def job(a):
    sym,tfs,buf=a; D={sym:X.prep(sym,tfs,buf)}; return sym,[(lambda r:([slim(t) for t in r[0]],dict(r[1])))(X.run(D,*c)) for c in configs()]
if __name__=='__main__':
    import collections
    tfs=sys.argv[1]; gold=len(sys.argv)>2; S=['XAUUSD'] if gold else R.FX; bufs=(1,5,10) if gold else (1,)
    for buf in bufs:
        with Pool(4) as p: res=dict(p.map(job,[(s,tfs,buf) for s in S],1))
        o=[]
        for i,c in enumerate(configs()):
            T=[t for s in S for t in res[s][i][0]]; F=collections.Counter()
            for s in S: F.update(res[s][i][1])
            r=dict(cfg=repr(c),ex=c[0],rf=c[1],drop=c[2],all=X.stats(T,F),long=X.stats([t for t in T if t['d']==1],B=1500),short=X.stats([t for t in T if t['d']==-1],B=1500)); 
            if tfs=='15_1' and not gold: r['old']=X.stats([t for t in T if t['fill']<R.Y],B=1500); r['y26']=X.stats([t for t in T if t['fill']>=R.Y],B=1500)
            o.append(r)
        json.dump(o,open(X.HERE+f"out/grid_{'gold%d'%buf if gold else tfs}.json",'w'))
        lo=[r for r in o if r['all'].get('lo') is not None and r['all']['lo']>0]; big=[r for r in o if r['all']['n']>=100]; print(tfs,buf,'configs',len(o),'with >=100 trades',len(big),'range above zero',len(lo),[ (r['cfg'],r['all']['n']) for r in lo][:6],'mean above zero (n>=100)',sum(r['all']['net']>0 for r in big))
