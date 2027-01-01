"""per signal: plan prices and all untouched levels, both sides. python3 data.py TF GROUP"""
import sys,os,pickle,json,glob,numpy as np,levels as V,validate as W
os.chdir(V.LAB); import recon2 as R
OUT='/tmp/claude-0/s/455726357394/scratchpad/liq/out/'
def full(sym,tf):
    """levels never forgotten: list of (price,dir,kind,origin,created,first bar that trades beyond)"""
    A=V.raw(sym); st=int(1672531200000-400*V.DAY) if sym!='XAUUSD' else int(A[0,0]); return V.lifetimes(sym,tf,st,int(A[-1,0])+60000)
def main(sym,tfs,tag):
    tf=int(tfs.split('_')[0]); G,_=R.events(sym,tfs,tag); G=[g for g in G if sym not in R.OLDP or g['t']>=R.Y]; o=[]
    if not G: return 0
    F=full(sym,tf); fp=np.array([x[0] for x in F]); fd=np.array([x[1] for x in F]); fc=np.array([x[4] for x in F]); fx=np.array([x[5] for x in F]); by={}
    for g in G: by.setdefault(g['run'],[]).append(g)
    for run,gs in by.items():
        z=int(run.split('.')[-2]); t,S,_=V.build(sym,tf,W.START.get((sym,z,tf)) or int(run.split('.')[-3]),z,keep=True)
        for g in gs:
            i=int(np.searchsorted(t,g['t']-tf*60000)); assert t[i]==g['t']-tf*60000; h=dict(g); h['store']=[tuple(x[:3])+(x[4],x[5]) for x in S[i]]
            m=(fc<=t[i])&(fx>t[i]); h['full']=[F[k][:5] for k in np.flatnonzero(m)]; h['store']=[x for x in h['store'] if x[1]!=0]+[x for x in h['full'] if x[2]=='Clean' or x[1]==0]; o.append(h)
    pickle.dump(o,open(OUT+f'sig_{sym}_{tfs}.pkl','wb')); return len(o)
if __name__=='__main__':
    from multiprocessing import Pool
    tfs=sys.argv[1]; tag=sys.argv[2]; SY=sys.argv[3].split(',') if len(sys.argv)>3 else R.FX+(['XAUUSD'] if tfs=='15_1' else [])
    with Pool(4) as p: print(tfs,dict(zip(SY,p.starmap(main,[(s,tfs,tag) for s in SY],1))))
