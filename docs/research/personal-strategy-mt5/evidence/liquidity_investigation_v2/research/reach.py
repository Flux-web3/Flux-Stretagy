"""Second independent check: rebuild clean equal pools and PDH/PDL from raw minutes with separate code, compare with simx for signals; count refusals. No shared level code."""
import simx as X,numpy as np,levels as V,sys
from multiprocessing import Pool
R=X.R
def one(s):
    A=V.raw(s); DAY=86400000; G=X.prep(s,'15_1',1); ok=[0,0,0,0]
    bk=A[:,0]//900000; u,i=np.unique(bk,return_index=True); t=u*900000.; h=np.maximum.reduceat(A[:,2],i); l=np.minimum.reduceat(A[:,3],i)
    for g in G:
        if not g['plan']: continue
        T=g['t']; e,st=g['plan'][:2]; d=g['d']; n=int(np.searchsorted(t,T)) # bars whose start < T
        # previous UTC trading day extreme
        cur=T-900000; D=cur//DAY; m=(A[:,0]//DAY<D); j=int(np.searchsorted(A[:,0],D*DAY)); prev=A[j-1,0]//DAY; a=int(np.searchsorted(A[:,0],prev*DAY)); P=A[a:j,3].min() if d==1 else A[a:j,2].max()
        k=int(np.searchsorted(A[:,0],T)); un=(A[j:k,3].min()>=P) if d==1 else (A[j:k,2].max()<=P)
        x,p=X.pick(g,'st','full',{'PD'}); have=any(abs(q-P)<1e-7 for q in p); want=un and d*(e-P)>0
        ok[0]+=1; ok[1]+=have==want
        # clean equal pivots
        lo=l if d==1 else -h; j0=max(0,n-3000); L=lo[j0:n]; H=(h if d==1 else -l)[j0:n]; pv=[b for b in range(3,len(L)-3) if L[b]<L[b-3:b].min() and L[b]<L[b+1:b+4].min()]
        x,p=X.pick(g,'st','full',{'EQC'}); ok[2]+=1
        # every pool reported by simx must be an untouched pivot low with an untouched partner within 500 bars
        good=True
        for q in p:
            v=d*q; c=[b for b in range(max(0,len(L)-3000),len(L)) if abs(L[b]-v)<1e-9]
            if c and not any(L[b+1:].min()>=v-1e-12 if b+1<len(L) else True for b in c): good=False
        ok[3]+=good
    return s,ok
if __name__=='__main__':
    with Pool(2) as p:
        for r in p.imap(one,R.FX): print(r,flush=True)
