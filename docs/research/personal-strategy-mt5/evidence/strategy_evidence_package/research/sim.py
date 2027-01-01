"""Order simulator on bid/ask minutes, same conventions as the previous study.
Long: buys at ask, exits at bid. Short: the reverse. Stop first when stop and target share a minute. No target in the fill minute."""
import numpy as np, json, glob, os, functools
DAY=864e5
PIP=lambda s:.1 if s=='XAUUSD' else .01 if s.endswith('JPY') else .0001
COST={'fx':dict(comm=.7,slip=.2,sp=0.),'fxs':dict(comm=.7,slip=1.,sp=.3),'au':dict(comm=.7,slip=.5,sp=0.),'aus':dict(comm=.7,slip=2.,sp=1.)}  # in pips (gold pip = $0.10)
class Q:
    def __init__(s,a): s.t=a[:,0]; s.b=a[:,1:5]; s.a=a[:,5:9]
    def side(s,d,sp=0.):  # entry side (ohlc), exit side, as if long: multiply by d
        e,x=(s.a,s.b) if d==1 else (s.b,s.a)
        f=lambda q:(q if d==1 else -q[:,[0,2,1,3]])
        return f(e),f(x)
@functools.lru_cache(None)
def quotes(sym): return Q(np.load(f'm1/{sym}_q.npy',mmap_mode='r'))
def first(m): 
    i=int(np.argmax(m)) if len(m) else 0; return i if len(m) and m[i] else None
def fill(q,d,place,entry,stop,exp=DAY,sp=0.):
    """returns (index, price) or a reason. Prices handled as d*price so that long logic serves both."""
    e,x=q._e[d]; i=np.searchsorted(q.t,place); j=np.searchsorted(q.t,place+exp); en,st=d*entry,d*stop
    if i>=len(q.t) or i==j: return 'nodata'
    if x[i,0]-sp<=st: return 'past stop'
    k=first(e[i:j,2]+0<=en)
    return 'unfilled' if k is None else (i+k,min(en,e[i+k,0]))
def prep(q): q._e={d:q.side(d) for d in(1,-1)}; return q
def manage(q,d,i,px,stop,tp1,final,c,pip,maxd=120*DAY,half=True):
    """net and gross R for: half at tp1, rest at final or stop. final None = everything at tp1."""
    e,x=q._e[d]; st=d*stop; j=np.searchsorted(q.t,q.t[i]+maxd); risk=abs(d*px*1-st) if False else px-st; lo=x[i:j,2]-c['sp']*pip; hi=x[i:j,1].copy()-c['sp']*pip; hi[0]=-1e18
    s=first(lo<=st); s=len(lo) if s is None else s
    def ex(t):
        k=first(hi[:s]>=t); return k
    def stopped(): 
        if s==len(lo): return x[i+s-1,3],0
        return min(st,x[i+s,0]-c['sp']*pip),c['slip']*pip
    legs=[(1.,final if final is not None else tp1)] if not half or final is None else [(.5,tp1),(.5,final)]
    g=n=0.; last=0
    for w,t in legs:
        k=ex(d*t)
        if k is None: p,sl=stopped(); last=max(last,min(s,len(lo)-1))
        else: p,sl=d*t,0; last=max(last,k)
        g+=w*(p-px); n+=w*(p-sl-px)
    return g/risk,(n-c['comm']*pip)/risk,i+last
def race(q,d,i,px,stop,ks=(1,2,3,5,10),maxd=120*DAY):
    e,x=q._e[d]; st=d*stop; r=px-st; j=np.searchsorted(q.t,q.t[i]+maxd); lo=x[i:j,2]; hi=x[i:j,1].copy(); hi[0]=-1e18; s=first(lo<=st); s=len(lo) if s is None else s
    h=hi[:s].max() if s else px; mfe=max(0.,(h-px)/r); t3=first(hi[:s]>=px+3*r); e3=s if t3 is None else t3+1; mae=max(0.,min(1.,(px-lo[:max(e3,1)].min())/r))
    return [mfe>=k for k in ks],mfe,mae
