"""Second program, last tables: groups by break size, pullback, kind of break and start of leg 1; higher costs; stop sizes; block against imbalance on the same setup; counts of setups, signals and funnels."""
import json,glob,csv,collections,sys,numpy as np
import recon2 as R
import importlib; sys.argv=['x','none']; K=importlib.import_module('recon4'); bad=[]; n=0
def c(t,r,k,a,b,tol=1e-6):
    global n; n+=1
    if a is None or b is None or abs(a-b)>tol*max(1,abs(a)): bad.append(['last tables',t,r,k,a,b,''])
def tab(t,r,tr,ref):
    c(t,r,'trades',len(tr),ref['n'])
    if not tr: return
    v=[x['net'] for x in sorted(tr,key=lambda x:x['fill'])]; e=np.cumsum([0]+v); c(t,r,'total',sum(v),ref['tot']); c(t,r,'average',np.mean(v),ref['exp']); c(t,r,'won',100*np.mean(np.array(v)>0),ref['win']); c(t,r,'drawdown',(np.maximum.accumulate(e)-e).max(),ref['dd'])
M=json.load(open('out/res_main.json')); G=json.load(open('out/res_gold.json')); E=K.ev(R.FX); L={}; Z=collections.Counter()
for s in R.FX:
    for f in glob.glob(f'ev2/{s}.15_1.p.*.json'):
        a,b=[int(v) for v in f.split('.')[-3:-1]]; leg={}; A=[m.split('|') for m in json.load(open(f))['alerts']]
        for m in A:
            if m[1]=='LEG2': leg[m[4]]=m
            if m[1]=='ZONE' and m[8] in leg: L.setdefault((s,int(m[-3]),int(m[7]),f.split('/')[1]),leg[m[8]])
            if m[1]=='ZONE' and m[5]=='1' and a<int(m[2])<=b and K.prim(s,int(m[2])): Z[m[16]]+=1
c('setups','leg 1','count',Z['A'],M['events']['primary']['A']); c('setups','leg 2','count',Z['B'],M['events']['primary']['B']); c('signals','','count',sum(map(len,E.values())),M['signals']['primary'])
T={}
for ex in('doc','3R'):
    for m in 'ABCDE':
        o=[]; F=collections.Counter()
        for s in E:
            r,f=R.study(s,1,ex=='doc',E[s],m); F.update(f); o+=[dict(x,sym=s,d=k[2],key=k) for k,x in r.items()]
        T[m,ex]=o; g=M['funnel'][m+ex]
        for k in('orders','filled','unfilled','skipped, position open','second signal of a planned setup','no liquidity target at 10-20R'): c('funnel',m+ex,k,F[k],g.get(k,0))
    t=T['D',ex]
    for x in t: l=L[x['key']+(x['run'],)]; x['share'],x['at'],x['ret'],x['brk']=float(l[5]),l[6]=='1',float(l[7]),l[8]
    for nm,f in(('share25',lambda x:str(x['share']>=.25)),('atlow',lambda x:str(x['at'])),('brk',lambda x:x['brk'])):
        for k,r in M[nm+ex].items(): tab(nm+ex,k,[x for x in t if f(x)==k],r)
    for k,r in M['ret70B'+ex].items(): tab('ret70B'+ex,k,[x for x in t if x['opt']=='B' and str(x['ret']>.7)==k],r)
r=np.array([abs(x['lim']-x['stop'])/R.P(x['sym']) for x in T['D','3R']]); sp=np.array([(R.quote(x['sym'])[x['row'],5]-R.quote(x['sym'])[x['row'],1])/R.P(x['sym']) for x in T['D','3R']])
for q,v in zip((5,25,50,75,95,100),M['stops']['q']): c('stop size','',f'{q}%',np.percentile(r,q),v)
c('stop size','','over 8 pips',100*np.mean(r>8),M['stops']['over8'])
a,b=[{x['key']:x['net'] for x in T[m,'3R']} for m in 'AB']; k=[i for i in a if i in b]; c('same setup','','count',len(k),M['pairAB']['n']); c('same setup','','block',np.mean([a[i] for i in k]),M['pairAB']['a']); c('same setup','','imbalance',np.mean([b[i] for i in k]),M['pairAB']['b'])
# higher costs: the exit side of every quote moves against the trade
Q0=R.quote; old=R.trade; cur=[1,0.]; cache={}
def q2(s):
    k=(s,cur[0])
    if k not in cache:
        cache.clear(); q=Q0(s).copy(); q[:,1:5]-=cur[1]*R.P(s) if cur[0]==1 else 0; q[:,5:9]+=cur[1]*R.P(s) if cur[0]==-1 else 0; cache[k]=q
    return cache[k]
def tr(sym,d,*z): cur[0]=d; R.quote=q2; x=old(sym,d,*z); R.quote=Q0; return x
R.trade=tr
def hi(EV,buf,ex,sp,sl): cur[1]=sp; R.SLIP[:]=sl; return [x for s in EV for x in R.study(s,buf,ex=='doc',EV[s])[0].values()]
s_=sorted(E)
for ex in('doc','3R'): tab('higher costs',ex,hi(E,1,ex,.3,[1.,2.]),M['stress'+ex])
g=K.ev(['XAUUSD'],f=lambda s,t:True)
for r in G['buf']: cache.clear(); tab('higher costs, gold',f"{r['buf']}{r['exit']}",hi(g,r['buf'],r['exit'],1.,[1.,2.]),r['stress'])
csv.writer(open('out/discrepancies_columns_last.csv','w')).writerows([['part','table','row','field','expected (second program)','observed (study)','resolution']]+bad); print('last tables: comparisons',n,'differences',len(bad),bad[:4])
