"""Finds the real 15-minute candles behind a zone from the exact logged prices. The logged setup time is the END of leg 2, so the search goes back from there."""
import numpy as np,evalr as E,functools
@functools.lru_cache(None)
def bars(sym):
    q=E.quotes(sym); m=(q.b+q.a)/2; k=(q.t//9e5).astype(np.int64); b=np.r_[0,np.flatnonzero(np.diff(k))+1]
    a=np.fromfile(f'm1/{sym}.bin','<f8').reshape(-1,5); assert len(a)==len(q.t)
    return k[b]*900000,np.maximum.reduceat(a[:,2],b),np.minimum.reduceat(a[:,3],b),np.maximum.reduceat(q.b[:,1],b),np.minimum.reduceat(q.b[:,2],b)
EPS=1e-7
def last(mask,i0): w=np.flatnonzero(mask); return int(w[-1])+i0 if len(w) else None
def zone_origin(sym,tend,d,obn,obf,gs,ge,back=1500):
    """open time of the block candle; without a block, of the first candle of the imbalance"""
    t,h,l,_,_=bars(sym); j=int(np.searchsorted(t,tend,'right')); i=max(0,j-back); H,L=h[i:j],l[i:j]
    if obn is not None: a,b=(obn,obf) if d==1 else(obf,obn); k=last((abs(H-a)<EPS)&(abs(L-b)<EPS),i)
    elif ge is not None: k=last((abs(H[:-2]-ge)<EPS)&(abs(L[2:]-gs)<EPS) if d==1 else (abs(L[:-2]-ge)<EPS)&(abs(H[2:]-gs)<EPS),i)
    else: k=None
    return None if k is None else int(t[k])
def level_candle(sym,tend,d,ref,back=1500):
    """index of the candle whose midpoint low (long) or high (short) is the structural level"""
    t,h,l,_,_=bars(sym); j=int(np.searchsorted(t,tend,'right')); i=max(0,j-back); return last(abs((l if d==1 else h)[i:j]-ref)<EPS,i)
