"""Second, separate simulation (plain minute loop, own code) for a few readings; plus the unchanged replay against the frozen trade files."""
import csv,sys,numpy as np,simx as X
from multiprocessing import Pool
R=X.R; Y=R.Y
def sim(sym,G,mode,ref):
    q=R.quote(sym); T=q[:,0]; pip=R.P(sym); busy=0; used=set(); o=[]
    for g in G:
        if g['key'] in used or not g['plan']: continue
        e,s,t1,fin=g['plan']; d=g['d']; r=abs(e-s)
        L=g['store']; tgt=[]; back=[]
        for x in L:
            p,k,c=x[0],x[1],X.cat(x[2])
            if c=='OPEN': continue
            if k==d and d*(p-e)>0 and c!='EQC': tgt.append(d*(p-e))
            if k==-d and d*(e-p)>0 and c in ref[0]: back.append(d*(s-p)/r)
        if mode=='near3':
            z=[y for y in tgt if y/r>=3-1e-6]
            if not z: continue
            legs=[[1.,e+d*min(z)]]
        elif mode=='doc':
            if fin is None: continue
            legs=[[.5,t1],[.5,fin]]
        elif mode=='3R': legs=[[1.,t1]]
        if back and min(back)<=ref[1]+1e-6: continue
        used.add(g['key']); at=g['t']+60000
        if at<busy: continue
        i=int(np.searchsorted(T,at)); 
        if i>=len(T): continue
        if d*(q[i,1 if d==1 else 5]-s)<=0: continue
        pos=False; tot=0.; left=1.; j=i
        while j<len(T):
            t=T[j]; bo,bh,bl,bc,ao,ah,al,ac=q[j,1:9]
            if not pos:
                if t>=at+86400000: break
                if (d==1 and al<=e) or (d==-1 and bh>=e): pos=True; f=min(e,ao) if d==1 else max(e,bo); tf=t; hit=(bl<=s) if d==1 else (ah>=s); 
                else: j+=1; continue
                if hit: px=min(s,bo) if d==1 else max(s,ao); tot+=left*(d*(px-f)-R.SLIP[0]*pip); left=0
            else:
                if t>=tf+120*86400000: tot+=left*d*((q[j-1,4] if d==1 else q[j-1,8])-f); left=0; t=T[j-1]
                elif (bl<=s if d==1 else ah>=s): px=min(s,bo) if d==1 else max(s,ao); tot+=left*(d*(px-f)-R.SLIP[0]*pip); left=0
                else:
                    for x in legs:
                        if x[0] and (bh>=x[1] if d==1 else al<=x[1]): tot+=x[0]*d*(x[1]-f); left-=x[0]; x[0]=0
            if left<1e-9: break
            j+=1
        if pos:
            if left>1e-9: tot+=left*d*((q[-1,4] if d==1 else q[-1,8])-f); t=T[-1]
            busy=int(t); o.append((sym,int(tf),(tot-.7*pip)/abs(f-s)))
    return o
C=[('doc',((),0)),('3R',((),0)),('near3',((),0)),('doc',(('EQC',),1)),('3R',(('EQ',),.5)),('near3',(('PD','EQ'),1))]
M=[(('T0',),None),(('R3',),None),(('T1','ALL',3.,'store'),None),(('T0',),('st','EQC',1.,'store')),(('R3',),('st','EQ',.5,'store')),(('T1','ALL',3.,'store'),('st','EQ+',1.,'store'))]
def job(s):
    X.SETS['EQ+']={'EQ','PD'}; G=X.prep(s,'15_1',1); a=[sim(s,G,*c) for c in C]; b=[[(t['sym'],t['fill'],t['net']) for t in X.run({s:G},*m)[0]] for m in M]; return a,b
if __name__=='__main__':
    with Pool(4) as p: Z=p.map(job,R.FX,1)
    for i,c in enumerate(C):
        a=sorted(x for z in Z for x in z[0][i]); b=sorted(x for z in Z for x in z[1][i]); same=len(a)==len(b) and all(x[:2]==y[:2] and abs(x[2]-y[2])<1e-6 for x,y in zip(a,b)); print(c,len(a),len(b),'mean %.4f %.4f'%(np.mean([x[2] for x in a]),np.mean([x[2] for x in b])),'IDENTICAL' if same else 'DIFF %s'%[(x,y) for x,y in zip(a,b) if x[:2]!=y[:2] or abs(x[2]-y[2])>1e-6][:2])
        if i<2:
            f=sorted((r['symbol'],int(r['fill_ms']),float(r['net_r'])) for r in csv.DictReader(open(f"snap/final_results_2/trades_fx_primary_{c[0]}.csv"))); print('  frozen file',len(f),'same trades',sum(x[:2]==y[:2] and abs(x[2]-y[2])<1e-4 for x,y in zip(f,b)))
