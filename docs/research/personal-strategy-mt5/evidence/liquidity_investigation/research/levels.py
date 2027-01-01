"""Rebuilds the liquidity store of the research copy from raw candles, with category names and both sides. Read-only towards ../lab.
Used only to describe the finished experiment. No Pine run."""
import sys,json,glob,os,datetime as D,zoneinfo,numpy as np
LAB='/tmp/claude-0/s/455726357394/scratchpad/lab/'; sys.path.insert(0,LAB)
DAY=86400000; UTC=D.timezone.utc
_M={}
def raw(s):
    if s not in _M: _M[s]=np.fromfile(LAB+f'm1/{s}.bin','<f8').reshape(-1,5)
    return _M[s]
def agg(A,key):
    i=np.flatnonzero(np.r_[True,key[1:]!=key[:-1]]); e=np.r_[i[1:],len(A)]-1
    return np.c_[key[i],A[i,1],np.maximum.reduceat(A[:,2],i),np.minimum.reduceat(A[:,3],i),A[e,4]]
def keyof(t,q):
    if q=='W': return (t-4*DAY)//(7*DAY)*(7*DAY)+4*DAY          # Monday 00:00 UTC
    if q=='M':
        d=(t//DAY).astype('datetime64[D]') if isinstance(t,np.ndarray) else None; return d.astype('datetime64[M]').astype('datetime64[ms]').astype('int64').astype(float)
    z={'D':DAY}.get(q) or int(q)*60000; return t//z*z
def pivot(x,n,sign):
    """Pine: strict on the left, not beaten on the right (checked against the runtime)"""
    y=x*sign; L=len(y); ok=np.zeros(L,bool)
    if L<2*n+1: return ok
    w=np.lib.stride_tricks.sliding_window_view(y,n); c=np.arange(n,L-n); ok[c]=PIV(y[c],w[c-n].max(1),w[c+1].max(1)); return ok
PIV=lambda c,l,r:(c>l)&(c>=r)
def sessions(t,mins):
    """contained-in-session flags for Asia (source value 00-09 Tokyo), London, New York; days 1234567"""
    out=[]
    for tz,a,b in(('Asia/Tokyo',0,540),('Europe/London',480,1020),('America/New_York',480,1020)):
        z=zoneinfo.ZoneInfo(tz); days={}; o=np.empty(len(t))
        h=(t//3600000).astype('int64'); u,inv=np.unique(h,return_inverse=True)
        off=np.array([D.datetime.fromtimestamp(int(k)*3600,z).utcoffset().total_seconds()/60 for k in u])[inv]
        m=((t/60000+off)%1440); out.append((m>=a)&(m+mins<=b))
    return out
def build(sym,tf,start,end,cap=150,keep=False,hist=30,w52=False):
    # hist: days of 4h, daily and weekly candles before the start (30 in the finished experiment, measured with diag2.pine); w52: 52-week levels, never present there
    """yields per closed bar the store AFTER consumption: list of [price,dir,kind,state,origin_ms,created_ms]; returns bars and a function at(t)"""
    A=raw(sym); lo=np.searchsorted(A[:,0],start-430*DAY); hi=np.searchsorted(A[:,0],end); A=A[lo:hi]
    B=agg(A,keyof(A[:,0],str(tf))); B=B[B[:,0]>=start]; t,o,h,l,c=B.T; n=len(t); add=[[] for _ in range(n)]
    ph,pl=pivot(h,3,1),pivot(l,3,-1); tr=np.maximum(h-l,np.maximum(abs(h-np.r_[np.nan,c[:-1]]),abs(l-np.r_[np.nan,c[:-1]]))); tr[0]=h[0]-l[0]
    atr=np.full(n,np.nan)
    if n>14:
        atr[13]=tr[:14].mean()
        for i in range(14,n): atr[i]=(atr[i-1]*13+tr[i])/14
    # HTF pivots; the value of an HTF bar becomes visible on the first chart bar of the NEXT HTF bar (offset 1 + lookahead)
    H=[]
    for sl,q in enumerate(('240','D','W')):
        if q=='240' and int(tf)>=240: continue
        G=agg(A,keyof(A[:,0],q)); G=G[G[:,0]>=start-hist*DAY]; K=G[:,0]
        for col,sg in((2,1),(3,-1)):
            for i in np.flatnonzero(pivot(G[:,col],3,sg)):
                j=i+5                                       # confirmed on bar i+3, visible from bar i+5 in the runtime used
                if j<len(K): H.append((K[j],sl,sg,G[i,col],K[i],q))
    H.sort(key=lambda x:(x[0],x[1],-x[2])); hp=0; last={}
    P={q:agg(A,keyof(A[:,0],q)) for q in 'DWM'}
    S=sessions(t,int(tf)); S.append(S[1]&S[2]); NM=('Asia','London','New York','London / NY Overlap'); run=[None]*4
    store=[]; piv=[]; snaps=[]; nid=0
    kd={q:keyof(t,q) for q in 'DWM'}
    def put(p,d,k,org):
        nonlocal nid; store.append([p,d,k,0,org,t[i],nid]); nid+=1
        if len(store)>cap: store.pop(0)
    for i in range(n):
        j=i-3
        if j>=3 and (ph[j]!=pl[j]):
            sg=1 if ph[j] else -1; p=h[j] if ph[j] else l[j]; tol=atr[j]*.1; m=None
            piv.append((sg,j,p))
            if len(piv)>1 and tol==tol:
                for s2,b2,p2 in reversed(piv[:-1]):
                    if j-b2>500: break
                    if s2==sg and abs(p-p2)<=tol: m=(p2,b2); break
            if m:
                q=(p+m[0])/2; k='Equal High' if sg==1 else 'Equal Low'
                if not any(x[2]==k and x[3]==0 and abs(x[0]-q)<=tol for x in store): put(q,sg,k,t[j]); store[-1].append((t[m[1]],m[0],t[j],p))
        # HTF slots: only the latest pivot per slot and side is visible
        vis={}
        while hp<len(H) and H[hp][0]<=t[i]: vis[H[hp][1],H[hp][2]]=H[hp]; hp+=1
        for sl in(0,1,2):
            for sg in(1,-1):
                if (sl,sg) in vis: x=vis[sl,sg]; put(x[3],sg,f"HTF {x[5]} {'High' if sg==1 else 'Low'}",x[4])
        for L_,k in((20,'Intermediate'),(50,'Long-term')):
            j=i-L_
            if j>=L_:
                w=slice(j-L_,j); r=slice(j+1,i+1)
                if PIV(h[j],h[w].max(),h[r].max()): put(h[j],1,k+' High',t[j])
                if PIV(-l[j],(-l[w]).max(),(-l[r]).max()): put(l[j],-1,k+' Low',t[j])
        for q,a,b in(('D','PDH','PDL'),('W','PWH','PWL'),('M','PMH','PML')):
            if i==0 or kd[q][i]!=kd[q][i-1]:
                g=np.searchsorted(P[q][:,0],kd[q][i])-1
                if g>=0: put(P[q][g,2],1,a,P[q][g,0]); put(P[q][g,3],-1,b,P[q][g,0])
        if w52 and (i==0 or kd['W'][i]!=kd['W'][i-1]):
            g=np.searchsorted(P['W'][:,0],kd['W'][i])
            if g>=52: put(P['W'][g-52:g,2].max(),1,'52WH',P['W'][g-52,0]); put(P['W'][g-52:g,3].min(),-1,'52WL',P['W'][g-52,0])
        for z in range(4):
            on=S[z][i]; was=i>0 and S[z][i-1]
            if on and not was: run[z]=[h[i],l[i],t[i]]; put(o[i],0,NM[z]+' Open',t[i])
            elif on and run[z]: run[z][0]=max(run[z][0],h[i]); run[z][1]=min(run[z][1],l[i])
            if was and not on and run[z]: put(run[z][0],1,NM[z]+' High',run[z][2]); put(run[z][1],-1,NM[z]+' Low',run[z][2]); run[z]=None
        for x in store:
            if x[3]: continue
            p,d=x[0],x[1]
            if d==1: hit=h[i]>p
            elif d==-1: hit=l[i]<p
            else: hit=(h[i]>p) or (l[i]<p)
            if hit: x[3]=1
        if keep: snaps.append([list(x) for x in store if x[3]==0])
    return t,snaps,(t,o,h,l,c)

def lifetimes(sym,tf,start,end,hist=400,w52=True):
    # hist: days of 4h, daily and weekly candles before the start (30 in the finished experiment, measured with diag2.pine); w52: 52-week levels, never present there
    """yields per closed bar the store AFTER consumption: list of [price,dir,kind,state,origin_ms,created_ms]; returns bars and a function at(t)"""
    A=raw(sym); lo=np.searchsorted(A[:,0],start-430*DAY); hi=np.searchsorted(A[:,0],end); A=A[lo:hi]
    B=agg(A,keyof(A[:,0],str(tf))); B=B[B[:,0]>=start]; t,o,h,l,c=B.T; n=len(t); add=[[] for _ in range(n)]
    ph,pl=pivot(h,3,1),pivot(l,3,-1); tr=np.maximum(h-l,np.maximum(abs(h-np.r_[np.nan,c[:-1]]),abs(l-np.r_[np.nan,c[:-1]]))); tr[0]=h[0]-l[0]
    atr=np.full(n,np.nan)
    if n>14:
        atr[13]=tr[:14].mean()
        for i in range(14,n): atr[i]=(atr[i-1]*13+tr[i])/14
    # HTF pivots; the value of an HTF bar becomes visible on the first chart bar of the NEXT HTF bar (offset 1 + lookahead)
    H=[]
    for sl,q in enumerate(('240','D','W')):
        if q=='240' and int(tf)>=240: continue
        G=agg(A,keyof(A[:,0],q)); G=G[G[:,0]>=start-hist*DAY]; K=G[:,0]
        for col,sg in((2,1),(3,-1)):
            for i in np.flatnonzero(pivot(G[:,col],3,sg)):
                j=i+5                                       # confirmed on bar i+3, visible from bar i+5 in the runtime used
                if j<len(K): H.append((K[j],sl,sg,G[i,col],K[i],q))
    H.sort(key=lambda x:(x[0],x[1],-x[2])); hp=0; last={}
    P={q:agg(A,keyof(A[:,0],q)) for q in 'DWM'}
    S=sessions(t,int(tf)); S.append(S[1]&S[2]); NM=('Asia','London','New York','London / NY Overlap'); run=[None]*4
    done=[]; store=[]; piv=[]; snaps=[]; nid=0
    kd={q:keyof(t,q) for q in 'DWM'}
    def put(p,d,k,org):
        nonlocal nid; store.append([p,d,k,0,org,t[i],nid]); nid+=1
        pass
    for i in range(n):
        j=i-3
        if j>=3 and (ph[j]!=pl[j]):
            sg=1 if ph[j] else -1; p=h[j] if ph[j] else l[j]; tol=atr[j]*.1; m=None
            piv.append((sg,j,p))
            if len(piv)>1 and tol==tol:
                for s2,b2,p2 in reversed(piv[:-1]):
                    if j-b2>500: break
                    if s2==sg and abs(p-p2)<=tol: m=(p2,b2); break
            if m:
                q=(p+m[0])/2; k='Equal High' if sg==1 else 'Equal Low'
                if not any(x[2]==k and x[3]==0 and abs(x[0]-q)<=tol for x in store): put(q,sg,k,t[j]); store[-1].append((t[m[1]],m[0],t[j],p))
            for s2,b2,p2 in reversed(piv[:-1]):
                if j-b2>500 or tol!=tol: break
                if s2==sg and abs(p-p2)<=tol:
                    o2=max(p,p2) if sg==1 else min(p,p2)
                    if (h[b2+1:i+1].max()<=o2 if sg==1 else l[b2+1:i+1].min()>=o2) and not any(x[2]=='Clean' and x[1]==sg and x[0]==o2 for x in store): put(o2,sg,'Clean',t[b2])
                    break
        # HTF slots: only the latest pivot per slot and side is visible
        vis={}
        while hp<len(H) and H[hp][0]<=t[i]: vis[H[hp][1],H[hp][2]]=H[hp]; hp+=1
        for sl in(0,1,2):
            for sg in(1,-1):
                if (sl,sg) in vis: x=vis[sl,sg]; put(x[3],sg,f"HTF {x[5]} {'High' if sg==1 else 'Low'}",x[4])
        for L_,k in((20,'Intermediate'),(50,'Long-term')):
            j=i-L_
            if j>=L_:
                w=slice(j-L_,j); r=slice(j+1,i+1)
                if PIV(h[j],h[w].max(),h[r].max()): put(h[j],1,k+' High',t[j])
                if PIV(-l[j],(-l[w]).max(),(-l[r]).max()): put(l[j],-1,k+' Low',t[j])
        for q,a,b in(('D','PDH','PDL'),('W','PWH','PWL'),('M','PMH','PML')):
            if i==0 or kd[q][i]!=kd[q][i-1]:
                g=np.searchsorted(P[q][:,0],kd[q][i])-1
                if g>=0: put(P[q][g,2],1,a,P[q][g,0]); put(P[q][g,3],-1,b,P[q][g,0])
        if w52 and (i==0 or kd['W'][i]!=kd['W'][i-1]):
            g=np.searchsorted(P['W'][:,0],kd['W'][i])
            if g>=52: put(P['W'][g-52:g,2].max(),1,'52WH',P['W'][g-52,0]); put(P['W'][g-52:g,3].min(),-1,'52WL',P['W'][g-52,0])
        for z in range(4):
            on=S[z][i]; was=i>0 and S[z][i-1]
            if on and not was: run[z]=[h[i],l[i],t[i]]; put(o[i],0,NM[z]+' Open',t[i])
            elif on and run[z]: run[z][0]=max(run[z][0],h[i]); run[z][1]=min(run[z][1],l[i])
            if was and not on and run[z]: put(run[z][0],1,NM[z]+' High',run[z][2]); put(run[z][1],-1,NM[z]+' Low',run[z][2]); run[z]=None
        if store:
            keepers=[]
            for x in store:
                p,d=x[0],x[1]
                if (l[i]<=p<=h[i] and t[i]>x[4]) if d==0 else ((h[i]>p) if d==1 else (l[i]<p)): done.append((p,d,x[2],x[4],x[5],t[i]))
                else: keepers.append(x)
            store[:]=keepers
    return done+[(x[0],x[1],x[2],x[4],x[5],9e18) for x in store]
