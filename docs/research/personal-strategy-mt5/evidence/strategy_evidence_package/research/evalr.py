import json,glob,collections,math,random,numpy as np,sim,datetime as D,os
OLD=['EURUSD','GBPUSD','USDJPY']; NEW=['USDCAD','GBPNZD','AUDUSD','NZDUSD','USDCHF','EURJPY','GBPJPY','EURGBP']
u=lambda s:int(D.datetime.fromisoformat(s).replace(tzinfo=D.timezone.utc).timestamp()*1000); Y26=u('2026-01-01')
f=lambda x: None if x in('NaN','na','') else float(x)
def load(sym,tf,tag='p'):
    """events inside each file's own window only"""
    S=[];cnt=collections.Counter();zones=[]
    for p in sorted(glob.glob(f'ev2/{sym}.{tf}.{tag}.*.json')):
        st,en=map(int,p.split('.')[-3:-1]); zid={};l2={};leg={}
        for a in json.load(open(p))['alerts']:
            a=a.split('|'); t=int(a[2])
            if a[1]=='LEG2': l2[a[4]]=(float(a[5]),a[6]=='1',float(a[7]),a[8])
            if a[1]=='ZONE': zid[a[4]]=(sym,a[-3],a[7]); leg[a[4]]=l2.get(a[8],(None,)*4)
            if not st<t<=en: continue
            cnt[a[1]]+=1
            if a[1]=='ZONE':
                zones.append(dict(sym=sym,t=t,typ=int(a[5]),state=int(a[6]),d=int(a[7]),key=zid[a[4]],obn=f(a[9]),obf=f(a[10]),gs=f(a[11]),ge=f(a[12]),atr=f(a[13]),join=int(a[14]),strong=int(a[15]),opt=a[16],scalp=int(a[17]),share=leg[a[4]][0],atlow=leg[a[4]][1],ret=leg[a[4]][2],brk=leg[a[4]][3]))
            if a[1]=='RES': cnt['RES'+a[5]]+=1
            if a[1]=='SIG':
                S.append(dict(sym=sym,t=t,it=int(a[3]),slot=int(a[5]),d=int(a[6]),key=zid.get(a[4],(sym,a[4],p)),late=a[8]=='1',obst=int(a[9]),ref=f(a[10]),p2=f(a[11]),atr1=f(a[14]),px=f(a[15]),obn=f(a[16]),obf=f(a[17]),gs=f(a[18]),ge=f(a[19]),gatr=f(a[20]),join=int(a[21]),strong=int(a[22]),opt=a[23],scalp=a[24]=='1',share=leg.get(a[4],(None,)*4)[0],atlow=leg.get(a[4],(None,)*4)[1],ret=leg.get(a[4],(None,)*4)[2],brk=leg.get(a[4],(None,)*4)[3],liq=[float(x) for x in a[25].split(',') if x]))
    S.sort(key=lambda s:(s['it'],s['slot'])); return S,cnt,zones
def ref(s,mode):
    ob=s['obn'] is not None and s['obst']==0; g=s['gs'] is not None; nar=g and abs(s['gs']-s['ge'])<=.5*s['gatr']
    gr=(s['gs']+s['ge'])/2 if nar else s['ge']
    if mode=='A': return s['obn'] if s['slot']==1 else None
    if mode=='B': return s['ge'] if s['slot']==2 else None
    if mode=='C': return gr if s['slot']==2 and nar else None
    if mode=='D': return s['obn'] if ob else gr if s['slot']==2 else None
    if mode=='E': return s['obn'] if s['slot']==1 and s['join'] and s['strong'] else None
TICK=lambda s:.001 if s.endswith('JPY') or s=='XAUUSD' else .00001
def plan(s,mode,buf,rmin=10,rmax=20):
    """-> (entry,stop,tp1,final or None) or a reason; mirrors research.pine"""
    if s['late']: return 'zone broken before publication'
    e=ref(s,mode)
    if e is None: return 'no entry reference in this mode'
    d=s['d'];tk=TICK(s['sym']);base=s['p2'] if s['scalp'] and d*(e-s['p2'])>0 else s['ref'];x=base-d*buf*sim.PIP(s['sym'])
    st=math.floor(x/tk+1e-6)*tk if d==1 else math.ceil(x/tk-1e-6)*tk; r=d*(e-st)
    if r<=0: return 'entry on the wrong side of the stop'
    t1=e+d*3*r; c=[l for l in s['liq'] if d*(l-t1)>0 and d*(l-s['px'])>0 and (s['scalp'] or rmin-1e-6<=abs(l-e)/r<=rmax+1e-6)]
    return e,st,t1,(min(c,key=lambda l:abs(l-e)) if c else None)
LOG=None  # optional list: every order with its result, for the session tables. Adds records only; no decision depends on it
def run(sig,mode,buf,stress=False,exitmode='doc',rband=(10,20)):
    """trades + funnel. doc = needs a documented target; 3R = every filled signal exits at 3R"""
    out=[];fun=collections.Counter();busy=collections.defaultdict(float);done=set()
    for s in sig:
        if s['key'] in done: fun['second signal of a planned setup']+=1; continue
        p=plan(s,mode,buf,*rband)
        if isinstance(p,str): fun[p]+=1; continue
        e,st,t1,fi=p
        if exitmode=='doc' and fi is None: fun['no liquidity target at 10-20R']+=1; continue
        done.add(s['key']); sym=s['sym'];d=s['d'];q=quotes(sym); c=sim.COST[('au' if sym=='XAUUSD' else 'fx')+('s' if stress else '')];pip=sim.PIP(sym); place=s['t']+60000
        fun['orders']+=1
        if place<busy[sym]: fun['skipped, position open']+=1; continue
        r=sim.fill(q,d,place,e,st,sp=c['sp']*pip)
        if LOG is not None: LOG.append(dict(place=place,sym=sym,res=r if isinstance(r,str) else 'filled'))
        if isinstance(r,str): fun[r]+=1; continue
        i,px=r; g,n,j=sim.manage(q,d,i,px,st,t1,fi if exitmode=='doc' else None,c,pip); busy[sym]=q.t[j]; W,mfe,mae=sim.race(q,d,i,px,st)
        k=np.searchsorted(q.t,place); sp=(q.a[i,0]-q.b[i,0])/pip
        out.append(dict(sym=sym,t=q.t[i],d=d,net=n,gross=g,risk=abs(e-st)/pip,win=W,mfe=mfe,mae=mae,atr=s['gatr'],spread=sp,opt=s['opt'],scalp=s['scalp'],share=s['share'],atlow=s['atlow'],ret=s['ret'],brk=s['brk'],i=i,st=st,px=px,hold=(q.t[j]-q.t[i])/6e4,key=s['key'],e=e,place=place,it=s['it'],j=j)); fun['filled']+=1
    return out,fun
_q={}
def quotes(s):
    if s not in _q: _q[s]=sim.prep(sim.Q(np.load(f'm1/{s}_q.npy')))
    return _q[s]
week=lambda t:int((t/864e5+3)//7)
def ci(tr,val=lambda x:x['net'],B=4000,seed=1):
    if len(tr)<2: return (float('nan'),)*2
    g=collections.defaultdict(list)
    for x in tr: g[week(x['t'])].append(val(x))
    a=np.array([[sum(v),len(v)] for v in g.values()],float); rng=np.random.default_rng(seed); k=rng.integers(0,len(a),(B,len(a))); z=a[k].sum(1); return tuple(np.percentile(z[:,0]/z[:,1],[2.5,97.5]))
def stats(tr):
    if not tr: return dict(n=0)
    n=np.array([x['net'] for x in tr]); o=np.argsort([x['t'] for x in tr]); eq=np.cumsum(n[o]); dd=(np.maximum.accumulate(np.r_[0,eq])-np.r_[0,eq]).max(); L=-n[n<0].sum(); lo,hi=ci(tr)
    return dict(n=len(n),win=100*(n>0).mean(),tot=n.sum(),exp=n.mean(),lo=lo,hi=hi,pf=n[n>0].sum()/L if L else float('inf'),dd=dd,mfe=np.median([x['mfe'] for x in tr]),mae=np.median([x['mae'] for x in tr]),risk=np.median([x['risk'] for x in tr]),w1=100*np.mean([x['win'][0] for x in tr]),w3=100*np.mean([x['win'][2] for x in tr]),gross=np.mean([x['gross'] for x in tr]))
def rnd(tr,reps=20,seed=7,win=None):
    """random entries: same pair, direction, risk and time of day, another week of the same data window"""
    rng=random.Random(seed); out=[]
    for x in tr:
        q=quotes(x['sym']); lo,hi=win; res=[]
        for _ in range(400):
            if len(res)>=reps: break
            t=x['t']+rng.randint(-150,150)*7*864e5
            if abs(t-x['t'])<1 or not lo<=t<hi: continue
            i=np.searchsorted(q.t,t)
            if i>=len(q.t)-2 or q.t[i]-t>6e4: continue
            e,_=q._e[x['d']]; px=e[i,0]; r=x['px']-x['d']*x['st']
            res.append([float(w) for w in sim.race(q,x['d'],i,px,x['d']*(px-r))[0]])
        if res: out.append((x,np.mean(res,0)))
    return out
