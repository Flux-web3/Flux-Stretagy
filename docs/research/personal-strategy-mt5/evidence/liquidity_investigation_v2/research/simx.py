"""Re-sequences the recorded signals under experimental target and refusal readings. python3 simx.py TF SYMS NAME"""
import sys,os,pickle,json,collections,numpy as np
LAB='/tmp/claude-0/s/455726357394/scratchpad/lab/'; HERE='/tmp/claude-0/s/455726357394/scratchpad/liq/'; sys.path[:0]=[LAB,HERE]; os.chdir(LAB)
import recon2 as R
DAY=86400000; le,ge=np.less_equal,np.greater_equal; EPS=1e-6
def cat(k):
    if 'Open' in k: return 'OPEN'
    if k=='Clean': return 'EQC'
    if k.startswith('Equal'): return 'EQ'
    if k.startswith('HTF'): return 'HTF'
    if k.startswith(('Intermediate','Long-term')): return 'SW'
    if k in('PDH','PDL'): return 'PD'
    if k[:2] in('PW','PM'): return 'PWM'
    if k.startswith('52'): return 'W52'
    return 'SES'
SETS={'EQ':{'EQ'},'EQC':{'EQC'},'EQC+PD+SES+OPEN':{'EQC','PD','SES','OPEN'},'EQ+PD+SES+OPEN':{'EQ','PD','SES','OPEN'},'SW+PD+PWM':{'SW','PD','PWM','W52'},'ALL':{'EQ','HTF','SW','PD','PWM','W52','SES'},'ALL+OPEN':{'EQ','HTF','SW','PD','PWM','W52','SES','OPEN'},'SW':{'SW'},'PD':{'PD'},'PWM':{'PWM','W52'},'HTF':{'HTF'},'SES':{'SES'},'OPEN':{'OPEN'}}
def prep(sym,tfs,buf):
    """add plan and per-category distances"""
    G=pickle.load(open(HERE+f'out/sig_{sym}_{tfs}.pkl','rb')); o=[]
    for g in G:
        p=R.order(g,buf,sym); g['plan']=p
        if p:
            e,s,t1,fin=p; d=g['d']; r=abs(e-s); g['r']=r
            for mem in('store','full'):
                L=g[mem]; C=np.array([cat(x[2]) for x in L]); P=np.array([x[0] for x in L],float); D=np.array([x[1] for x in L])
                st=((D==-d)|(D==0))&(d*(e-P)>0); tg=((D==d)|(D==0))&(d*(P-e)>0)
                g[mem+'_st']=(C[st],d*(s-P[st])/r,P[st]); g[mem+'_tg']=(C[tg],d*(P[tg]-e)/r,P[tg])
        o.append(g)
    return o
def pick(g,side,mem,cs):
    c,x,p=g[f'{mem}_{side}']; m=np.isin(c,list(cs)); return x[m],p[m]
FM={}
def fill(sym,g,at):
    k=(sym,g['t'],g['it'],g['slot'],at,g['plan'][:2])
    if k in FM: return FM[k]
    e,s=g['plan'][:2]; d=g['d']; q=R.quote(sym); T=q[:,0]; n=len(q); i=int(np.searchsorted(T,at)); z=int(np.searchsorted(T,at+DAY)); r=None
    if i>=n or i==z: r=('nodata',None)
    elif (q[i,1]<=s) if d==1 else (q[i,5]>=s): r=('past stop',None)
    else:
        f=R.hit(q[:,7],le,e,i,z) if d==1 else R.hit(q[:,2],ge,e,i,z)
        if f is None: r=('unfilled',None)
        else:
            p=min(e,q[f,5]) if d==1 else max(e,q[f,1]); m=int(np.searchsorted(T,T[f]+120*DAY)); sm=R.hit(q[:,3],le,s,f,m) if d==1 else R.hit(q[:,6],ge,s,f,m); r=('filled',(f,p,m,sm))
    FM[k]=r; return r
def trade(sym,g,at,parts):
    st,x=fill(sym,g,at)
    if st!='filled': return st,None
    f,p,m,sm=x; e,s=g['plan'][:2]; d=g['d']; q=R.quote(sym); T=q[:,0]; pip=R.P(sym); slip=R.SLIP[sym=='XAUUSD']*pip; lim=m if sm is None else sm; gro=net=0.; last=0; got=[]; r=abs(p-s)
    for w,v in parts:
        k=R.hit(q[:,2],ge,v,f+1,lim) if d==1 else R.hit(q[:,7],le,v,f+1,lim); got.append(k is not None)
        if k is not None: px,c=v,0.
        elif sm is not None: k=sm; px=min(s,q[sm,1]) if d==1 else max(s,q[sm,5]); c=slip
        else: k=m-1; px=q[k,4] if d==1 else q[k,8]; c=0.
        last=max(last,k); y=d*(px-p); gro+=w*y; net+=w*(y-c)
    return 'filled',dict(sym=sym,d=d,fill=int(T[f]),exit=int(T[last]),gross=gro/r,net=(net-.7*pip)/r,spread=(q[f,5]-q[f,1])/r,stopped=sm is not None and last==sm,got=got,key=g['key'],risk=r/pip,g=g)
def parts_for(g,ex):
    e,s,t1,fin=g['plan']; d=g['d']; k=ex[0]
    if k=='T0': return None if fin is None else [(.5,t1),(.5,fin)]
    if k=='R3': return [(1.,t1)]
    if k=='T0F':   # existing rule, but levels never forgotten
        x,p=pick(g,'tg','full',SETS['ALL']); m=(x>=10-EPS)&(x<=20+EPS); return [(.5,t1),(.5,p[m][np.argmin(x[m])])] if m.any() else None
    x,p=pick(g,'tg',ex[3],SETS[ex[1]]); m=x>=ex[2]-EPS
    if not m.any(): return None
    v=p[m][np.argmin(x[m])]
    if k=='T1': return [(1.,v)]
    if k=='T2': return None if fin is None else [(.5,v),(.5,fin)]
def refused(g,rf):
    if rf is None: return False
    side,cs,lim,mem=rf; x,_=pick(g,side,mem,SETS[cs]); return bool((x<=lim+EPS).any()) if side=='st' else bool((x<lim-EPS).any())
def run(DATA,ex,rf=None,drop=False):
    F=collections.Counter(); out=[]
    for sym,G in DATA.items():
        done=set(); busy=0
        for g in G:
            F['signals']+=1
            if g['key'] in done: F['later signal of a used setup']+=1; continue
            if g['plan'] is None: F['no order']+=1; continue
            pr=parts_for(g,ex)
            if pr is None: F['no target']+=1; continue
            if refused(g,rf):
                F['refused']+=1
                if drop: done.add(g['key'])
                continue
            done.add(g['key']); F['orders']+=1; at=g['t']+60000
            if at<busy: F['position open']+=1; continue
            st,x=trade(sym,g,at,pr); F[st]+=1
            if x: busy=x['exit']; out.append(x)
    return out,F
RNG={}
def stats(tr,F=None,B=4000):
    n=len(tr); o=dict(n=n)
    if F: o.update(orders=F['orders'],refused=F['refused'],notarget=F['no target'],fillrate=100*F['filled']/max(1,F['orders']-F['position open']-F['nodata']))
    if not n: return o
    tr=sorted(tr,key=lambda x:x['fill']); v=np.array([x['net'] for x in tr]); gr=np.array([x['gross'] for x in tr]); c=np.cumsum(np.r_[0,v]); w=np.array([x['fill']//(7*DAY) for x in tr]); U,ix=np.unique(w,return_inverse=True); a=np.bincount(ix,v); k=np.bincount(ix)
    z=np.random.default_rng(7).integers(0,len(U),(B,len(U))); q=a[z].sum(1)/k[z].sum(1)
    o.update(net=v.mean(),gross=gr.mean(),lo=np.percentile(q,2.5) if len(U)>2 else None,hi=np.percentile(q,97.5) if len(U)>2 else None,tot=v.sum(),dd=(np.maximum.accumulate(c)-c).max(),pf=v[v>0].sum()/max(1e-9,-v[v<0].sum()),win=100*(v>0).mean(),stopped=100*np.mean([x['stopped'] for x in tr]),t1=100*np.mean([x['got'][0] for x in tr]),t2=100*np.mean([x['got'][-1] for x in tr]),cost=(gr-v).mean(),spread=np.mean([x['spread'] for x in tr]))
    return {k:(float(x) if x is not None else None) for k,x in o.items()}
if __name__=='__main__':
    DATA={s:prep(s,'15_1',1 if s!='XAUUSD' else 5) for s in sys.argv[1].split(',')}
    for ex in('T0','R3'):
        t,F=run(DATA,(ex,)); print(ex,{k:(round(v,3) if v is not None else v) for k,v in stats(t,F).items()},dict(F))
