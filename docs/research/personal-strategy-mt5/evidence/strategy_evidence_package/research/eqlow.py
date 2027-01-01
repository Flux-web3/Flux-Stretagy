"""Added after the results were known: a description, not a test. How many simulated trades stood in front of untouched equal lows (long) or equal highs (short)?
Pool as in the source: two confirmed 15-minute swing points (3 candles each side), within 0.10 ATR(14), at most 500 candles apart. Untouched = no candle after the second one traded beyond the outer of the two.
Only what was known when the order was placed is used."""
import csv,json,sys,numpy as np, recon2 as R
def bars(s):
    q=R.quote(s); k=q[:,0]//900000; i=np.flatnonzero(np.r_[True,k[1:]!=k[:-1]]); m=lambda c:(q[:,c]+q[:,c+4])/2
    h=np.maximum.reduceat(m(2),i); l=np.minimum.reduceat(m(3),i); c=m(4)[np.r_[i[1:],len(q)]-1]
    tr=np.maximum(h-l,np.maximum(abs(h-np.r_[c[0],c[:-1]]),abs(l-np.r_[c[0],c[:-1]]))); a=np.empty(len(tr)); a[:14]=tr[:14].mean()
    for n in range(14,len(tr)): a[n]=(a[n-1]*13+tr[n])/14
    return k[i]*900000,h,l,a
def pools(B,d,at,L=3,W=500):
    t,h,l,a=B; e=np.searchsorted(t,at-900000,'right'); s=max(L,e-2*W); x=(l if d==1 else -h)[s-L:e]; A=a[s-L:e]; n=len(x); out=[]
    p=[i for i in range(L,n-L) if x[i]<x[i-L:i].min() and x[i]<=x[i+1:i+L+1].min()]
    for u,i in enumerate(p):
        for j in reversed(p[:u]):
            if i-j>W: break
            if abs(x[i]-x[j])<=.10*A[i]:
                lo=min(x[i],x[j])
                if x[j+1:].min()>=lo: out.append(d*lo)
                break
    return out
if __name__=='__main__':
    res={}
    for nm in('fx_primary','gold'):
        for ex in('doc','3R'):
            T=list(csv.DictReader(open(f'snap/final_results_2/trades_{nm}_{ex}.csv'))); rows=[]
            for s in sorted({r['symbol'] for r in T}):
                B=bars(s)
                for r in T:
                    if r['symbol']!=s: continue
                    d=int(r['direction']); st=float(r['stop']); en=float(r['limit']); rk=abs(en-st); P=pools(B,d,int(r['order_ms']))
                    D=[d*(st-p)/rk for p in P if d*(en-p)>0]   # distance beyond the stop, in R; negative = between entry and stop
                    rows.append((s,int(r['order_ms']),float(r['net_r']),min(D) if D else 1e9))
                    if s=='USDCHF' and r['fill_ms']=='1798117380000': print('R15A pools',ex,P,'nearest beyond stop R',min(D) if D else None)
            v=np.array([x[2] for x in rows]); g=np.array([x[3] for x in rows]); wk=np.array([x[1]//604800000 for x in rows]); U=np.unique(wk); rng=np.random.default_rng(1)
            def ci(m):
                a=np.array([v[m&(wk==u)].sum() for u in U]); n=np.array([(m&(wk==u)).sum() for u in U]); z=rng.integers(0,len(U),(20000,len(U))); q=a[z].sum(1)/np.maximum(n[z].sum(1),1); return [float(y) for y in np.percentile(q,[2.5,97.5])]
            for lim in(1,2,3,10):
                m=g<=lim; o=[dict(n=int(k.sum()),exp=float(v[k].mean()),tot=float(v[k].sum()),win=float(100*(v[k]>0).mean()),ci=ci(k)) for k in(m,~m)]; res[f'{nm} {ex} {lim}']=o
                print(nm,ex,f'within {lim}R beyond stop',*['| n %d avg %+.2f (%+.2f..%+.2f) won %.0f%% tot %+.1f'%(x['n'],x['exp'],*x['ci'],x['win'],x['tot']) for x in o])
    json.dump(res,open('out/res_eqlow.json','w'))
