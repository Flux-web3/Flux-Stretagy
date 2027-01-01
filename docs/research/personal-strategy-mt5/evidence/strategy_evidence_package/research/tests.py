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
EDGE={'d':{'70':8.8,'70p':8.7,'75m':7.1,'75':7.0},'b':{'70':8.8,'70p':8.7,'75m':7.1,'75':7.0},'c':{'70':13.6,'70p':13.5,'75m':11.1,'75':11.0},'r':{'70':13.6,'70p':13.5,'75m':11.1,'75':11.0},'u':{'70':8.8,'70p':8.7,'75m':7.1,'75':7.0}}
def scen(k,n=15):
    # Exact limits. 70/75 = exactly that share of the whole first leg, 70p = one tick deeper, 75m = one tick shallower.
    # d: imbalance in leg 1, only leg 2 breaks the old high. r: imbalance, leg 1 breaks it. b: no imbalance, only leg 2 breaks it. c: no imbalance, leg 1 breaks it.
    if k[0]=='q':
        f,lo=k[1],EDGE[k[1]][k[2:]]; B=base(); H=lambda L:[x for r in L for x in host(*r,n)]; e36=[(58,62,56,57),(57,58,52,53),(53,54,47,48),(48,49,42,43)]; e52=[(66,70,64,65),(65,66,60,61),(61,62,55,56),(56,57,50,51)]
        if f=='d': return H(B+[(8,9,-4,-3),(-3,6.3,-3.8,-2.5),(-2.5,17,-3,16)]+leg(16,30,5,2)+leg(30,lo,6,2)+[(lo,40,lo-.5,39)]+leg(39,58,5,2)+e36)+drift(43,20,60,n)
        if f=='u': return H(B+[(8,9,-3.5,.5),(.5,1,-4,-2.5),(-2.5,17,-3,16)]+leg(16,30,5,2)+leg(30,lo,6,2)+[(lo,40,lo-.5,39)]+leg(39,58,5,2)+e36+approach(43,5.7))+sm([[v-5.3 for v in x] for x in m1()],n)+drift(10,20,60,n)   # as d, but the block (1.0 to -4) lies below the pullback
        if f=='b': d=lo-18; return H(B+OB+leg(3,30,9,2)+leg(30,lo,6,2)+[(lo,40+d,lo-.5,39+d)]+leg(39+d,58,8,2)+e36)+drift(43,20,60,n)
        if f=='c': d=lo-26; return H(B+OB+leg(3,46,12,2)+leg(46,lo,6,2)+[(lo,48+d,lo-.5,47+d)]+leg(47+d,66,8,2)+e52)+drift(51,20,60,n)
        if f=='r': return H(B+setup(p2=lo)+approach())+sm(m1(),n)+drift(15,20,60,n)
    B=base(); A=approach(); H=lambda L:[x for r in L for x in host(*r,n)]; tail=lambda f=15,t=60:drift(f,20,t,n)
    q=m1()
    if k=='ok': return H(B+setup()+A)+sm(q,n)+tail()
    if k=='apart': return H(B+setup('apart')+A)+sm(q,n)+tail()
    if k=='narrow': return H(B+setup('narrow')+A)+sm(q,n)+tail()
    if k=='overlap': return H(B+[(8,9,-4,5.5),(5.5,9,2,3),(3,6,2.5,5.5),(5.5,27,5,26),(26,31,20,29)]+leg(29,46,4,2)+leg(46,26,6,2)+leg(26,66,9,2)+[(66,70,64,65),(65,66,60,61),(61,62,55,56),(56,57,50,51),(51,52,45,46)]+A)+sm(q,n)+tail()
    w=lambda *t:setup(top=list(t)+[(45,46,41,42),(42,43,39,40),(40,41,36,37),(37,38,34,35)])
    if k=='wickonly': return H(B+w((44,50,43,47))+approach(35))+sm(q,n)+tail()      # high 50 > 48, close 47
    if k=='closeeq': return H(B+w((44,50,43,48))+approach(35))+sm(q,n)+tail()       # close exactly 48
    if k in('share149','share151','share249'):   # leg 1 runs -4 to 48 = 52 pips; 15% = 7.8, 25% = 13
        v={'share149':55.7,'share151':55.9,'share249':60.9}[k]; return H(B+setup(top=[(44,v+1,43,v),(v,v+.5,v-6,v-5),(v-5,v-4,v-10,v-9),(v-9,v-8,v-14,v-13)])+approach(v-13))+sm(q,n)+tail()
    if k=='afterpivot': # the pivot candle only wicks beyond; a later candle closes beyond, too late
        return H(B+w((44,62,43,47),(47,61,46,60),(60,60.5,50,51)))+H(approach(35))+sm(q,n)+tail()
    if k=='below4':     # four candles close below the old low, then the reversal
        p=[(8,9,-5,-4),(-4,-3,-8,-7),(-7,-5.5,-9,-6),(-6,-4,-8,-5),(-5,-3.4,-9.5,-7)]; I=[(-7,14,-7.6,13)]
        return H(B+p+I+leg(13,46,7,2)+leg(46,26,6,2)+leg(26,66,9,2)+[(66,70,64,65),(65,66,60,61),(61,62,55,56),(56,57,50,51),(51,52,45,46)]+leg(46,1.3,8,2))+sm([[v-9.7 for v in x] for x in q],n)+drift(5,20,60,n)
    if k in('little','two','three','retestlow'):
        # small closes below the old low at -2 (bodies 3 pips or less, ATR about 7): one, two or three in a row
        p=[(8,9,3,4),(4,5,0,.5),(.5,1.5,-3.2,-2.5)]+{'little':[],'two':[(-2.5,-2,-4,-3.4)],'three':[(-2.5,-2,-4,-3.4),(-3.4,-2.6,-5,-4.4)],'retestlow':[]}[k]
        if k=='retestlow': p=[(8,9,-6,-5),(-5,-4,-7,-6),(-6,-1.2,-6.5,-2.2),(-2.2,-1.6,-6.4,-5.6)]   # significant break, retest of the level from below, then the reversal
        z0=p[-1][3]; return H(B+p+[(z0,25,z0-.4,24)]+leg(24,46,5,2)+leg(46,26,6,2)+leg(26,66,9,2)+[(66,70,64,65),(65,66,60,61),(61,62,55,56),(56,57,50,51)])+drift(51,20,60,n)
    if k=='deeper':     # wick grab, then a deeper low before the reversal
        return H(B+setup(pre=[(8,9,-4,5.5),(5.5,6,-7,4),(4,6.3,2,3)])+A)+sm(q,n)+tail()
    if k=='p2low':      # pullback goes below the first low: no higher low
        return H(B+setup(p2=-7)+A)+sm(q,n)+tail()
    up=lambda q:[[v+15.7 for v in x] for x in q]     # second-leg block: 16 to 22
    if k in('optB2','optB2disp','optB2prot','optB2weak','optB2bos1','optAleg2'):  # leg 1 stays under the older high at 37 unless stated
        slow=leg(3,30,9,2); L2=[(18,40,17.5,39)]+leg(39,58,5,2)+[(58,62,56,57),(57,58,52,53),(53,54,47,48),(48,49,42,43)]
        if k=='optAleg2': return H(B+setup()[:3]+leg(24,46,5,2)+leg(46,26,6,2)+[(26,48,25.5,47)]+leg(47,66,5,2)+[(66,70,64,65),(65,66,60,61),(61,62,55,56),(56,57,50,51)]+leg(51,46,2,2)+A)+sm(q,n)+tail()
        if k=='optB2bos1': return H(B+OB+leg(3,46,12,2)+leg(46,26,6,2)+[(26,48,25.5,47)]+leg(47,66,5,2)+[(66,70,64,65),(65,66,60,61),(61,62,55,56),(56,57,50,51)]+leg(51,36,4,2))+drift(36,20,60,n)
        L1=[(3,15,2.4,14.5),(14.5,16,6,15)]+leg(15,30,7,2) if k=='optB2disp' else slow
        o=B+OB+L1+leg(30,18,6,2)+(leg(18,58,16,2)+L2[-4:] if k=='optB2weak' else L2)+leg(43,27,4,2)
        if k=='optB2prot': return H(o)+host(27,28,14,25,n)+sm(up(q),n)+drift(30,20,60,n)
        return H(o)+sm(up(q),n)+drift(30,20,60,n)
    if k in('b12','b69','b77','bflat72','d72','d78','e72'):
        # b12: leg 1 (-4 to 48) breaks the old high itself; pullback low 10.5 = 72%. b69: 12.1 = 69%. b77: 8 = 77%. bflat72: nobody breaks the old high. d72: leg 1 has an imbalance.
        if k=='bflat72': return H(B+OB+leg(3,20,6,2)+leg(20,5.7,5,2)+[(5.7,30,5.2,29),(29,33,27,31),(31,32,26,27),(27,28,22,23),(23,24,18,19),(19,20,15,16)])+drift(16,20,60,n)
        # d78: as d72 with a 78% pullback (low 3.9). e72: imbalance in leg 1, 72% pullback, but leg 1 itself breaks the old high (condition 2 only)
        if k=='d78': return H(B+[(8,9,-4,-3),(-3,6.3,-3.8,-2.5)]+[(-2.5,17,-3,16)]+leg(16,30,5,2)+leg(30,5.9,6,2)+[(5.9,40,5.4,39)]+leg(39,58,5,2)+[(58,62,56,57),(57,58,52,53),(53,54,47,48),(48,49,42,43)])+drift(43,20,60,n)
        if k=='e72': return H(B+OB+[(3,25,2.5,24)]+leg(24,46,5,2)+leg(46,12.5,6,2)+[(12.5,36,12,34.5)]+leg(34.5,66,6,2)+[(66,70,64,65),(65,66,60,61),(61,62,55,56),(56,57,50,51)])+drift(51,20,60,n)
        if k=='d72': return H(B+[(8,9,-4,-3),(-3,6.3,-3.8,-2.5)]+[(-2.5,17,-3,16)]+leg(16,30,5,2)+leg(30,8,6,2)+[(8,40,7.5,39)]+leg(39,58,5,2)+[(58,62,56,57),(57,58,52,53),(53,54,47,48),(48,49,42,43)])+drift(43,20,60,n)
        lo={'b12':12.5,'b69':14.1,'b77':10}[k]; d=lo-26
        return H(B+OB+leg(3,46,12,2)+leg(46,lo,6,2)+[(lo,48+d,lo-.5,47+d)]+leg(47+d,66,8,2)+[(66,70,64,65),(65,66,60,61),(61,62,55,56),(56,57,50,51)])+drift(51,20,60,n)
    if k in('b72','b83','bflat','downA','downB'):
        # b72/b83: leg 1 is 36 pips (-4 to 32); pullback low 6 = 72%, low 2.2 = 83%. bflat: leg 2 clears leg 1 but not the older high at 37.
        lo={'b72':8,'b83':4.2}.get(k,18); pre=[(8,9,-4,-3),(-3,6.3,-3.8,-2.5)] if k[0]=='d' else OB; z0=-2.5 if k[0]=='d' else 3
        if k=='bflat': return H(B+OB+leg(3,20,6,2)+leg(20,10,5,2)+[(10,30,9.5,29),(29,33,27,31),(31,32,26,27),(27,28,22,23),(23,24,18,19),(19,20,15,16)])+drift(16,20,60,n)
        if k=='downA': return H(B+pre+[(-2.5,17,-3,16)]+leg(16,30,5,2)+leg(30,18,6,2)+[(18,40,17.5,39)]+leg(39,58,5,2)+[(58,62,56,57),(57,58,52,53),(53,54,47,48),(48,49,42,43)])+drift(43,20,60,n)
        if k=='downB': return H(B+pre+leg(z0,30,11,2)+leg(30,18,6,2)+[(18,40,17.5,39)]+leg(39,58,5,2)+[(58,62,56,57),(57,58,52,53),(53,54,47,48),(48,49,42,43)]+leg(43,27,4,2))+sm([[v+15.7 for v in x] for x in q],n)+drift(30,20,60,n)
        d=lo-18; return H(B+OB+leg(3,30,9,2)+leg(30,lo,6,2)+[(lo,40+d,lo-.5,39+d)]+leg(39+d,58,8,2)+[(58,62,56,57),(57,58,52,53),(53,54,47,48),(48,49,42,43)])+drift(43,20,60,n)
    if k in('r74','r76'): # leg 1 is 52 pips: pullback low 9.6 = 73.8%, low 8.8 = 75.4%
        return H(B+setup(p2={'r74':11.6,'r76':10.8}[k])+A)+sm(q,n)+tail()
    if k=='ltfsmall':   # 1m second leg closes 0.5 pip beyond 14.4 (leg 1 is 11.3 pips, 15% = 1.7)
        e=[list(x) for x in q]; i=next(i for i,x in enumerate(e) if x==[13.2,17.6,12.8,17.0]); e[i:]=[[13.2,16.6,12.8,14.9],bar(14.9,13.5),bar(13.5,12.5),bar(12.5,11.4)]
        return H(B+setup()+A)+sm(e,n)+drift(11,20,60,n)
    if k=='ltfnever': return H(B+setup()+A)+[x for i in range(60) for x in host(*((5,6,4,5.2) if i%2 else (5.2,6,4,5)),n)]+tail(5)
    if k=='closejust': return H(B+w((44,50,43,48.2))+approach(35))+sm(q,n)+tail()   # close 48.2
    if k=='nosweep':
        s=setup(); s[0]=(12,12.5,1.0,5.5); s[1]=(5.5,6.3,2,3); return H(base(False)+s+A)+sm(q,n)+tail()
    if k=='closebreak': # the old low is at -2: wick AND close below it is a break, not a grab
        s=setup(); s[0]=(8,9,-4,-3); s[1]=(-3,6.3,-3.8,-2.5); s[2]=(-2.5,25,-3,24); return H(B+s+A)+sm(q,n)+tail()
    if k=='prereturn': return H(B+setup(p2=7.5)+A)+sm(q,n)+tail()                   # pullback low 5.5 enters block 6.3 before confirmation
    if k=='prereturn2': return H(B+setup(pre=[(8,9,-4,5.5),(5.5,13,2,3)],p2=13)+A)+sm(q,n)+tail()   # taller block 2 to 13; pullback low 11 = 71% of leg 1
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
add('wickonly',{'zones':0,'wickonly':1,'plan':None}); add('closeeq',{'zones':0,'wickonly':1,'plan':None}); add('closejust',{'zones':0,'smallbreak':1,'plan':None},m(Af)); add('closejust',{'zones':2,'plan':OKA},m(Af,researchLegTwoShare=0.0))
add('share149',{'zones':0,'smallbreak':1},m(Af)); add('share151',{'zones':2,'plan':OKA},m(Af)); add('share249',{'zones':2},m(Af)); add('share249',{'zones':0,'smallbreak':1},m(Af,researchLegTwoShare=0.25))
add('afterpivot',{'zones':0,'wickonly':1,'plan':None},m(Af)); add('p2low',{'zones':0,'plan':None},m(Af))
add('ltfsmall',{'zones':2,'plan':None,'ltfrej':'smallBreak'},m(Af)); add('ltfnever',{'timeout':1,'plan':None},m(Af))
add('ltfwick',{'zones':2,'plan':None,'ltfrej':'wickOnly'},m(Af))
# ---- liquidity grab
add('nosweep',{'zones':0,'plan':None},m(Af,maxAnchorSweepAgeBars=20)); add('ok',{'zones':2,'atlow':'1'},m(Af,maxAnchorSweepAgeBars=20)); add('nosweep',{'atlow':'0'},m(Af)); add('closebreak',{'zones':2},m(Af,maxAnchorSweepAgeBars=20));
for k,z_ in(('little',0),('two',0),('three',2),('retestlow',2)): add(k,{'zones':z_},m(Af,maxAnchorSweepAgeBars=20))
add('below4',{'zones':2,'plan':P(-3.4,-10.5,93)},m(Af,minContinuationFinalTargetR=5.0,maxAnchorSweepAgeBars=20)); add('deeper',{'zones':2,'plan':OKA},m(Af))
# ---- which leg supplies the block
PB=P(22,15,93)
add('optB2',{'zones':2,'path':'B','plan':PB},m(Af)); add('optB2disp',{'zones':2,'path':'B','plan':PB},m(Af)); add('optAleg2',{'zones':2,'path':'A','plan':P(6.3,1.0,70)},m(Af))
add('optB2prot',{'zones':2,'plan':None},m(Af)); add('optB2weak',{'zones':0},m(Af)); add('optB2bos1',{'zones':0},m(Af))
add('optB2',{'zones':0},m(Af,setupQualificationPath='Option A only')); add('ok',{'zones':0},m(Af,setupQualificationPath='Option B only')); add('optB2',{'zones':2,'path':'B'},m(Af,setupQualificationPath='Option B only'))
for k,rt in(('b72','deep'),('b83','deep')): add(k,{'zones':2,'path':'B'},m(Af)); add(k,{'zones':2,'path':'B'},m(Af,researchOptionBNeedsDeepPullback=True))
add('optB2',{'zones':0},m(Af,researchOptionBNeedsDeepPullback=True))      # 44% pullback: refused only in the strict comparison
for k,v in(('b72','B123'),('b83','B123'),('optB2','B13'),('downB','B13'),('b12','B12'),('b77','B12')): add(k,{'zones':2,'path':'B','brk':v},m(Af))
add('b69',{'zones':0},m(Af)); add('b12',{'zones':0},m(Af,researchOptionBNeedsDeepPullback=True)); add('bflat72',{'zones':0},m(Af)); add('d72',{'zones':2,'path':'A'},m(Af)); add('d78',{'zones':0,'deep':1},m(Af)); add('e72',{'path':'A','zones':2},m(Af))
add('bflat',{'zones':0},m(Af)); add('downA',{'zones':2,'path':'A','brk':'prior'},m(Af)); add('downB',{'zones':2,'path':'B','plan':PB},m(Af)); add('ok',{'brk':'bos'},m(Af))
for s_ in EDGE['d']:
    add('qd'+s_,{'zones':0,'deep':1,'brk':None} if s_=='75' else {'path':'A','deep':0},m(Af)); add('qr'+s_,{'zones':0,'deep':1,'brk':None} if s_=='75' else {'path':'A','deep':0},m(Af))
    add('qu'+s_,{'zones':0,'deep':1,'plan':None} if s_=='75' else {'path':'A','brk':'prior','zone1':0,'zone2':1,'nplan':1},m(Af)); add('qd'+s_,{'plan':None} if s_=='75' else {'zone1':1,'plan':None},m(Af)); add('qb'+s_,{'path':'B','brk':'B13' if s_=='70' else 'B123'},m(Af)); add('qc'+s_,{'zones':0} if s_=='70' else {'path':'B','brk':'B12'},m(Af))
add('r74',{'path':'A','deep':0},m(Af)); add('r76',{'zones':0,'deep':1,'plan':None},m(Af)); add('prereturn',{'zones':0,'deep':1},m(Af))
# ---- wrong entry timeframe must not run
add('ok',{'zones':2,'arm':0,'plan':None},m(Af,entryLowerTimeframe1='60'),both=False)
# ---- zone life
add('prereturn',{'zone1':1,'zone2':1,'arm':0,'plan':None},m(Af,researchLegOneMaxRetrace=2.0)); add('prereturn',{'plan':None},m(Df,researchLegOneMaxRetrace=2.0))
add('prereturn2',{'zone1':1,'zone2':1,'arm':0,'deep':0,'plan':None},m(Af)); add('prereturn2',{'plan':None},m(Df)); add('pregap',{'zone1':0,'zone2':1,'arm':1,'plan':OKA},m(Af)); add('pregap',{'plan':None},m(Bf)); add('pregap',{'plan':OKA},m(Df))
add('repeat',{'nplan':1,'plan':OKA},m(Af)); add('repeat',{'nplan':1},m(Df))
add('preinvalid',{'zone1':2,'arm':0,'plan':None},m(Af,researchLegOneMaxRetrace=2.0)); add('liveinvalid',{'plan':None,'arm1':0},m(Af))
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
add('prereturn',{'plan':OKA},m(Af,researchLegOneMaxRetrace=2.0),'x_noconsume'); add('prereturn2',{'zone1':0,'arm':1},m(Af),'x_noconsume'); add('ok',{'zone1':1,'plan':None},m(Af),'x_nodepart')
add('wickonly',{'zones':2},m(Af),'x_wicktwoleg'); add('ltfwick',{'ltfrej_not':'wickOnly'},m(Af),'x_ltfwick')
add('breach',{'breach':0,'plan':OKA},m(Af),'x_nomonitor'); add('samehost',{'plan':OKA},m(Af),'x_nolate')
add('ok',{'plan':P(6.3,3.0,93)},m(Af,maxContinuationFinalTargetR=30.0),'x_bufsign'); add('ok',{'plan':None,'sig':1},m(Bf),'x_gapstart')     # entry 22: risk 21, no 10R target
add('apart',{'plan':P(8.0,1.0,93)},m(Df),'x_nopref'); add('ok',{'plan':None,'arm':0},m(Af),'x_noguard'); add('ok',{'zones':2},m(Df),'x_htfbypass',tf=240,ltf='15')
add('pregap',{'plan':OKA},m(Bf),'x_gapnoconsume')
add('closejust',{'zones':2},m(Af),'x_anybreak'); add('ltfsmall',{'ltfrej_not':'smallBreak'},m(Af),'x_ltfanybreak'); add('closebreak',{'zones':0},m(Af,maxAnchorSweepAgeBars=20),'x_wickgrab'); add('three',{'zones':0},m(Af,maxAnchorSweepAgeBars=20),'x_wickgrab'); add('little',{'zones':2},m(Af,maxAnchorSweepAgeBars=20),'x_littlebreak'); add('deeper',{'zones':0},m(Af),'x_deepcancel')
add('optB2disp',{'path':'A'},m(Af),'x_legonedisp'); add('optB2bos1',{'zones':2},m(Af),'x_onlyone'); add('bflat',{'zones':2},m(Af),'x_onlyone'); add('b12',{'zones':0},m(Af),'x_not12'); add('optB2',{'zones':0},m(Af),'x_not13'); add('d72',{'path':'B'},m(Af),'x_fvgok'); add('d78',{'path':'B','zones':2},m(Af),'x_fvgok'); add('e72',{'path':'B'},m(Af),'x_fvgok'); add('downA',{'zones':0},m(Af),'x_bosonly'); add('r76',{'zones':2},m(Af),'x_no75')

def name(r): return f'{r[0]}.{r[4]}.{r[1]}_{r[2]}.'+'_'.join(f'{k[-6:]}{str(v)[:9].replace(chr(32),chr(45))}' for k,v in r[3].items())
def write(k,tf,ltf):
    sh=k.startswith('S_'); base_=k[2:] if sh else k; n=tf//int(ltf); f=f'sc/{k}.{tf}_{ltf}.csv'
    if os.path.exists(f): return
    b=scen(base_,n); assert len(b)%n==0,(k,len(b),n)
    if sh: b=[[-o,-l,-h,-c] for o,h,l,c in b]
    t0=T0-(T0%(240*M))
    open(f,'w').write('\n'.join(','.join([str(t0+i*int(ltf)*M)]+[f'{1.1+v*1e-4:.5f}' for v in x]) for i,x in enumerate(b))+'\n')
def check(r):
    d=json.load(open('out/t10/'+name(r)+'.json')); A=[a.split('|') for a in d['alerts']]; e=r[5]; sg=-1 if r[0].startswith('S_') else 1; res=[]
    Z=[a for a in A if a[1]=='ZONE']; z={a[5]:a for a in Z[::-1]}; ids={t:{a[4] for a in Z if a[5]==t} for t in'12'}
    got={'zones':len(Z),'wickonly':int(any(a[1]=='WICKONLY' for a in A)),'smallbreak':int(any(a[1]=='SMALLBREAK' for a in A)),'timeout':int(any(a[1]=='TIMEOUT' for a in A)),'path':Z[0][16] if Z else None,'grab':1,'deep':int(any(a[1]=='DEEP' for a in A)),'brk':next((a[8] for a in A if a[1]=='LEG2'),None),'atlow':next((a[6] for a in A if a[1]=='LEG2'),None),'arm':int(any(a[1]=='ARM' for a in A)),'arm1':sum(a[1]=='ARM' and a[4] in ids['1'] for a in A),'nplan':sum(a[1]=='PLAN' for a in A),
     'brk':next((a[8] for a in A if a[1]=='LEG2'),None),'breach':int(any(a[1]=='STOPBREACH' for a in A)),'sig':int(any(a[1]=='SIG' for a in A)),'late':int(any(a[1]=='SIG' and a[8]=='1' for a in A)),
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
            if not os.path.exists('out/t10/'+name(r)+'.json'): print('MISSING',name(r)); b+=1; continue
            for k,ok,g in check(r):
                n+=1; b+=not ok
                if not ok or '-v' in sys.argv: print('ok ' if ok else 'BAD',name(r),k,'got',g,'expected',r[5][k])
        print('scenario runs',len(RUNS),'assertions',n,'failed',b)
