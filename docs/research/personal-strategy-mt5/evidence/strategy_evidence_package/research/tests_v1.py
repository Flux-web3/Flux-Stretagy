"""Synthetic scenarios in pips around 1.1000. Every expected number below is worked out by hand from the candles, not copied from output.
Block candle: open 5.5 high 6.3 low 2.0 close 3.0. Swept low: -2. Final target: old high at 93 (1.10930)."""
import sys,json,os,subprocess,itertools
from scen0 import base,leg,approach,m1,bar
import scen0
T0=1735776000000; M=60000
def host(o,h,l,c,n=15):
    pts=[o,l,h,c] if c>=o else [o,h,l,c]; seg=[abs(pts[i+1]-pts[i]) for i in range(3)]; tot=sum(seg) or 1; path=[]
    for k in range(n+1):
        d=tot*k/n; i=0
        while i<2 and d>seg[i]+1e-9: d-=seg[i]; i+=1
        path.append(pts[i]+(pts[i+1]-pts[i])*(d/seg[i] if seg[i] else 0))
    out=[[a,min(h,max(a,b)+1.2),max(l,min(a,b)-1.2),b] for a,b in zip(path,path[1:])]
    out[min(range(n),key=lambda k:-out[k][1])][1]=h; out[min(range(n),key=lambda k:out[k][2])][2]=l
    return out
OB=[(8,9,-4,5.5),(5.5,6.3,2,3)]                      # wick takes the low at 0 and closes back at 5.5; then the block
IMP={'std':[(3,25,2.4,24)],                          # gap 6.3 -> 22 (joined: block is the gap's first candle)
     'apart':[(3,8,2.5,7),(7,26,5.8,24)],            # gap 8 -> 22, not joined to the block
     'narrow':[(3,18,2.4,17)]}
def setup(imp='std',p1=46,p2=26,p3=66,pre=OB,top=None,lead=None):
    H=list(pre)+list(IMP[imp])
    if imp=='narrow': H+=[(17,20,9.1,19)]; z=19      # gap 6.3 -> 9.1 = 2.8 pips, midpoint 7.7
    else: z=24
    H+=leg(z,p1,5,2)+leg(p1,p2,6,2)
    if top is None: H+=leg(p2,p3,9,2)+[(p3,p3+4,p3-2,p3-1),(p3-1,p3,60,61),(61,62,55,56),(56,57,50,51),(51,52,45,46)]
    else: H+=leg(p2,44,6,2)+top                       # p1 high is 48
    return H
def sm(q,n):
    q=[list(x) for x in q]
    while len(q)%n: q.append(bar(q[-1][3],q[-1][3]+(0.3 if len(q)%2 else -0.3)))
    return q
def drift(z,k,to,n): return [x for r in leg(z,to,k,1.5) for x in host(*r,n)]
def scen(k,n=15):
    B=base(); A=approach(); H=lambda L:[x for r in L for x in host(*r,n)]; tail=lambda f=15,t=60:drift(f,20,t,n)
    q=m1()
    if k=='ok': return H(B+setup()+A)+sm(q,n)+tail()
    if k=='apart': return H(B+setup('apart')+A)+sm(q,n)+tail()
    if k=='narrow': return H(B+setup('narrow')+A)+sm(q,n)+tail()
    if k=='overlap': return H(B+[(8,9,-4,5.5),(5.5,9,2,3),(3,6,2.5,5.5),(5.5,27,5,26),(26,31,20,29)]+leg(29,46,4,2)+leg(46,26,6,2)+leg(26,66,9,2)+[(66,70,64,65),(65,66,60,61),(61,62,55,56),(56,57,50,51),(51,52,45,46)]+A)+sm(q,n)+tail()
    w=lambda *t:setup(top=list(t)+[(45,46,41,42),(42,43,39,40),(40,41,36,37),(37,38,34,35)])
    if k=='wickonly': return H(B+w((44,50,43,47))+approach(35))+sm(q,n)+tail()      # high 50 > 48, close 47
    if k=='closeeq': return H(B+w((44,50,43,48))+approach(35))+sm(q,n)+tail()       # close exactly 48
    if k=='closejust': return H(B+w((44,50,43,48.2))+approach(35))+sm(q,n)+tail()   # close 48.2
    if k=='nosweep':
        s=setup(); s[0]=(12,12.5,1.0,5.5); s[1]=(5.5,6.3,2,3); return H(base(False)+s+A)+sm(q,n)+tail()
    if k=='closebreak': # the old low is at -2: wick AND close below it is a break, not a grab
        s=setup(); s[0]=(8,9,-4,-3); s[1]=(-3,6.3,-3.8,-2.5); s[2]=(-2.5,25,-3,24); return H(B+s+A)+sm(q,n)+tail()
    if k=='prereturn': return H(B+setup(p2=7.5)+A)+sm(q,n)+tail()                   # pullback low 5.5 enters block 6.3 before confirmation
    if k=='pregap': return H(B+setup(p2=16)+A)+sm(q,n)+tail()                       # pullback low 14 enters the gap (22) but not the block
    if k=='repeat': return H(B+setup()+A)+sm(q,n)+drift(15,8,45,n)+drift(45,8,11,n)+sm(q,n)+tail()
    if k=='preinvalid': return H(B+setup(p2=3.0)+A)+sm(q,n)+tail()                  # pullback low 1.0 < block low 2.0
    if k=='liveinvalid': return H(B+setup()+A)+host(11,12,-1,1,n)+host(1,12,0,11,n)+sm(q,n)+tail()
    if k=='expired': return H(B+setup()+leg(46,40,150,3)+leg(40,46,160,3)+A)+sm(q,n)+tail()
    if k=='breach': return H(B+setup()+approach(46,8.5))+host(8.5,9,4,5,n)+host(5,6,-1.5,1,n)+host(1,12,0.5,11,n)+sm(q,n)+tail()
    if k=='gapthrough': return H(B+setup()+approach(46,8.5))+host(8.5,9,4,5,n)+host(-5,-3,-6,-4,n)+host(-4,12,-4.5,11,n)+sm(q,n)+tail()
    if k=='samehost': return H(B+setup()+A)+q+[[15,15.2,9,9.5],[9.5,9.8,1.0,3.0],[3,9,2.8,8.5],[8.5,13,8.2,12.5],[12.5,15,12,14.5],[14.5,15.5,14,15],[15,15.5,14.5,15]]+tail()
    if k=='edgetouch': # the 1m sweep candle trades exactly to the block's far edge, not beyond
        e=[list(x) for x in q]; e[9]=[5.8,6.0,2.0,5.0]; return H(B+setup()+A)+sm(e,n)+tail()
    if k=='ltfwick': # 1m second leg: high 16.6 beats 14.5, best close 14.0 does not
        return H(B+setup()+A)+sm(m1('nobos'),n)+drift(11,20,60,n)
    if k=='ltfnosweep': return H(B+setup()+A)+sm(m1('nosweep'),n)+tail()
    if k=='ltfnomom': return H(B+setup()+A)+sm(m1('nomom'),n)+tail()
    if k=='noblock': # sweep candle and the one before both close up: no opposing candle, gap 9 -> 27, first gap candle low -4
        s=[(3,9,1.5,4),(4,9,-4,8.5),(8.5,31,8,30)]+[(30,34,27,33)]+leg(33,52,4,2)+leg(52,36,5,2)+leg(36,66,8,2)+[(66,70,64,65),(65,66,60,61),(61,62,55,56),(56,57,50,51),(51,52,45,46)]
        r=[[11,11.9,8.6,9.5]]+[[a+4 for a in x] for x in q[1:]]
        return H(B+s+A)+sm(r,n)+drift(19,20,60,n)
RUNS=[]  # scenario, tf, ltf, n, inputs, variant, expected dict
def add(k,exp,inp=None,var='research',tf=15,ltf='1',both=True):
    for s in(('','S_') if both else ('',)): RUNS.append((s+k,tf,ltf,inp or {},var,exp))
P=lambda e,s,t:(e,s,round(e+3*(e-s),2),t)   # entry, stop, 3R, final (pips)
m=lambda x,b=1.0,**k:dict(researchEntryMode=x,researchStopBufferUnits=b,**k)
Af,Bf,Cf,Df,Ef='A Order block','B Imbalance end','C Imbalance midpoint (narrow only)','D Order block preferred','E Order block joined to imbalance'
OKA=P(6.3,1.0,93)
# ---- entry reference
for x in(Af,Bf,Df,Ef): add('ok',{'plan':OKA},m(x))                       # block is the gap's first candle: end of gap = top of block
add('ok',{'plan':None,'sig':1},m(Cf))                                    # 15.7-pip gap is not narrow
add('apart',{'plan':OKA},m(Af)); add('apart',{'plan':P(8.0,1.0,93)},m(Bf)); add('apart',{'plan':OKA},m(Df)); add('apart',{'plan':None,'sig':1},m(Ef))
add('narrow',{'plan':P(7.7,1.0,93)},m(Cf)); add('narrow',{'plan':P(6.3,1.0,93)},m(Bf))
add('overlap',{'plan':P(9.0,1.0,93)},m(Ef)); add('overlap',{'plan':P(6.0,1.0,93)},m(Bf))
add('noblock',{'plan':P(9.0,-5.0,93),'zone1':4},m(Bf,minContinuationFinalTargetR=5.0)); add('noblock',{'plan':P(9.0,-5.0,93)},m(Df,minContinuationFinalTargetR=5.0)); add('noblock',{'plan':None,'zone1':4},m(Af,minContinuationFinalTargetR=5.0))
# ---- stop buffer, both directions
add('ok',{'plan':None,'sig':1},m(Af,0.0))  # target is 86.7 pips away: 86.7/4.3 = 20.2R, outside the documented 10-20R band
for b in(0.5,2.0,3.0): add('ok',{'plan':P(6.3,2.0-b,93)},m(Af,b))
add('ok',{'plan':P(6.3,2.0-1.0,93)},m(Af,10.0,researchPipSize=0.00001))  # pip size override: 10 units of 0.1 pip
# ---- close rule
add('wickonly',{'zones':0,'wickonly':1,'plan':None}); add('closeeq',{'zones':0,'wickonly':1,'plan':None}); add('closejust',{'zones':2,'plan':OKA},m(Af))
add('ltfwick',{'zones':2,'plan':None,'ltfrej':'wickOnly'},m(Af))
# ---- liquidity grab
add('nosweep',{'zones':0,'plan':None}); add('closebreak',{'zones':0,'plan':None})
# ---- zone life
add('prereturn',{'zone1':1,'zone2':1,'arm':0,'plan':None},m(Af)); add('prereturn',{'plan':None},m(Df))
add('pregap',{'zone1':0,'zone2':1,'arm':1,'plan':OKA},m(Af)); add('pregap',{'plan':None},m(Bf)); add('pregap',{'plan':OKA},m(Df))
add('repeat',{'nplan':1,'plan':OKA},m(Af)); add('repeat',{'nplan':1},m(Df))
add('preinvalid',{'zone1':2,'arm':0,'plan':None},m(Af)); add('liveinvalid',{'plan':None,'arm1':0},m(Af))
add('expired',{'zone1':0,'res1':3,'plan':None},m(Af))
for k in('breach','gapthrough'): add(k,{'breach':1,'plan':None},m(Af))
add('samehost',{'late':1,'plan':None},m(Af)); add('edgetouch',{'plan':OKA},m(Af))
add('ltfnosweep',{'plan':None,'ltfrej':'noSweep'},m(Af)); add('ltfnomom',{'plan':None,'ltfrej':'noMomentum'},m(Af))
# ---- supported timeframe pairs (same candles, ratio = chart / entry timeframe)
D={'htfBiasTimeframe1':'D'}
for tf,ltf in((30,'1'),(30,'5'),(60,'5'),(240,'15'),(240,'30')): add('ok',{'plan':OKA[:3]+(None,)},m(Df,**(D if tf==240 else {})),tf=tf,ltf=ltf,both=tf==240)  # nearest target depends on which session levels exist
add('ok',{'zones':0,'htfrej':'invalid','plan':None},m(Df),tf=240,ltf='15')          # default 4h filter on a 4h chart: still rejects, by design not bypassed
add('ok',{'plan':OKA[:3]+(None,)},m(Df,enableHtfRegimeFilter=False),tf=240,ltf='15',both=False)
# ---- mutants: one rule broken, the specific wrong result must appear
add('prereturn',{'plan':OKA},m(Af),'x_noconsume'); add('ok',{'zone1':1,'plan':None},m(Af),'x_nodepart')
add('wickonly',{'zones':2},m(Af),'x_wicktwoleg'); add('ltfwick',{'ltfrej_not':'wickOnly'},m(Af),'x_ltfwick')
add('breach',{'breach':0,'plan':OKA},m(Af),'x_nomonitor'); add('samehost',{'plan':OKA},m(Af),'x_nolate')
add('ok',{'plan':P(6.3,3.0,93)},m(Af,maxContinuationFinalTargetR=30.0),'x_bufsign'); add('ok',{'plan':None,'sig':1},m(Bf),'x_gapstart')     # entry 22: risk 21, no 10R target
add('apart',{'plan':P(8.0,1.0,93)},m(Df),'x_nopref'); add('ok',{'plan':None,'arm':0},m(Af),'x_noguard'); add('ok',{'zones':2},m(Df),'x_htfbypass',tf=240,ltf='15')
add('pregap',{'plan':OKA},m(Bf),'x_gapnoconsume')

def name(r): return f'{r[0]}.{r[4]}.{r[1]}_{r[2]}.'+'_'.join(f'{k[-6:]}{str(v)[:3].strip()}' for k,v in r[3].items())
def write(k,tf,ltf):
    sh=k.startswith('S_'); base_=k[2:] if sh else k; n=tf//int(ltf); f=f'sc/{k}.{tf}_{ltf}.csv'
    if os.path.exists(f): return
    b=scen(base_,n); assert len(b)%n==0,(k,len(b),n)
    if sh: b=[[-o,-l,-h,-c] for o,h,l,c in b]
    t0=T0-(T0%(240*M))
    open(f,'w').write('\n'.join(','.join([str(t0+i*int(ltf)*M)]+[f'{1.1+v*1e-4:.5f}' for v in x]) for i,x in enumerate(b))+'\n')
def check(r):
    d=json.load(open('out/t3/'+name(r)+'.json')); A=[a.split('|') for a in d['alerts']]; e=r[5]; sg=-1 if r[0].startswith('S_') else 1; res=[]
    Z=[a for a in A if a[1]=='ZONE']; z={a[5]:a for a in Z}; ids={t:{a[4] for a in Z if a[5]==t} for t in'12'}
    got={'zones':len(Z),'wickonly':int(any(a[1]=='WICKONLY' for a in A)),'arm':int(any(a[1]=='ARM' for a in A)),'arm1':sum(a[1]=='ARM' and a[4] in ids['1'] for a in A),'nplan':sum(a[1]=='PLAN' for a in A),
     'breach':int(any(a[1]=='STOPBREACH' for a in A)),'sig':int(any(a[1]=='SIG' for a in A)),'late':int(any(a[1]=='SIG' and a[8]=='1' for a in A)),
     'zone1':int(z['1'][6]) if '1' in z else None,'zone2':int(z['2'][6]) if '2' in z else None,'res1':next((int(a[5]) for a in A if a[1]=='RES' and a[4] in ids['1']),None)}
    p=[a for a in A if a[1]=='PLAN']; got['plan']=tuple(round((float(v)-1.1)*1e4*sg,2) for v in p[0][6:10]) if p else None
    rej=' '.join(a[5] for a in A if a[1]=='LTFREJ'); h=' '.join(a[5] for a in A if a[1]=='HTFREJ')
    for k,v in e.items():
        if k=='ltfrej': res.append((k,v in rej,rej)); continue
        if k=='ltfrej_not': res.append((k,v not in rej,rej)); continue
        if k=='htfrej': res.append((k,v in h,h)); continue
        g=got[k]; ok=g==v if not(k=='plan' and v and g) else all(b is None or abs(a-b)<0.051 for a,b in zip(g,v)); res.append((k,ok,g))
    return res
if __name__=='__main__':
    if sys.argv[1]=='jobs':
        seen=set()
        for r in RUNS:
            write(r[0],r[1],r[2])
            if name(r) in seen: continue
            seen.add(name(r)); print(json.dumps([f'{r[0]}.{r[1]}_{r[2]}',str(r[1]),r[2],r[4],name(r),json.dumps(r[3])]))
    else:
        n=b=0
        for r in RUNS:
            if not os.path.exists('out/t3/'+name(r)+'.json'): print('MISSING',name(r)); b+=1; continue
            for k,ok,g in check(r):
                n+=1; b+=not ok
                if not ok or '-v' in sys.argv: print('ok ' if ok else 'BAD',name(r),k,'got',g,'expected',r[5][k])
        print('scenario runs',len(RUNS),'assertions',n,'failed',b)
