"""Resolves the ten sampling differences: study's own functions with other seeds against the second program with many more draws."""
import numpy as np,json,sys,collections
import evalr as E, recon2 as R
sys.argv=['x','none']; import recon4 as K
FX=R.FX; W=(K.u(2023),K.u(2027)); prim=K.prim
# A. random control, 30/5 documented target
S=[]
for s in FX: S+=[x for x in E.load(s,'30_5')[0] if prim(s,x['t'])]
S.sort(key=lambda s:(s['it'],s['slot'])); tr,_=E.run(S,'D',1,exitmode='doc')
a=[100*np.mean([w[2] for _,w in E.rnd(tr,win=W,seed=k)]) for k in range(1,16)]
t=K.trades(K.ev(FX,'30_5'),1,'doc')
import random; b=[]
for k in range(15):
    _r=random.Random; K.random.Random=lambda _,k=k:_r(1000+k); b.append(K.rnd(t,*W)[0][1]); K.random.Random=_r
print('A random +3R 30/5: study, 15 seeds: mean %.2f sd %.2f min %.1f max %.1f | second program: mean %.2f sd %.2f min %.1f max %.1f'%(np.mean(a),np.std(a),min(a),max(a),np.mean(b),np.std(b),min(b),max(b)))
# B. intervals: exact same trades, study's ci with 15 seeds and many draws, second program's bootstrap with 60000 draws
def big(tr,q):
    g=collections.defaultdict(lambda:[0.,0])
    for x in tr: w=g[K.WK(x['fill'])]; w[0]+=x['net']; w[1]+=1
    a=np.array(list(g.values()),float); r=np.random.default_rng(5); z=[]
    for _ in range(20): z.append(a[r.integers(0,len(a),(20000,len(a)))].sum(1))
    z=np.concatenate(z); return np.percentile(z[:,0]/z[:,1],q),len(a)
def st(tr,seed,B,q):
    g=collections.defaultdict(list)
    for x in tr: g[E.week(x['fill'])].append(x['net'])
    a=np.array([[sum(v),len(v)] for v in g.values()],float); r=np.random.default_rng(seed); z=np.concatenate([a[r.integers(0,len(a),(20000,len(a)))].sum(1) for _ in range(B//20000)]); return np.percentile(z[:,0]/z[:,1],q)
base={ex:K.trades(K.ev(FX),1,ex) for ex in('doc','3R')}; gold={ex:K.trades(K.ev(['XAUUSD'],f=lambda s,t:True),5,ex) for ex in('doc','3R')}
IT={(a,b,x,y,z):w for a,b,x,y,z,*w in json.load(open('out/ses_items.json'))['trades']}
for n,G in(('fx',base),('gold',gold)):
    for ex in G:
        for x in G[ex]: x['ow'],x['cw'],x['sw'],_=IT[(n,ex)+x['key']]
C=[('EURUSD 3R',[x for x in base['3R'] if x['sym']=='EURUSD'],2.5),('USDJPY 3R',[x for x in base['3R'] if x['sym']=='USDJPY'],2.5),('fx doc new, Outside all',[x for x in base['doc'] if x['fill']<R.Y and x['fw']=='Outside all'],2.5),('gold doc origin London only',[x for x in gold['doc'] if x['ow']=='London only'],2.5),('gold doc short L-NY low',[x for x in gold['doc'] if x['d']==-1 and x['fw']=='London-New York'],2.5),('gold doc short L-NY high',[x for x in gold['doc'] if x['d']==-1 and x['fw']=='London-New York'],97.5),('gold 3R fill Asia 99.2 high',[x for x in gold['3R'] if x['fw']=='Asia only'],99.6),('gold 3R confirm Asia high',[x for x in gold['3R'] if x['cw']=='Asia only'],97.5),('gold 3R origin London 99.2 high',[x for x in gold['3R'] if x['ow']=='London only'],99.6)]
for n,t,q in C:
    (v,k)=big(t,q); print(f'B {n}: trades {len(t)}, weeks {k}; 400,000 draws: study method {st(t,3,400000,q):+.3f}, second program {v:+.3f}')
