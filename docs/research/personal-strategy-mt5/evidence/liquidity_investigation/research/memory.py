"""How many first takes of important (anchor) levels did the store miss because the level had been forgotten or never existed? Main-test windows, 15m."""
import levels as V,validate as W,json,glob,os,collections,sys,numpy as np
from multiprocessing import Pool
AN=('Intermediate','Long-term','PD','PW','PM','52')
def one(a):
    s,f=a; b=f.split('.'); x,z=int(b[3]),int(b[4]); st=W.START[s,z,15]; t,S,B=V.build(s,15,st,z,keep=True); h,l=B[2],B[3]
    F=[k for k in LT[s] if k[2].startswith(AN) and x<=k[5]<z]; C=collections.Counter(); age=[]
    for p,d,kind,org,cr,tx in F:
        i=int(np.searchsorted(t,tx)); 
        if i<1 or i>=len(t) or t[i]!=tx: continue
        have=any(abs(y[0]-p)<1e-9 and y[1]==d and y[2]==kind for y in S[i-1]) or cr==tx
        g=kind.split()[0]; g=g[:2] if g[0]=='P' else g[:2] if g[0]=='5' else g; C[g,'seen' if have else 'missed']+=1
    act=[len(q) for q in S]; return C
LT={}
def load(s):
    A=V.raw(s); return s,V.lifetimes(s,15,int(1672531200000-400*V.DAY),int(A[-1,0])+60000)
if __name__=='__main__':
    import recon2 as R
    with Pool(4) as p: LT.update(p.map(load,R.FX,1))
    J=[(s,os.path.basename(f)) for s in R.FX for f in sorted(glob.glob(V.LAB+f'ev2/{s}.15_1.p.*.json')) if int(f.split('.')[-3])>=(R.Y if s in R.OLDP else 0)]
    with Pool(4) as p: C=sum(p.map(one,J,2),collections.Counter())
    o={}
    for g in('Intermediate','Long-term','PD','PW','PM','52'): a,b=C[g,'seen'],C[g,'missed']; o[g]=(a,b); print(g,'levels taken',a+b,'missed',b,'%.0f%%'%(100*b/max(1,a+b)))
    json.dump(o,open('out/memory.json','w'))
