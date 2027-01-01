"""Checks the finished package: every result file in it must equal the final snapshot, and none may equal an earlier, replaced version."""
import json,os,hashlib,sys
P='../atlas3'; H=lambda f:hashlib.sha256(open(f,'rb').read()).hexdigest(); fin=json.load(open('snap/final_results_2/SNAPSHOT.json'))['files']; old={}
for d in os.listdir('snap'):
    if d in('checkpoint_partial_1611','partial_before_final','final_results'):
        for k,v in json.load(open(f'snap/{d}/SNAPSHOT.json'))['files'].items():
            if fin.get(k)!=v: old[v]=d+'/'+k
bad=n=0
for r,_,F in os.walk(P):
    for f in F:
        p=os.path.join(r,f); h=H(p); keep='/discrepancies/' in p  # logs are kept on purpose: history, or empty lists
        if h in old and not keep: bad+=1; print('OLD VERSION INSIDE PACKAGE',p,old[h])
        if f in fin: n+=1; ok=h==fin[f]; bad+=not ok and not keep; print('' if ok or keep else 'NOT THE FINAL VERSION '+p,end='')
for f,h in fin.items():
    if H('out/'+f)!=h: bad+=1; print('changed after the snapshot',f)
print('result files in package',n,'known old versions',len(old),'problems',bad)
