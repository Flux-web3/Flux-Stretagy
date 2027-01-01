"""Find illustrations of structure on USDCHF 15m. No trades, no results, no counts for the strategy. Newest first."""
import r15a_struct as r,levels as V,numpy as np
f=r.f; Q=900000
def setup(a='01 Sep 00:00'):
    q=r.B('15',a); t,o,h,l,c=q.T; tr=np.r_[h[0]-l[0],np.maximum(h[1:],c[:-1])-np.minimum(l[1:],c[:-1])]; at=np.zeros(len(t)); at[13]=tr[:14].mean()
    for i in range(14,len(t)): at[i]=(at[i-1]*13+tr[i])/14
    return q,at
def last(P,x,t,n,T,step=Q):
    k=[i for i in P if t[min(i+n,len(t)-1)]+step<=T]; return (x[k[-1]],t[k[-1]]) if k else (None,None)
if __name__=='__main__':
    q,at=setup(); t,o,h,l,c=q.T; z=r.B('240','01 Aug 00:00'); d=r.B('D','01 Aug 00:00'); wk=r.B('W','01 Jul 00:00'); print('W',[f(x) for x in wk[-3:,0]])
    ph={n:np.flatnonzero(V.pivot(h,n,1)) for n in(3,20,50)}; pl={n:np.flatnonzero(V.pivot(l,n,-1)) for n in(3,20,50)}; zh=np.flatnonzero(V.pivot(z[:,2],3,1)); zl=np.flatnonzero(V.pivot(z[:,3],3,-1))
    n1=0
    print('== Q1: equal pair, away-structures all different, 20 swing broken first, week last')
    for side in(1,-1):
        P,x,O,ox,zO,zi=(ph[3],h,pl,l,zl,3) if side==1 else (pl[3],l,ph,h,zh,2); cnt=0
        for a,b in reversed(list(zip(P[:-1],P[1:]))):
            if abs(x[a]-x[b])>.1*at[b] or b+3>=len(t) or b-a<4: continue
            T=t[b+3]+Q; g={}
            for n in(3,20,50): g['s%d'%n]=last(O[n],ox,t,n,T)[0]
            g['4h']=last(zO,z[:,zi],z[:,0],3,T,144e5)[0]
            for nm,D in(('day',d),('week',wk)):
                k=np.flatnonzero(D[:,0]<=T)[-1]; g[nm]=D[k-1,3 if side==1 else 2]
            if None in g.values() or len({round(g[k],6) for k in('s20','4h','day','week')})<4: continue
            p=c[b+3]; 
            if any((p-v)*side<=0 for v in g.values()): continue
            br={}
            lim=np.flatnonzero((x[b+1:]-max(x[a],x[b]) if side==1 else min(x[a],x[b])-x[b+1:])>0); lim=b+1+lim[0] if len(lim) else len(t)
            for k,v in g.items():
                j=np.flatnonzero((v-c[b+1:lim])*side>0); br[k]=f(t[b+1+j[0]]) if len(j) else '-'
            if br['s20']=='-' or sum(v!='-' for v in br.values())in(6,) : continue
            print('HIGHS' if side==1 else 'LOWS',f(t[a]),f(t[b]),round(x[a],6),round(x[b],6),{k:round(v,6) for k,v in g.items()},br,'taken',f(t[lim]) if lim<len(t) else '-'); cnt+=1
            if cnt>7: break
    print('== Q2/3: many visits before taken')
    for side in(1,-1):
        P,x=(ph[3],h) if side==1 else (pl[3],l); cnt=0
        for s in range(len(P)-1,-1,-1):
            a=P[s]; vis=[a]
            for b in P[s+1:]:
                if (x[a+1:b+1].max()-x[a] if side==1 else x[a]-x[a+1:b+1].min())>.1*at[b]: break
                if abs(x[a]-x[b])<=.1*at[b]: vis.append(b)
            if len(vis)>=4 and vis[-1]-a>16:
                e=(x[vis].max() if side==1 else x[vis].min()); j=np.flatnonzero((x[vis[-1]+1:]-e)*side>0)
                if len(j): m=vis[-1]+1+j[0]; print('HIGHS' if side==1 else 'LOWS',[(f(t[v]),round(x[v],6)) for v in vis],'first beyond',f(t[m]),round(x[m],6),'close',round(c[m],6)); cnt+=1
            if cnt>7: break
