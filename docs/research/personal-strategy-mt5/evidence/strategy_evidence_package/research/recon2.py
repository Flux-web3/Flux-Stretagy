"""Trade-level reconciliation. Second implementation, written separately: imports nothing from the study. Source: ev2/*.json and the recorded bid/ask minutes.
Every difference goes to out/discrepancies.csv. Nothing is corrected here. No result figures are printed."""
import json,glob,csv,math,collections,datetime as D,numpy as np,os,sys
OLDP={'EURUSD','GBPUSD','USDJPY'}; Y=int(D.datetime(2026,1,1,tzinfo=D.timezone.utc).timestamp()*1000); DAY=86400000
X=[]; CK=collections.Counter()
def chk(area,run,trade,field,exp,obs,ok=None):
    CK[area,field]+=1
    if ok is None: ok=(exp==obs) if not isinstance(exp,float) or obs is None else abs(exp-obs)<=1e-6*max(1,abs(exp))
    if not ok: X.append([area,run,trade,field,exp,obs])
    return ok
P=lambda s:0.1 if s=='XAUUSD' else 0.01 if s[-3:]=='JPY' else 0.0001
TK=lambda s:0.001 if s=='XAUUSD' or s[-3:]=='JPY' else 0.00001
Q={}
def quote(s):
    if s not in Q: Q[s]=np.load(f'm1/{s}_q.npy')     # t bo bh bl bc ao ah al ac
    return Q[s]
num=lambda v:None if v in('NaN','na','') else float(v)
# ---- sessions by calendar arithmetic, without a time-zone library
def nth(y,m,n):
    d=[D.date(y,m,k) for k in range(1,32) if k<=[31,28+(y%4==0),31,30,31,30,31,31,30,31,30,31][m-1] and D.date(y,m,k).weekday()==6]; return d[n]
def session(ms):
    u=D.datetime(1970,1,1)+D.timedelta(milliseconds=ms); y=u.year; at=lambda d,h:D.datetime(d.year,d.month,d.day,h)
    us=-4 if at(nth(y,3,1),7)<=u<at(nth(y,11,0),6) else -5; uk=1 if at(nth(y,3,-1),1)<=u<at(nth(y,10,-1),1) else 0
    def on(off,a,b): l=u+D.timedelta(hours=off); return l.weekday()<5 and a<=l.hour<b
    A,L,N=on(9,9,18),on(uk,8,17),on(us,8,17)
    return 'Asia-London' if A and L else 'London-New York' if L and N else 'Asia only' if A else 'London only' if L else 'New York only' if N else 'Outside all'
# ---- events
def events(sym,tf='15_1',tag='p'):
    out=[]; plans={}
    for f in sorted(glob.glob(f'ev2/{sym}.{tf}.{tag}.*.json')):
        a,b=[int(v) for v in f.split('.')[-3:-1]]; zone={}
        for m in json.load(open(f))['alerts']:
            m=m.split('|'); t=int(m[2])
            if m[1]=='ZONE': zone[m[4]]=(sym,m[-3],m[7])
            if m[1]=='PLAN' and a<t<=b: plans.setdefault((t,int(m[3]),int(m[5])),[]).append(tuple(num(v) for v in m[6:10]))
            if m[1]=='SIG' and a<t<=b:
                g=dict(run=os.path.basename(f),t=t,it=int(m[3]),slot=int(m[5]),d=int(m[6]),key=zone.get(m[4],(sym,m[4],f)),late=m[8]=='1',obs=int(m[9]),ref=num(m[10]),p2=num(m[11]),px=num(m[15]),ob=num(m[16]),join=int(m[21]),strong=int(m[22]),opt=m[23],gs=num(m[18]),ge=num(m[19]),ga=num(m[20]),scalp=m[24]=='1',liq=[float(v) for v in m[25].split(',') if v]); out.append(g)
                chk('timing',g['run'],str(g['key']),'signal candle closes on a setup-candle boundary',0,t%(int(tf.split('_')[0])*60000)); chk('timing',g['run'],str(g['key']),'entry-timeframe signal is not later than publication',True,g['it']+int(tf.split('_')[1])*60000<=t)
    out.sort(key=lambda g:(g['it'],g['slot'])); return out,plans
def order(g,buf,sym,pip=None,mode='D'):
    """limit, stop, first target, final target; None when there is no order"""
    if g['late']: return None
    d,tk=g['d'],TK(sym); pip=pip or P(sym)
    if mode!='D':
        hasgap=g['slot']==2; thin=hasgap and abs(g['gs']-g['ge'])<=0.5*g['ga']
        e={'A':g['ob'] if g['slot']==1 else None,'B':g['ge'] if hasgap else None,'C':(g['gs']+g['ge'])/2 if thin else None,'E':g['ob'] if g['slot']==1 and g['join'] and g['strong'] else None}[mode]
        if e is None: return None
    elif g['ob'] is not None and g['obs']==0: e=g['ob']
    elif g['slot']==2: e=(g['gs']+g['ge'])/2 if abs(g['gs']-g['ge'])<=0.5*g['ga'] else g['ge']
    else: return None
    lv=g['p2'] if g['scalp'] and (e>g['p2'] if d==1 else e<g['p2']) else g['ref']
    s=math.floor((lv-buf*pip)/tk+1e-6)*tk if d==1 else math.ceil((lv+buf*pip)/tk-1e-6)*tk
    r=e-s if d==1 else s-e
    if r<=0: return None
    t1=e+3*r if d==1 else e-3*r; best=None
    for l in g['liq']:
        far=l>t1 and l>g['px'] if d==1 else l<t1 and l<g['px']
        if far and(g['scalp'] or 10-1e-6<=abs(l-e)/r<=20+1e-6) and(best is None or abs(l-e)<abs(best-e)): best=l
    return e,s,t1,best
def hit(col,cmp,lv,i,z):
    """first row in [i,z) that satisfies the comparison, scanned in blocks"""
    while i<z:
        k=min(i+4096,z); w=np.nonzero(cmp(col[i:k],lv))[0]
        if len(w): return i+int(w[0])
        i=k
    return None
ge,le=np.greater_equal,np.less_equal
SLIP=[.2,.5]
def trade(sym,d,at,e,s,t1,fin,doc):
    q=quote(sym); T=q[:,0]; n=len(q); i=int(np.searchsorted(T,at)); z=int(np.searchsorted(T,at+DAY))
    if i>=n or i==z: return 'nodata',None
    if (q[i,1]<=s) if d==1 else (q[i,5]>=s): return 'past stop',None
    f=hit(q[:,7],le,e,i,z) if d==1 else hit(q[:,2],ge,e,i,z)
    if f is None: return 'unfilled',None
    p=min(e,q[f,5]) if d==1 else max(e,q[f,1]); m=int(np.searchsorted(T,T[f]+120*DAY)); pip=P(sym); slip=SLIP[sym=='XAUUSD']*pip
    sm=hit(q[:,3],le,s,f,m) if d==1 else hit(q[:,6],ge,s,f,m); lim=m if sm is None else sm
    def target(v): return hit(q[:,2],ge,v,f+1,lim) if d==1 else hit(q[:,7],le,v,f+1,lim)
    parts=[(.5,t1),(.5,fin)] if doc else [(1.,t1)]; net=gro=0.; last=0
    for w,v in parts:
        k=target(v)
        if k is not None: x,c=v,0.
        elif sm is not None: k=sm; x=min(s,q[sm,1]) if d==1 else max(s,q[sm,5]); c=slip
        else: k=m-1; x=q[k,4] if d==1 else q[k,8]; c=0.
        last=max(last,k); g=(x-p) if d==1 else (p-x); gro+=w*g; net+=w*(g-c)
    r=(p-s) if d==1 else (s-p); return 'filled',dict(fill=int(T[f]),px=float(p),exit=int(T[last]),gross=float(gro/r),net=float((net-.7*pip)/r),row=f,stopped=sm is not None and last==sm)
MID={}
def levelrows(s,q,tend,d,ref):
    """walk back candle by candle from the end of leg 2 until one has the structural level as its midpoint extreme"""
    if s not in MID: MID[s]=np.fromfile(f'm1/{s}.bin','<f8').reshape(-1,5)
    A=MID[s]; c=tend; n=0
    b=int(np.searchsorted(A[:,0],tend+900000))
    while b>0 and n<1500:
        c=A[b-1,0]//900000*900000; a=int(np.searchsorted(A[:,0],c)); v=A[a:b,3].min() if d==1 else A[a:b,2].max(); n+=1
        if abs(v-ref)<1e-7: return q[a:b]
        b=a
    return None
def study(sym,buf,doc,G,mode='D'):
    done=set(); busy=0; F=collections.Counter(); R={}
    for g in G:
        if g['key'] in done: F['second signal of a planned setup']+=1; continue
        o=order(g,buf,sym,mode=mode)
        if o is None: F['no order']+=1; continue
        if doc and o[3] is None: F['no liquidity target at 10-20R']+=1; continue
        done.add(g['key']); F['orders']+=1; at=g['t']+60000
        if at<busy: F['skipped, position open']+=1; continue
        st,x=trade(sym,g['d'],at,*o,doc); F[st]+=1
        if x: busy=x['exit']; R[sym,int(g['key'][1]),g['d']]=dict(x,order=at,sig=g['it'],lim=o[0],stop=o[1],scalp=g['scalp'],run=g['run'],opt=g['opt'],end=x['exit'])
    return R,F
FX=['EURUSD','GBPUSD','USDJPY','USDCAD','GBPNZD','AUDUSD','NZDUSD','USDCHF','EURJPY','GBPJPY','EURGBP']
def main():
    EV={}; 
    for s in FX+['XAUUSD']:
        a,pl=events(s); EV[s]=[g for g in a if s not in OLDP or g['t']>=Y]
        # the plan printed by the Pine research copy on real prices against this program
        seen=set(); mine={}
        for g in a:
            if g['key'] in seen: continue
            o=order(g,1,s,pip=None if s!='XAUUSD' else TK(s))
            if o and o[3] is not None: seen.add(g['key']); mine.setdefault((g['t'],g['it'],g['d']),[]).append(o)
        for k in set(mine)|set(pl):
            A,B=mine.get(k),pl.get(k); chk('Pine plan',s,str(k),'entry, stop, 3R and final target',str(A),str(B),A is not None and B is not None and len(A)==len(B) and all(abs(x-y)<=1.01*TK(s) for u,v in zip(sorted(A),sorted(B)) for x,y in zip(u,v)))
    for nm,syms,buf in(('fx_primary',FX,1),('gold',['XAUUSD'],5)):
        for ex in('doc','3R'):
            mine={};F=collections.Counter()
            for s in syms: a,b=study(s,buf,ex=='doc',EV[s]); mine.update(a); F.update(b)
            rows=list(csv.DictReader(open(f'out/trades_{nm}_{ex}.csv'))); theirs={}
            for r in rows:
                k=(r['symbol'],int(r['leg2_end_ms']),int(r['direction'])); chk('duplicates',nm+' '+ex,str(k),'trade appears once',False,k in theirs); theirs[k]=r
            for k in set(mine)|set(theirs):
                A,B=mine.get(k),theirs.get(k); run=nm+' '+ex+(' '+A['run'] if A else '')
                if not chk('missing or extra',run,str(k),'trade exists in both',A is not None,B is not None): continue
                for f,x,y in(('signal time',A['sig'],int(B['signal_ms'])),('order time',A['order'],int(B['order_ms'])),('fill time',A['fill'],int(B['fill_ms'])),('limit price',A['lim'],float(B['limit'])),('fill price',A['px'],float(B['fill_price'])),('stop price',A['stop'],float(B['stop'])),('exit time',A['exit'],int(B['exit_ms'])),('gross R',A['gross'],float(B['gross_r'])),('net R',A['net'],float(B['net_r']))): chk('trade',run,str(k),f,x,y)
                q=quote(k[0]); i=A['row']; lo,hi=(q[i,7],q[i,6]) if k[2]==1 else (q[i,3],q[i,2]); chk('executable price',run,str(k),'fill price inside the ask (long) or bid (short) range of that minute',True,bool(lo-1e-9<=float(B['fill_price'])<=hi+1e-9))
                j=int(np.searchsorted(q[:,0],int(B['order_ms']))); chk('stop at placement',run,str(k),'stop not yet reached on the exit side',True,bool(q[j,1]>float(B['stop']) if k[2]==1 else q[j,5]<float(B['stop']))); chk('stop at placement',run,str(k),'stop on the right side of the entry',True,(float(B['limit'])-float(B['stop']))*k[2]>0)
                e=int(np.searchsorted(q[:,0],int(B['exit_ms']))); 
                if A['stopped']: chk('stop trigger',run,str(k),'bid (long) or ask (short) reached the stop in the exit minute',True,bool(q[e,3]<=A['stop'] if k[2]==1 else q[e,6]>=A['stop']))
                chk('session',run,str(k),'window at fill',session(A['fill']),B['fill_session'])
                chk('exclusion',run,str(k),'exposed data not used',False,k[0] in OLDP and int(B['fill_ms'])<Y)
            fn=json.load(open(f'out/funnel_{nm}_{ex}.json'))
            for z in('orders','filled','unfilled','past stop','skipped, position open','second signal of a planned setup')+(('no liquidity target at 10-20R',) if ex=='doc' else ()): chk('counts',nm+' '+ex,'all',z,F[z],fn.get(z,0))
            if nm!='gold':     # gaps
                g=json.load(open('out/res_gap.json'))['gap'][ex]; L={(a,b,c):(h,w) for a,b,c,h,w in g['list']}; ZT={}
                for s in syms:
                    for f in glob.glob(f'ev2/{s}.15_1.p.*.json'):
                        a,b=[int(v) for v in f.split('.')[-3:-1]]
                        for m in json.load(open(f))['alerts']:
                            m=m.split('|')
                            if m[1]=='ZONE' and a<int(m[2])<=b and(s not in OLDP or int(m[2])>=Y): k=(s,int(m[-3]),int(m[7])); ZT[k]=min(ZT.get(k,9e18),int(m[2]))
                for k,A in mine.items():
                    T=quote(k[0])[:,0]; w=np.nonzero(T[1:]-T[:-1]>4*DAY)[0]; G=[(T[i],T[i+1]) for i in w if T[i+1]>=1609459200000]; c=ZT.get(k,A['sig']); h=(int(any(A['fill']<=y and A['exit']>=y for x,y in G)),int(any(y<=c<y+14*DAY for x,y in G)))
                    chk('data gap',nm+' '+ex,str(k),'held across a gap, confirmed within 14 days after one',str(h),str(tuple(L.get(k,(0,0)))))
    # sessions: every zone and every trade
    IT=json.load(open('out/ses_items.json')); ZO={}; ZC={}
    for s in FX+['XAUUSD']:
        if s not in MID: MID[s]=np.fromfile(f'm1/{s}.bin','<f8').reshape(-1,5)
        A=MID[s]; c=(A[:,0]//900000).astype(int); cut=[0]+[i for i in (np.nonzero(c[1:]!=c[:-1])[0]+1)]+[len(c)]; times=[int(c[i])*900000 for i in cut[:-1]]; his=[]; los=[]
        hh,ll=A[:,2],A[:,3]
        for u,v in zip(cut,cut[1:]): his.append(hh[u:v].max()); los.append(ll[u:v].min())
        at={t:i for i,t in enumerate(times)}
        for f in glob.glob(f'ev2/{s}.15_1.p.*.json'):
            a,b=[int(v) for v in f.split('.')[-3:-1]]
            for m in json.load(open(f))['alerts']:
                m=m.split('|')
                if m[1]!='ZONE' or not a<int(m[2])<=b or(s in OLDP and int(m[2])<Y): continue
                k=(s,int(m[-3]),int(m[7])); ZC[k]=min(ZC.get(k,9e18),int(m[2]))
                if k in ZO: continue
                on,of,gs,ge_=[num(v) for v in m[9:13]]; i=at.get(k[1]); ZO[k]=None
                for j in range(i,max(-1,i-1500),-1):
                    if on is not None: ok=abs((his if k[2]==1 else los)[j]-on)<1e-7 and abs((los if k[2]==1 else his)[j]-of)<1e-7
                    else: ok=j+2<=i and abs((his if k[2]==1 else los)[j]-ge_)<1e-7 and abs((los if k[2]==1 else his)[j+2]-gs)<1e-7
                    if ok: ZO[k]=times[j]; break
    ob={(a,b,c):r for a,b,c,*r in IT['zones']}
    for k in set(ZO)|set(ob): e=[ZO.get(k),ZC.get(k),session(ZO[k]) if ZO.get(k) else 'not found',session(ZC[k]) if k in ZC else None]; chk('zone origin and session',k[0],str(k),'origin time, confirmation time and their windows',str(e),str([None if v is None else int(v) if not isinstance(v,str) else v for v in ob.get(k,[])]))
    for nm,syms,buf in(('fx',FX,1),('gold',['XAUUSD'],5)):
        for ex in('doc','3R'):
            M_={}
            for s in syms: M_.update(study(s,buf,ex=='doc',EV[s])[0])
            tb={(c,d,e):w for a,b,c,d,e,*w in IT['trades'] if a==nm and b==ex}
            for k in set(M_)|set(tb): A=M_.get(k); chk('trade sessions',nm+' '+ex,str(k),'windows of origin, confirmation, signal and fill',str([session(ZO[k]) if ZO[k] else 'not found',session(ZC[k]),session(A['sig']),session(A['fill'])]) if A else 'no trade',str(tb.get(k)))
    # spread events
    SP=collections.defaultdict(dict)
    for r in json.load(open('out/spread_events.json')): SP[r[3],r[0]=='XAUUSD'][r[0],r[1],r[2]]=(r[4],r[5] if len(r)>5 else None)
    for (buf,au),obs in SP.items():
        mine={}
        for s in(['XAUUSD'] if au else FX):
            q=quote(s); T=q[:,0]; seen=set()
            for g in EV[s]:
                if g['scalp'] or g['key'] in seen: continue
                o=order(g,buf,s)
                if o is None: continue
                seen.add(g['key']); d=g['d']; k=(s,int(g['key'][1]),d); w=levelrows(s,q,k[1],d,g['ref'])
                if w is None: mine[k]=('nolevel',None); continue
                st=w[:,3].min()-buf*P(s) if d==1 else w[:,2].max()+buf*P(s); i,z=[int(v) for v in np.searchsorted(T,[g['t']+60000,g['t']+60000+DAY])]
                if i>=z: mine[k]=('unfilled',None); continue
                if (q[i,1]<=st if d==1 else q[i,1]>=st): mine[k]=('invalid_bid',None); continue
                if d==-1 and q[i,5]>=st: mine[k]=('invalid_spread',None); continue
                f=hit(q[:,7],le,o[0],i,z) if d==1 else hit(q[:,2],ge,o[0],i,z)
                if f is None: mine[k]=('unfilled',None); continue
                p=min(o[0],q[f,5]) if d==1 else max(o[0],q[f,1]); m=int(np.searchsorted(T,T[f]+120*DAY)); r=abs(p-st)
                h=hit(q[:,3],le,st,f,m) if d==1 else hit(q[:,6],ge,st,f,m); lim=m if h is None else h; t=hit(q[:,2],ge,p+3*r,f+1,lim) if d==1 else hit(q[:,7],le,p-3*r,f+1,lim)
                if h is None or t is not None: mine[k]=('not stopped',None); continue
                lab='stopped'
                if d==-1 and q[h,2]<st: v=int(np.searchsorted(T,T[h]+DAY)); lab='spread only, never within 24h' if hit(q[:,2],ge,st,h,v) is None else 'spread only'
                mine[k]=(lab,int(T[h]))
        for k in set(mine)|set(obs): chk('spread event',f'buffer {buf}',str(k),'status and minute of the stop',str(mine.get(k)),str(obs.get(k)))
    with open('out/discrepancies.csv','w',newline='') as h: c=csv.writer(h); c.writerow(['area','run','trade','field','expected (second program)','observed (study)','resolution']); c.writerows(x+[''] for x in X)
    A=collections.Counter(); B=collections.Counter(x[0] for x in X)
    for (a,_),n in CK.items(): A[a]+=n
    json.dump(dict(checks={f'{a}|{b}':n for (a,b),n in CK.items()},bad=dict(B)),open('out/recon2.json','w'),indent=0)
    for a,n in A.items(): print(f'{a:22} comparisons {n:8} differences {B[a]}')
    print('TOTAL',sum(A.values()),'differences',len(X))
if __name__=='__main__': main()
