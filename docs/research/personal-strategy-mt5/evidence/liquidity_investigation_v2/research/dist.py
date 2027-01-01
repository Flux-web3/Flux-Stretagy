"""distances, attraction and memory. python3 dist.py TF SYMS"""
import sys,json,simx as X,numpy as np,collections
R=X.R; DAY=X.DAY; CATS=['EQC','EQ','SW','PD','PWM','W52','HTF','SES','OPEN']; BANDS=(0,.25,.5,1.,1.5,2.,3.,10.)
def reach(q,j,m,p,up):
    """first row where the midpoint trades beyond p"""
    hi=(q[j:m,2]+q[j:m,6])/2; lo=(q[j:m,3]+q[j:m,7])/2; w=np.flatnonzero(hi>p if up else lo<p); return j+int(w[0]) if len(w) else None
def main(tfs,S,buf):
    row=[]; att=[]; near=[]
    for s in S:
        G=X.prep(s,tfs,buf); q=R.quote(s); T=q[:,0]; pip=R.P(s); seen=set()
        for g in G:
            if g['plan'] is None or g['key'] in seen: continue
            seen.add(g['key']); e,st,t1,fin=g['plan']; d=g['d']; r=g['r']; at=g['t']+60000; j=int(np.searchsorted(T,at)); m=int(np.searchsorted(T,at+DAY)); m5=int(np.searchsorted(T,at+5*DAY)); 
            if j>=len(T): continue
            px=(q[j,1]+q[j,5])/2; base=dict(sym=s,d=d,t=g['t'],r=r/pip,fin=None if fin is None else d*(fin-e)/r)
            for mem in('store','full'):
                c,x,p=g[mem+'_st']; ct,xt,pt=g[mem+'_tg']; b=dict(base,mem=mem)
                for k in CATS:
                    b['st_'+k]=float(x[c==k].min()) if (c==k).any() else None; b['tg_'+k]=float(xt[ct==k].min()) if (ct==k).any() else None
                row.append(b)
            if m5<=j+60: continue
            c,x,p=g['full_st']
            for k in CATS:
                w=(c==k)&(d*(px-p)>0)
                if not w.any(): continue
                i=np.argmin(x[w]); P=p[w][i]; mir=2*px-P; dist=d*(px-P)
                a=reach(q,j,m5,P,d==-1); b=reach(q,j,m5,mir,d==1); att.append(dict(sym=s,d=d,k=k,t=g['t'],x=float(x[w][i]),dr=dist/r,h24=a is not None and a<m,h5=a is not None,m24=b is not None and b<m,m5=b is not None))
    return row,att
if __name__=='__main__':
    tfs=sys.argv[1]; S=sys.argv[2].split(',') if len(sys.argv)>2 else R.FX; from multiprocessing import Pool
    bf=5 if S==['XAUUSD'] else 1
    with Pool(4) as p: Z=p.starmap(main,[(tfs,[s],bf) for s in S])
    row=[x for z in Z for x in z[0]]; att=[x for z in Z for x in z[1]]; tag='gold' if S==['XAUUSD'] else tfs; json.dump(dict(row=row,att=att),open(X.HERE+f'out/dist_{tag}.json','w'))
    for mem in('store','full'):
        M=[r for r in row if r['mem']==mem]; print(tag,mem,'orders considered',len(M))
        for k in CATS:
            v=np.array([r['st_'+k] if r['st_'+k] is not None else 1e9 for r in M]); u=np.array([r['tg_'+k] if r['tg_'+k] is not None else 1e9 for r in M]); print('%5s'%k,'stop side cum%',[round(100*np.mean(v<=b)) for b in BANDS],'any',round(100*np.mean(v<1e8)),'| target side nearer than 1,3,10,20R',[round(100*np.mean(u<b)) for b in(1,3,10,20)])
    print('attraction: nearest level, distance from price 0-20R')
    for k in CATS:
        for a,b in((0,2),(2,5),(5,10),(10,30)):
            z=[x for x in att if x['k']==k and a<=x['dr']<b]
            if len(z)>=30: print(k,f'{a}-{b}R',len(z),'24h %.0f vs mirror %.0f | 5d %.0f vs %.0f'%tuple(100*np.mean([x[f] for x in z]) for f in('h24','m24','h5','m5')))
