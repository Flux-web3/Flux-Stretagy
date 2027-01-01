"""The Python plan must equal the Pine plan for every mode on the same events."""
import json,glob,evalr,os,tests,sys
n=bad=0
for r in tests.RUNS:
    if r[5] is None or r[4]!='research': continue
    p='out/t10/'+tests.name(r)+'.json'
    if not os.path.exists(p): continue
    d=json.load(open(p)); os.makedirs('ev_t',exist_ok=True); 
    A=[a.split('|') for a in d['alerts']]; pine=[tuple(round(float(v),6) for v in a[6:10]) for a in A if a[1]=='PLAN']
    f='ev_t/TESTUSD.x.p.0.99999999999999.json'; json.dump(d,open(f,'w')); g=evalr.glob.glob; evalr.glob.glob=lambda *_:[f]; S,_,_=evalr.load('TESTUSD','x'); evalr.glob.glob=g
    inp=r[3]; mode=inp.get('researchEntryMode','D')[0]; buf=inp.get('researchStopBufferUnits',1.0)*(0.1 if 'researchPipSize' in inp else 1); rm=inp.get('minContinuationFinalTargetR',10); done=set(); py=[]
    for s in S:
        if s['key'] in done: continue
        q=evalr.plan(s,mode,buf,rm)
        if isinstance(q,str) or q[3] is None: continue
        done.add(s['key']); py.append(tuple(round(v,6) for v in q))
    n+=1
    if pine!=py: bad+=1; print('DIFF',tests.name(r),pine,py)
print('parity runs',n,'different',bad)
