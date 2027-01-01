"""Session and timing study, plan Amendment 5. Descriptive: adds no filter. `ses.py run` writes out/res_ses.json; `ses.py data` writes out/res_data.json (no trades involved)."""
import origin,evalr as E,sess,sim,json,sys,collections,datetime as D,numpy as np
from zoneinfo import ZoneInfo
FX=E.OLD+E.NEW; U=D.timezone.utc; H=36e5
_w={}
def win(ms):
    h=int(ms//H)
    if h not in _w: _w[h]=sess.win(h*H)
    return _w[h]
_in={}
def ins(ms):
    h=int(ms//H)
    if h not in _in: _in[h]=sess.inside(h*H)
    return _in[h]
prim=lambda s:not(s['sym'] in E.OLD and s['t']<E.Y26)
nn=lambda b:None if b is None or (isinstance(b,(float,np.floating)) and not np.isfinite(b)) else float(b)
def ci99(tr):
    g=collections.defaultdict(list)
    for x in tr: g[E.week(x['t'])].append(x['net'])
    if len(g)<5: return None,None
    a=np.array([[sum(v),len(v)] for v in g.values()],float); k=np.random.default_rng(1).integers(0,len(a),(8000,len(a))); z=a[k].sum(1); return tuple(np.percentile(z[:,0]/z[:,1],[.4,99.6]))
def extra(x):
    """what happened around the fill and in the minute the stop was hit"""
    q=E.quotes(x['sym']);pip=sim.PIP(x['sym']);e,ex=q._e[x['d']];i,j=x['i'],x['j'];st=x['d']*x['st']; a=max(0,i-15)
    m=(q.a[a:i,1:3]+q.b[a:i,1:3])/2; r15=(m[:,0].max()-m[:,1].min())/pip if i>a and q.t[i]-q.t[a]<=20*6e4 else None
    hit=ex[j,2]<=st
    return dict(r15=r15,stopped=bool(hit),gap=max(0.,(st-ex[j,0])/pip) if hit else None,over=(st-ex[j,2])/pip if hit else None,wait=(x['t']-x['place'])/6e4)
def row(tr,lab,orders=None,weeks=None):
    r={k:nn(v) for k,v in E.stats(tr).items()}; r['w']=lab
    if not tr: r['orders']=orders; return r
    r['lo99'],r['hi99']=map(nn,ci99(tr)); med=lambda k:nn(np.median([x[k] for x in tr if x[k] is not None])) if any(x[k] is not None for x in tr) else None
    r.update(spread=med('spread'),r15=med('r15'),wait=med('wait'),hold=med('hold'),over=med('over')); s=[x for x in tr if x['stopped']]
    r['stopped']=100*len(s)/len(tr); r['gap']=100*np.mean([x['gap']>0 for x in s]) if s else None; r['gapmax']=nn(max(x['gap'] for x in s)) if s else None; r['over95']=nn(np.percentile([x['over'] for x in s],95)) if s else None
    r['q5']=100*np.mean([x['stopped'] and not x['win'][0] and x['hold']<=5 for x in tr]); r['q30']=100*np.mean([x['stopped'] and not x['win'][0] and x['hold']<=30 for x in tr]); r['orders']=orders
    if weeks: r['perweek']=len(tr)/weeks
    return r
ZL=[];TL=[]   # per zone and per trade, for the independent check
def study(syms,flt,buf,name,window):
    S=[];Z={};OR={}
    for s in syms:
        a,_,z=E.load(s,'15_1'); S+=[x for x in a if flt(x)]
        for y in z:
            if flt(y):
                Z[y['key']]=min(y['t'],Z.get(y['key'],1e18)); OR.setdefault(y['key'],origin.zone_origin(s,int(y['key'][1]),y['d'],y['obn'],y['obf'],y['gs'],y['ge']))
    S.sort(key=lambda s:(s['it'],s['slot'])); out={}
    out['zones']=dict(collections.Counter(win(t) for t in Z.values())); out['zone_origin']=dict(collections.Counter(win(OR[k]) if OR[k] else 'not found' for k in Z))
    ZL.extend([k[0],int(k[1]),int(k[2]),OR[k],int(t),win(OR[k]) if OR[k] else 'not found',win(t)] for k,t in Z.items())
    for ex in('doc','3R'):
        E.LOG=[]; tr,_=E.run(S,'D',buf,exitmode=ex); log=E.LOG; E.LOG=None
        for x in tr: x.update(extra(x)); x['fw']=win(x['t']); x['sw']=win(x['it']); x['cw']=win(Z.get(x['key'],x['it'])); u=OR.get(x['key']); x['ow']=win(u) if u else 'not found'
        TL.extend([name,ex,x['sym'],int(x['key'][1]),int(x['d']),x['ow'],x['cw'],x['sw'],x['fw']] for x in tr)
        wk=len({E.week(t) for s in syms for t in E.quotes(s).t[::600] if window[0]<=t<window[1] and flt(dict(sym=s,t=t))}); O=collections.Counter((win(o['place'])) for o in log); OF=collections.Counter(win(o['place']) for o in log if o['res']=='filled')
        o=out[ex]={}; o['weeks']=wk; o['all']=row(tr,'All',len(log),wk)
        for nm,k in(('fill','fw'),('signal','sw'),('confirm','cw'),('origin','ow')): o[nm]=[row([x for x in tr if x[k]==w],w,O[w] if nm=='fill' else None,wk) for w in sess.W]
        o['inclusive']=[row([x for x in tr if s in ins(x['t'])],s,None,wk) for s in sess.S]
        o['placed']={w:dict(orders=O[w],filled=OF[w],past=sum(win(l['place'])==w and l['res']=='past stop' for l in log),unfilled=sum(win(l['place'])==w and l['res']=='unfilled' for l in log)) for w in sess.W}
        for nm,a,b in(('origin>confirm','ow','cw'),('confirm>signal','cw','sw'),('signal>fill','sw','fw')): o[nm]={w:{v:sum(x[a]==w and x[b]==v for x in tr) for v in sess.W} for w in sess.W}
        same=lambda x:x['ow']==x['cw']==x['sw']==x['fw']; o['same']=row([x for x in tr if same(x)],'One window from origin to fill',None,wk); o['cross']=row([x for x in tr if not same(x)],'Cross-session',None,wk)
        for z in('UTC','Europe/London','America/New_York'):
            zi=ZoneInfo(z); c=[[] for _ in range(24)]
            for x in tr: c[D.datetime.fromtimestamp(x['t']/1000,U).astimezone(zi).hour].append(x)
            o['hour '+z]=[dict(n=len(v),exp=nn(np.mean([x['net'] for x in v])) if v else None) for v in c]
        o['dir']={str(d):[row([x for x in tr if x['d']==d and x['fw']==w],w) for w in sess.W] for d in(1,-1)}
        o['sets']={k:[row([x for x in tr if x['fw']==w and f(x)],w) for w in sess.W] for k,f in(('new',lambda x:x['t']<E.Y26),('time',lambda x:x['t']>=E.Y26))}
        o['rand']={}
        for w in sess.W:
            y=E.rnd([x for x in tr if x['fw']==w],win=window)
            if len(y)>1: d=[dict(t=x['t'],net=float(x['win'][2])-float(r[2])) for x,r in y]; lo,hi=E.ci(d); o['rand'][w]=dict(n=len(y),act=100*np.mean([x['win'][2] for x,_ in y]),rnd=100*np.mean([r[2] for _,r in y]),lo=100*lo,hi=100*hi)
    return out
if __name__=='__main__' and sys.argv[1]=='run':
    r=dict(fx=study(FX,prim,1,'fx',(E.u('2023-01-01'),E.u('2027-01-01'))),gold=study(['XAUUSD'],lambda s:True,5,'gold',(E.u('2024-01-01'),E.u('2027-01-01')))); json.dump(r,open('out/res_ses.json','w'),default=float); json.dump(dict(zones=ZL,trades=TL),open('out/ses_items.json','w'),default=float); print('done')
if __name__=='__main__' and sys.argv[1]=='data':
    out={}
    for s in FX+['XAUUSD']:
        q=E.quotes(s); t=q.t; pip=sim.PIP(s); yr=np.array([1970+int(x/864e5/365.2425) for x in t[::1]]) if 0 else (t.astype('datetime64[ms]').astype('datetime64[Y]').astype(int)+1970); sp=(q.a[:,3]-q.b[:,3])/pip; g=np.diff(t)/6e4; o=dict(years={})
        hw=np.array([win(h*H) for h in range(int(t[0]//H),int(t[-1]//H)+1)]); w=hw[(t//H).astype(int)-int(t[0]//H)]
        for y in range(2020,2027):
            m=yr==y
            if not m.any(): continue
            d=len(np.unique(t[m]//864e5)); o['years'][y]=dict(min=int(m.sum()),days=d,perday=float(m.sum()/d),smed=float(np.median(sp[m])),s95=float(np.percentile(sp[m],95)),big=[(str(t[i].astype('datetime64[ms]').astype('datetime64[D]')),round(g[i]/1440,1)) for i in np.where((g>4*1440)&m[:-1])[0]])
        o['neg']=int((sp<0).sum()); o['hl']=int(((q.b[:,1]<q.b[:,2])|(q.a[:,1]<q.a[:,2])).sum())
        k=t>=E.u('2023-01-01'); mid=(q.b+q.a)/2; f=t//9e5; b=np.r_[0,np.where(np.diff(f))[0]+1]; rg=(np.maximum.reduceat(mid[:,1],b)-np.minimum.reduceat(mid[:,2],b))/pip; kb=k[b]; o['win']={x:dict(spread=float(np.median(sp[k&(w==x)])),s95=float(np.percentile(sp[k&(w==x)],95)),r15=float(np.median(rg[kb&(w[b]==x)]))) for x in sess.W if (k&(w==x)).any()}
        # first minute after each weekend, in New York time: proves the clock of the data
        c=collections.Counter()
        for i in np.where(g>40*60)[0]: z=D.datetime.fromtimestamp(t[i+1]/1000,U); c[(z.astimezone(ZoneInfo('America/New_York')).strftime('%a %H'))]+=1
        o['open']=c.most_common(4)
        # previous-day high/low under a 00:00 UTC day and a 17:00 New York day, compared at 12:00 UTC on Tuesday to Friday
        nyo={}; hh=(t//H).astype(int); uh=np.unique(hh); off={h:int(D.datetime.fromtimestamp(h*3600,U).astimezone(ZoneInfo('America/New_York')).utcoffset().total_seconds()//3600) for h in uh}; o2=np.array([off[h] for h in uh]); ny=(hh+o2[np.searchsorted(uh,hh)]+7)//24; ut=hh//24
        def ext(day): b=np.r_[0,np.where(np.diff(day))[0]+1]; return {int(day[i]):(a,c) for i,a,c in zip(b,np.maximum.reduceat(mid[:,1],b),np.minimum.reduceat(mid[:,2],b))}
        A,B=ext(ut),ext(ny); n=df=0; sz=[]
        for d in A:
            if d in A and d-1 in A and d-1 in B and d*864e5>=E.u('2023-01-01') and (d+3)%7 in(1,2,3,4): n+=1; x=max(abs(A[d-1][0]-B[d-1][0]),abs(A[d-1][1]-B[d-1][1]))/pip; df+=x>.5; sz.append(x)
        o['day']=dict(n=n,diff=100*df/n,med=float(np.median([x for x in sz if x>.5])))
        out[s]=o
    json.dump(out,open('out/res_data.json','w'),default=float)
    for s,o in out.items(): print(s,'neg',o['neg'],'hl',o['hl'],'open',o['open'],'day',{k:round(v,1) for k,v in o['day'].items()}); print('  ',{y:(v['days'],round(v['perday']),round(v['smed'],2),round(v['s95'],1),v['big']) for y,v in o['years'].items() if y>2020}); print('  ',{k:(round(v['spread'],2),round(v['s95'],1),round(v['r15'],1)) for k,v in o['win'].items()})
