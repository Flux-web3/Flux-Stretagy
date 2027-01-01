"""How often does each way of taking a level occur? 20-candle swing highs and lows on 15m candles, 11 pairs, 2023-2026. Counts only; no setups, no trades, no profit."""
import numpy as np,collections,json,evalr as E
C=collections.Counter()
for s in E.OLD+E.NEW:
    a=np.fromfile(f'm1/{s}.bin','<f8').reshape(-1,5); a=a[a[:,0]>=E.u('2022-12-01')]; k=(a[:,0]//9e5).astype(int); b=np.r_[0,np.flatnonzero(np.diff(k))+1]
    e=np.r_[b[1:],len(k)]-1; O0,H0,L0,Cl0=a[b,1],np.maximum.reduceat(a[:,2],b),np.minimum.reduceat(a[:,3],b),a[e,4]
    for sg in(1,-1):
        o,h,l,c=(O0,H0,L0,Cl0) if sg==1 else(-O0,-L0,-H0,-Cl0); pc=np.r_[c[0],c[:-1]]; tr=np.maximum(h-l,np.maximum(abs(h-pc),abs(l-pc))); atr=np.zeros(len(c)); atr[13]=tr[:14].mean()
        for i in range(14,len(c)): atr[i]=(atr[i-1]*13+tr[i])/14
        sig=(o-c>=atr)&(o-c>=.65*np.maximum(h-l,1e-9)); w=np.lib.stride_tricks.sliding_window_view(l,41); p=np.flatnonzero(w.min(1)==l[20:-20])+20
        for i in p:
            v=l[i]; j=i+21; z=np.flatnonzero(l[j:j+2000]<v)
            if not len(z): C['not taken within 2,000 candles']+=1; continue
            x=j+z[0]
            if x+4>=len(c): continue
            if c[x]>=v: C['wick']+=1; continue
            if sig[x]: C['one significant close']+=1; continue
            n=1
            while True:
                x+=1
                if x>=len(c): break
                if c[x]>=v: C[f'{n} small close{"s" if n>1 else ""}, then back above']+=1; break
                n+=1
                if sig[x]: C['small start, then significant']+=1; break
                if n>=3: C['three closes in a row']+=1; break
print(C); json.dump(C,open('out/res_t1.json','w'))
