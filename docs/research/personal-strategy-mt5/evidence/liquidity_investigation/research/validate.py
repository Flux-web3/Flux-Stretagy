import sys,json,glob,os,collections,levels as V,numpy as np
from multiprocessing import Pool
def one(f):
    b=os.path.basename(f).split('.'); sym,tfs,tag,a,z=b[0],b[1],b[2],int(b[3]),int(b[4]); tf=int(tfs.split('_')[0]); d=json.load(open(f))
    sig=[x.split('|') for x in d['alerts'] if x.split('|')[1]=='SIG']
    if not sig: return []
    st=START[sym,z,tf]; t,S,_=V.build(sym,tf,st,z,keep=True); r=[]
    for m in sig:
        T=int(m[2]); dr=int(m[6]); logd=sorted(round(float(v),7) for v in m[25].split(',') if v); i=int(np.searchsorted(t,T-tf*60000))
        mine={o:sorted(round(x[0],7) for x in S[i+o] if x[1]==dr) for o in(0,-1)}
        r.append((f,T,a<T<=z,len(logd),{o:(collections.Counter(logd)-collections.Counter(mine[o]),collections.Counter(mine[o])-collections.Counter(logd)) for o in mine}))
    return r
START={}
for l in open(V.LAB+'mjobs2'):
    p=l.split(); START[p[0],int(p[3]),int(p[4])]=int(p[1])
if __name__=='__main__':
    F=[f for f in sorted(glob.glob(V.LAB+'ev2/*.15_1.p.*.json'))]
    F=F[int(sys.argv[1])::int(sys.argv[2])]
    with Pool(4) as p: R=[x for y in p.map(one,F,1) for x in y]
    for o in(0,-1):
        ex=sum(not x[4][o][0] and not x[4][o][1] for x in R); print('offset',o,'signals',len(R),'identical lists',ex,'logged levels',sum(x[3] for x in R),'missing',sum(sum(x[4][o][0].values()) for x in R),'extra',sum(sum(x[4][o][1].values()) for x in R))
    k=0
    for x in R:
        y=x[4][0]
        if y[0] or y[1]:
            print(os.path.basename(x[0]),x[1],dict(y[0]),dict(y[1])); k+=1
            if k>5: break
