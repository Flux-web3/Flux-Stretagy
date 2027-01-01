import levels as V,simx as X,json,collections,numpy as np
from multiprocessing import Pool
R=X.R; W={s:((R.Y if s in R.OLDP else 1672531200000),1798761600000) for s in R.FX}
def one(s):
    A=V.raw(s); F=V.lifetimes(s,15,int(1672531200000-400*V.DAY),int(A[-1,0])+60000); a,z=W[s]; B=collections.defaultdict(set)
    for p,d,k,o,c,tx in F:
        if a<=tx<z: B[tx,d].add(X.cat(k))
    C=collections.Counter()
    for (t,d),k in B.items():
        an=bool(k&{'SW','PD','PWM','W52'}); C['anchor']+=an
        if not an: C['only other']+=1; [C.update([c+' only-other']) for c in k]
    return C
if __name__=='__main__':
    with Pool(4) as p: C=sum(p.map(one,R.FX,1),collections.Counter())
    print(C); json.dump(C,open(X.HERE+'out/starts.json','w'))
