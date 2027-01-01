import sys,zipfile,pandas as pd,numpy as np,collections
f=sys.argv[1]; z=zipfile.ZipFile(f); n=z.namelist()[0]; dig=collections.Counter(); R=[]
head=z.open(n).read(400).decode().split('\n')
for l in head[1:4]: dig.update([len(x.strip('"\r').split('.')[-1]) for x in l.split(',')[3:5]])
for c in pd.read_csv(z.open(n),usecols=[2,3,4],names=['t','b','a'],skiprows=1,chunksize=4_000_000):
    t=pd.to_datetime(c.t.str.slice(0,19)).values.astype('datetime64[ms]').astype('int64'); k=t//60000*60000
    g=pd.DataFrame({'k':k,'b':c.b.values,'a':c.a.values}).groupby('k',sort=True); R.append(pd.concat([g.b.first(),g.b.max(),g.b.min(),g.b.last(),g.a.first(),g.a.max(),g.a.min(),g.a.last()],axis=1).set_axis(list('ABCDEFGH'),axis=1))
d=pd.concat(R).groupby(level=0).agg(dict(A='first',B='max',C='min',D='last',E='first',F='max',G='min',H='last'))
np.save(f.replace('.zip','.npy'),np.c_[d.index.values.astype(float),d.values]); s=(d.H-d.D)
print(f[-11:-4],len(d),'digits',dict(dig),'spread med/95',round(s.median(),3),round(s.quantile(.95),3),'price',round(d.D.iloc[0]),round(d.D.iloc[-1]),flush=True)
