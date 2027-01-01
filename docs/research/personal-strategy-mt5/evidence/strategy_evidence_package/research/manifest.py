"""One line per price-test part: status, output file, sha256, candle counts (reported and recounted), reconciliation. manifest.py [final]"""
import json,os,sys,csv,hashlib,numpy as np,collections
old={r['output']:r for r in csv.DictReader(open('out/manifest_817.csv'))} if os.path.exists('out/manifest_817.csv') else {}
M={};R=[]
for i,l in enumerate(open('mjobs2'),1):
    j=l.split(); f=f'ev2/{j[0]}.{j[4]}_{j[5]}.{j[6]}.{j[2]}.{j[3]}.json'; r=dict(part=i,symbol=j[0],setup=j[4],entry=j[5],filter=j[6],warmup_start=j[1],window_start=j[2],window_end=j[3],output=f,status='pending',sha256='',candles_reported='',candles_recounted='',events='',reconciled='')
    if os.path.exists(f):
        b=open(f,'rb').read(); h=hashlib.sha256(b).hexdigest(); o=old.get(f)
        if o and o['sha256'] and o['sha256']!=h: r['status']='CHANGED SINCE LAST CHECKPOINT'
        elif o and o['sha256']==h: r=dict(o)
        if r['status']!='complete':
            try:
                d=json.loads(b); s=j[0]
                if s not in M: M[s]=np.fromfile(f'm1/{s}.bin','<f8').reshape(-1,5)[:,0]
                ms=int(j[4])*60000; a,z=np.searchsorted(M[s],[int(j[1])//ms*ms,int(j[3])]); n=len(np.unique(M[s][a:z]//ms)); r.update(sha256=h,candles_reported=d['bars'],candles_recounted=n,events=len(d['alerts']))
                if r['status']=='pending': r['status']='complete' if n==d['bars'] else 'CANDLE COUNT DIFFERS'
            except Exception as e: r['status']='UNREADABLE '+type(e).__name__
            os.chmod(f,0o444)
    if len(sys.argv)>1 and r['status']=='complete': r['reconciled']=sys.argv[1]
    R.append(r)
with open('out/manifest_817.tmp','w',newline='') as h: c=csv.DictWriter(h,R[0].keys()); c.writeheader(); c.writerows(R)
os.replace('out/manifest_817.tmp','out/manifest_817.csv'); print(dict(collections.Counter(r['status'] for r in R)))
