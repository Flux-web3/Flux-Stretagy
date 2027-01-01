"""Second program, remaining columns: intervals, random control, +1R/+3R rates, medians, session tables, spread and gap counts. Own random numbers, so intervals and random entries are compared within a stated tolerance. No result figures printed."""
import json,sys,csv,collections,random,datetime as D,numpy as np
import recon2 as R
part=sys.argv[1]; bad=[]; n=collections.Counter()
def c(tab,row,k,a,b,tol=1e-6,rel=True):
    n['exact' if tol==1e-6 else 'within tolerance']+=1
    if a is None and b is None: return
    if a is None or b is None or not np.isfinite(b) or abs(a-b)>(tol*max(1,abs(a)) if rel else tol): bad.append([part,tab,row,k,a,b,''])
WK=lambda t:(D.datetime(1970,1,1)+D.timedelta(milliseconds=t)).isocalendar()[:2]
def boot(tr,f,q):
    g=collections.defaultdict(lambda:[0.,0])
    for x in tr: w=g[WK(x['fill'])]; w[0]+=f(x); w[1]+=1
    a=np.array(list(g.values()),float); r=np.random.RandomState(20261231); z=np.array([a[r.choice(len(a),len(a))].sum(0) for _ in range(6000)]); return np.percentile(z[:,0]/z[:,1],q),(z[:,0]/z[:,1]).std()
def race(sym,d,f,p,st):
    """does +1R / +3R trade before the stop?"""
    q=R.quote(sym); m=int(np.searchsorted(q[:,0],q[f,0]+120*R.DAY)); r=abs(p-st); s=R.hit(q[:,3],R.le,st,f,m) if d==1 else R.hit(q[:,6],R.ge,st,f,m); l=m if s is None else s
    return [(R.hit(q[:,2],R.ge,p+k*r,f+1,l) if d==1 else R.hit(q[:,7],R.le,p-k*r,f+1,l)) is not None for k in(1,3)]
def more(x):
    s,d,q,i=x['sym'],x['d'],R.quote(x['sym']),x['row']; pip=R.P(s); x['w1'],x['w3']=race(s,d,i,x['px'],x['stop']); x['spread']=(q[i,5]-q[i,1])/pip; x['wait']=(x['fill']-x['order'])/6e4; x['hold']=(x['exit']-x['fill'])/6e4; x['risk']=abs(x['lim']-x['stop'])/pip
    a=max(0,i-15); x['r15']=(((q[a:i,2]+q[a:i,6])/2).max()-((q[a:i,3]+q[a:i,7])/2).min())/pip if i>a and q[i,0]-q[a,0]<=20*6e4 else None
    j=int(np.searchsorted(q[:,0],x['exit'])); o,w=(q[j,1],q[j,3]) if d==1 else (q[j,5],q[j,6]); x['stopped']=bool(d*(w-x['stop'])<=0); x['over']=d*(x['stop']-w)/pip if x['stopped'] else None; x['gap']=max(0,d*(x['stop']-o)/pip) if x['stopped'] else None; x['fw']=R.session(x['fill']); return x
def rnd(tr,lo,hi,sess=None,reps=20):
    g=random.Random(99); o=[]
    for x in tr:
        q=R.quote(x['sym']); w=[]; r=x['d']*(x['px']-x['stop'])
        for _ in range(500):
            if len(w)==reps: break
            t=x['fill']+g.randint(-150,150)*7*R.DAY
            if t==x['fill'] or not lo<=t<hi: continue
            i=int(np.searchsorted(q[:,0],t))
            if i>=len(q)-2 or q[i,0]-t>6e4: continue
            p=q[i,5] if x['d']==1 else q[i,1]; w.append(race(x['sym'],x['d'],i,p,p-x['d']*r))
        if w: o.append(np.mean(w,0))
    return 100*np.mean(o,0),len(o)
md=lambda tr,k:float(np.median(v)) if (v:=[x[k] for x in tr if x[k] is not None]) else None
def table(tab,row,tr,ref,b99=False):
    c(tab,row,'trades',len(tr),ref.get('n') or 0)
    if not tr: return
    v=np.array([x['net'] for x in tr]); L=-v[v<0].sum(); c(tab,row,'average',v.mean(),ref['exp']); c(tab,row,'gross',np.mean([x['gross'] for x in tr]),ref['gross'])
    if L and ref.get('pf') is not None: c(tab,row,'profit factor',v[v>0].sum()/L,ref['pf'])
    for k in('w1','w3'): c(tab,row,k,100*np.mean([x[k] for x in tr]),ref[k])
    c(tab,row,'median stop',md(tr,'risk'),ref['risk'])
    if len({WK(x['fill']) for x in tr})>4:
        (lo,hi),sd=boot(tr,lambda x:x['net'],[2.5,97.5]); t=max(.03,.2*sd); c(tab,row,'95% low',lo,ref['lo'],t,False); c(tab,row,'95% high',hi,ref['hi'],t,False)
        if b99 and ref.get('lo99') is not None: (lo,hi),sd=boot(tr,lambda x:x['net'],[.4,99.6]); t=max(.05,.35*sd); c(tab,row,'99.2% low',lo,ref['lo99'],t,False); c(tab,row,'99.2% high',hi,ref['hi99'],t,False)
prim=lambda s,t:s not in R.OLDP or t>=R.Y
def trades(E,buf,ex,mode='D'):
    o=[]
    for s in E: o+=[more(dict(x,sym=s,d=k[2],key=k)) for k,x in R.study(s,buf,ex=='doc',E[s],mode)[0].items()]
    return o
def ev(S,tf='15_1',tag='p',f=prim): return {s:[g for g in R.events(s,tf,tag)[0] if f(s,g['t'])] for s in S}
u=lambda y:int(D.datetime(y,1,1,tzinfo=D.timezone.utc).timestamp()*1000)
if part in('main','buffers'):
    M=json.load(open('out/res_main.json')); E=ev(R.FX)
    if part=='buffers':
        for r in M['buf']:
            t=trades(E,r['buf'],r['exit']); w=f"{r['buf']} {r['exit']}"; table('buffer',w,t,r); c('buffer',w,'lost before +1R',100*np.mean([not x['w1'] for x in t]),r['stop1']); c('buffer',w,'median spread',md(t,'spread'),r['spr'])
    else:
        for r in M['modes']: table('modes',r['mode']+r['exit'],trades(E,1,r['exit'],r['mode']),r)
        for ex in('doc','3R'):
            t=trades(E,1,ex); G={'pair':lambda x:x['sym'],'dir':lambda x:str(x['d']),'opt':lambda x:x['opt'],'year':lambda x:str(D.datetime.fromtimestamp(x['fill']/1000,D.timezone.utc).year)}
            for k,f in G.items():
                for a,r in M[k+ex].items(): table(k+ex,a,[x for x in t if f(x)==a],r)
            (a1,a3),m=rnd(t,u(2023),u(2027)); r=M['rand'+ex]; c('random '+ex,'','trades',m,r['n']); c('random '+ex,'','+3R',a3,r['rnd'],1.5,False); c('random '+ex,'','+1R',a1,r['rnd1'],1.5,False)
if part=='exposed':
    M=json.load(open('out/res_main.json')); E=ev(sorted(R.OLDP),f=lambda s,t:t<R.Y)
    for ex in('doc','3R'):
        table('exposed',ex,trades(E,1,ex),M['sets'+ex]['exposed'])
        for r in M['exposed_modes'+ex]: table('exposed modes'+ex,r['mode'],trades(E,1,ex,r['mode']),r)
if part=='tf':
    old=None
    for r in json.load(open('out/res_tf.json'))['tf']:
        k=(r['tf'],r['tag'])
        if k!=old: E=ev(R.FX,*k); old=k; c('timeframes',str(k),'signals',sum(map(len,E.values())),r['signals'])
        t=trades(E,1,r['exit']); table('timeframes',f"{k}{r['exit']}",t,r)
        if r['rand'] and len(t)>1: (a1,a3),m=rnd(t,u(2023),u(2027)); c('timeframes',f"{k}{r['exit']}",'random +3R',a3,r['rand']['rnd'],1.5 if m>300 else 5 if m>30 else 9,False)
if part=='gold':
    M=json.load(open('out/res_gold.json')); E=ev(['XAUUSD'],f=lambda s,t:True)
    for r in M['buf']: t=trades(E,r['buf'],r['exit']); table('gold buffer',f"{r['buf']}{r['exit']}",t,r); (a1,a3),m=rnd(t,u(2024),u(2027)); c('gold buffer',f"{r['buf']}{r['exit']}",'random +3R',a3,r['rand']['rnd'],5,False)
    for r in M['modes']: table('gold modes',r['mode']+r['exit'],trades(E,5,r['exit'],r['mode']),r)
if part=='sessions':
    M=json.load(open('out/res_ses.json')); IT={(a,b,x,y,z):w for a,b,x,y,z,*w in json.load(open('out/ses_items.json'))['trades']}; ZI=json.load(open('out/ses_items.json'))['zones']
    for nm,S,buf,f in(('fx',R.FX,1,prim),('gold',['XAUUSD'],5,lambda s,t:True)):
        E=ev(S,f=f); zz=[z for z in ZI if (z[0]=='XAUUSD')==(nm=='gold')]
        for lab,i in(('zone_origin',5),('zones',6)):
            C=collections.Counter(z[i] for z in zz)
            for w in set(C)|set(M[nm][lab]): c(nm+' '+lab,w,'count',C[w],M[nm][lab].get(w,0))
        for ex in('doc','3R'):
            t=trades(E,buf,ex); o=M[nm][ex]
            for x in t: x['ow'],x['cw'],x['sw'],_=IT[(nm,ex)+x['key']]
            W=[r['w'] for r in o['fill']]
            lo=u(2024 if nm=='gold' else 2023); wk={WK(x) for S_ in S for x in R.quote(S_)[::600,0] if lo<=x<u(2027) and f(S_,x)}; c(f'{nm} {ex}','','weeks in test',len(wk),o['weeks'])
            for r in o['fill']: c(f'{nm} {ex}',r['w'],'trades per week',sum(x['fw']==r['w'] for x in t)/len(wk),r.get('perweek') or 0)
            for k,a in(('fill','fw'),('signal','sw'),('confirm','cw'),('origin','ow')):
                for r in o[k]:
                    v=[x for x in t if x[a]==r['w']]; table(f'{nm} {ex} {k}',r['w'],v,r,True)
                    if not v: continue
                    s=[x for x in v if x['stopped']]
                    for z in('spread','r15','wait','hold','over'): c(f'{nm} {ex} {k}',r['w'],'median '+z,md(v,z),r[z])
                    c(f'{nm} {ex} {k}',r['w'],'stopped',100*len(s)/len(v),r['stopped'])
                    for q in(5,30): c(f'{nm} {ex} {k}',r['w'],f'stopped within {q}',100*sum(x['stopped'] and not x['w1'] and x['hold']<=q for x in v)/len(v),r[f'q{q}'])
                    if s: c(f'{nm} {ex} {k}',r['w'],'opened beyond',100*np.mean([x['gap']>0 for x in s]),r['gap']); c(f'{nm} {ex} {k}',r['w'],'largest gap',max(x['gap'] for x in s),r['gapmax'])
            for k,a,b in(('origin>confirm','ow','cw'),('confirm>signal','cw','sw'),('signal>fill','sw','fw')):
                for w in W:
                    for v in W: c(f'{nm} {ex} {k}',w+'/'+v,'count',sum(x[a]==w and x[b]==v for x in t),o[k][w][v])
            same=[x for x in t if len({x[k] for k in('ow','cw','sw','fw')})==1]; table(f'{nm} {ex}','one window',same,o['same'],True); table(f'{nm} {ex}','cross',[x for x in t if x not in same],o['cross'],True); table(f'{nm} {ex}','all',t,o['all'],True)
            for d in('1','-1'):
                for r in o['dir'][d]: table(f'{nm} {ex} direction {d}',r['w'],[x for x in t if str(x['d'])==d and x['fw']==r['w']],r)
            for k in('new','time'):
                for r in o['sets'][k]: table(f'{nm} {ex} set {k}',r['w'],[x for x in t if (x['fill']>=R.Y)==(k=='time') and x['fw']==r['w']],r)
            for i,h in enumerate(o['hour UTC']): c(f'{nm} {ex} hour',str(i),'count',sum(int(x['fill']//3600000%24)==i for x in t),h['n'])
if part=='events':
    L=json.load(open('out/spread_events.json')); M=json.load(open('out/res_spread.json'))
    for nm in M:
        for r in M[nm]:
            v=[x for x in L if (x[0]=='XAUUSD')==(nm=='gold') and x[3]==r['buf'] and x[2]==r['d']]; s=[x for x in v if x[4].startswith(('stopped','spread only'))]; w=f"{nm} {r['buf']} {r['d']}"
            for k,a in(('signals',len(v)),('stopped',len(s)),('spread_only',sum(x[4].startswith('spread') for x in v)),('never24',sum('never' in x[4] for x in v)),('unfilled',sum(x[4]=='unfilled' for x in v)),('nolevel',sum(x[4]=='nolevel' for x in v)),('invalid_spread',sum(x[4]=='invalid_spread' for x in v)),('filled',len(s)+sum(x[4]=='not stopped' for x in v))): c('spread',w,k,a,r[k])
    G=json.load(open('out/res_gap.json'))['gap']
    E=ev(R.FX)
    for ex in G:
        F={tuple(x[:3]):x[3:] for x in G[ex]['list']}; t=trades(E,1,ex); table('gaps '+ex,'all',t,G[ex]['all']); table('gaps '+ex,'without trades near gaps',[x for x in t if x['key'] not in F],G[ex]['clean']); c('gaps',ex,'held',sum(v[0] for v in F.values()),G[ex]['held'])
R.X.clear(); csv.writer(open(f'out/discrepancies_columns_{part}.csv','w')).writerows([['part','table','row','field','expected (second program)','observed (study)','resolution']]+bad); print(part,dict(n),'differences',len(bad),dict(collections.Counter(x[3] for x in bad)))
