"""FXCM weekly bid/ask 1m files -> sorted unique arrays: m1/SYM.bin (t,o,h,l,c mid) and m1/SYM_q.npy (t,bo,bh,bl,bc,ao,ah,al,ac). Quality report to stdout."""
import sys,glob,gzip,datetime as D,numpy as np
s=sys.argv[1]; R=[]; memo={}
def day(x):
    if x not in memo: memo[x]=int(D.datetime(int(x[6:10]),int(x[:2]),int(x[3:5]),tzinfo=D.timezone.utc).timestamp())
    return memo[x]
for f in sorted(glob.glob(f'raw/{s}_*.gz')):
    for l in gzip.open(f,'rt').read().split('\n')[1:]:
        if len(l)<20: continue
        p=l.split(','); t=p[0]; R.append((( day(t[:10])+int(t[11:13])*3600+int(t[14:16])*60)*1000,*map(float,p[1:9])))
a=np.array(R); a=a[np.argsort(a[:,0],kind='stable')]; k=np.r_[True,np.diff(a[:,0])>0]; dup=int((~k).sum()); a=a[k]
bad=(a[:,1:]<=0).any(1); a=a[~bad]
sp=a[:,8]-a[:,4]; crossed=sp<0
# crossed quotes: rebuild around mid with the normal spread of that year and hour (same rule as the earlier study)
yr=(a[:,0]/864e5/365.25).astype(int); hr=(a[:,0]//3600000%24).astype(int)
for y in np.unique(yr):
    for h in range(24):
        m=(yr==y)&(hr==h)
        if not m.any(): continue
        ok=m&~crossed; ms=np.median(sp[ok]) if ok.any() else np.median(sp[~crossed])
        for b,k2 in((1,5),(2,6),(3,7),(4,8)):
            x=m&(a[:,k2]<a[:,b]); mid=(a[x,b]+a[x,k2])/2; a[x,b]=mid-ms/2; a[x,k2]=mid+ms/2
mid=np.c_[a[:,0],(a[:,1]+a[:,5])/2,(a[:,2]+a[:,6])/2,(a[:,3]+a[:,7])/2,(a[:,4]+a[:,8])/2]
mid[:,2]=mid[:,1:5].max(1); mid[:,3]=mid[:,1:5].min(1)
mid.astype('<f8').tofile(f'm1/{s}.bin'); np.save(f'm1/{s}_q.npy',a)
g=np.diff(a[:,0])/864e5; big=[(D.datetime.fromtimestamp(a[i,0]/1000,D.timezone.utc).strftime('%Y-%m-%d'),round(g[i],1)) for i in np.where(g>4)[0]]
pip=.01 if 'JPY' in s else .0001; sp=(a[:,8]-a[:,4])/pip
print(s,len(a),'dup',dup,'bad',int(bad.sum()),'crossed%',round(100*crossed.mean(),2),'spread med/95/99',np.round(np.percentile(sp,[50,95,99]),1),'first',D.datetime.fromtimestamp(a[0,0]/1000,D.timezone.utc).date(),'last',D.datetime.fromtimestamp(a[-1,0]/1000,D.timezone.utc).date(),'gaps>4d',big)
