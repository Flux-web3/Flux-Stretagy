"""Synthetic scenarios: explicit 15m candles (pips), each expanded to fifteen 1m candles; the retest phase gives 1m candles directly."""
import os,sys,math
B=1.10000; P=0.0001; T0=1735776000000; M=60000  # 2025-01-02 00:00 UTC
def host(o,h,l,c):
    """15 one-minute bars hitting o,h,l,c exactly; 1m range about 3 pips clipped to host range."""
    pts=[o,l,h,c] if c>=o else [o,h,l,c]
    seg=[abs(pts[i+1]-pts[i]) for i in range(3)]; tot=sum(seg) or 1
    path=[]
    for k in range(16):
        d=tot*k/15; i=0
        while i<2 and d>seg[i]+1e-9: d-=seg[i]; i+=1
        path.append(pts[i]+(pts[i+1]-pts[i])*(d/seg[i] if seg[i] else 0))
    out=[]
    for k in range(15):
        a,b=path[k],path[k+1]; out.append([a,min(h,max(a,b)+1.2),max(l,min(a,b)-1.2),b])
    out[min(range(15),key=lambda k:-out[k][1])][1]=h; out[min(range(15),key=lambda k:out[k][2])][2]=l
    return out
def leg(a,b,n,w=2.0):
    """n candles from a to b, overlapping, no FVG when step<=w."""
    r=[];s=(b-a)/n
    for k in range(n): o=a+s*k; c=o+s; r.append((o,max(o,c)+w,min(o,c)-w,c))
    return r
def base(anchor=True):
    H=[]
    # drifting oscillation; last high 90, last low 0, all candles overlapping
    for lo,hi in((22,72),(14,80),(8,86)):
        H+=leg(lo,hi,34,3)+leg(hi,lo-7,40,3)
    H+=leg(1,90,40,3)+leg(90,3,60,3)          # low = 0 (3-3)
    H+=leg(3,34,24,3)+leg(34,8 if anchor else 12,16,3)
    return H
def setup(p2=26,p1=46,leg1=True):
    H=[(8,9,-4,5.5),(5.5,6.3,2,3)]                 # sweep of 0 and close back; OB = bear candle 2.0..6.3
    H+=[(3,25,2.4,24)]                              # displacement
    H+=leg(24,p1,5,2)+leg(p1,p2,6,2)+leg(p2,66,9,2)+[(66,70,64,65),(65,66,60,61),(61,62,55,56),(56,57,50,51),(51,52,45,46)]
    return H
def approach(frm=46,to=11): return leg(frm,to,7,2)
# 1m retest patterns (o,h,l,c); OB 2.0..6.3
def bar(o,c,w=0.9): return [o,max(o,c)+w,min(o,c)-w,c]
def m1(kind='ok'):
    q=[bar(11,9.5),bar(9.5,7.5),bar(7.5,6.4),       # reaches OB here (low 5.5)
       bar(6.4,5.6),bar(5.6,4.9),[4.9,7.5,4.6,6.6],bar(6.6,7.6),bar(7.6,6.8)]  # pivot low ~4.0
    if kind=='nosweep': q+=[bar(6.8,6.2),[6.2,6.6,4.4,5.2]]
    else: q+=[bar(6.8,5.8),[5.8,6.0,3.1,5.0]]          # sweep, close back above
    if kind=='nomom':
        z=5.0
        for t in(6.4,7.8,9.2,10.6,12.0,13.4): q.append([z,t+.6,z-1.0,t]); z=t
    else: q+=[[5.0,9.6,4.8,9.4],[9.4,12.6,7.0,12.2],[12.2,14.4,11.0,13.6]]  # FVG: low 7.0 > high 6.0
    q+=[bar(13.6,12.2),bar(12.2,11.0),bar(11.0,10.2),[10.2,12.5,9.9,11.6],bar(11.6,13.2)]
    if kind=='nobos': q+=[[13.2,16.6,12.8,14.0],bar(14.0,13.0),bar(13.0,12.0),bar(12.0,11.4)]
    else: q+=[[13.2,17.6,12.8,17.0],[17.0,19.0,16.2,18.0],bar(18.0,16.6),bar(16.6,15.4),bar(15.4,15.0)]
    return q
COMPACT=[[8,8.4,5.5,6],[6,6.6,5,5.4],[5.4,6,4,5.2],[5.2,6.2,4.8,6],[6,6.6,5,5.6],[5.6,6,3.1,5],[5,10.4,4.8,10.2],[10.2,14.4,10,12.5],[12.5,13,10.5,11],[11,12,9.5,11.5],[11.5,14,10.8,13.6],[13.6,19,12.8,17],[17,17.5,14,14.5],[14.5,15,11,12],[12,12.2,6,8]]
def drift(z,n,to): return [x for r in leg(z,to,n,1.5) for x in host(*r)]
def pad(q):
    while len(q)%15: q.append(bar(q[-1][3],q[-1][3]+(0.3 if len(q)%2 else -0.3)))
    return q
def scen(n):
    if n=='A_long' or n=='A_short': h=base()+setup()+approach(); t=pad(m1())+drift(15,20,60)
    elif n=='neg_nosweep': h=base()+setup()+approach(); t=pad(m1('nosweep'))+drift(15,3,20)
    elif n=='neg_nomomentum': h=base()+setup()+approach(); t=pad(m1('nomom'))+drift(15,3,20)
    elif n=='neg_nobos': h=base()+setup()+approach(); t=pad(m1('nobos'))+drift(11,3,14)
    elif n=='neg_noanchor': # same shape but low never takes the liquidity level
        h=base(False); s=setup(); s[0]=(12,12.5,1.0,5.5); s[1]=(5.5,6.3,2,3); h+=s+approach(); t=pad(m1())+drift(15,3,20)
    elif n=='neg_premature': # leg-1 pullback enters the OB before confirmation; no later return
        h=base()+setup(p2=7.5); t=drift(46,20,60)
    elif n=='amb_pre_and_post': # returned before confirmation AND again after it
        h=base()+setup(p2=7.5)+approach(); t=pad(m1())+drift(15,20,60)
    elif n=='neg_invalid_before': # pullback breaks OB far side before confirmation, later perfect LTF pattern
        h=base()+setup(p2=1.0)+approach(); t=pad(m1())+drift(15,3,20)
    elif n=='neg_invalid_live': # first return smashes through the OB
        h=base()+setup()+approach(); t=host(11,12,-1,1)+host(1,12,0,11)+pad(m1())+drift(15,3,20)
    elif n=='neg_expired': # first return comes after 300 bars
        h=base()+setup()+leg(46,40,150,3)+leg(40,46,160,3)+approach(); t=pad(m1())+drift(15,3,20)
    elif n=='neg_duplicate': # second full pattern on the same OB later
        h=base()+setup()+approach(); t=pad(m1())+drift(15,8,45)+drift(45,8,11)+pad(m1())+drift(15,3,20)
    elif n=='char_stop_broken_after_arm': # touch arms; next bar breaks the stop; pattern forms afterwards
        h=base()+setup()+approach(46,8.5); t=host(8.5,9,4,5)+host(5,6,-1.5,1)+host(1,12,0.5,11)+pad(m1())+drift(15,20,60)
    elif n=='dup_same_bar': # first pattern completes, then the OB is touched again
        h=base()+setup()+approach(46,8.5); t=[list(x) for x in COMPACT]+drift(8,8,40)
    out=[x for r in h for x in host(*r)]+[list(x) for x in t]
    if n=='A_short': out=[[-o,-l,-hh,-c] for o,hh,l,c in out]
    return out
NAMES=['A_long','A_short','neg_nosweep','neg_nomomentum','neg_nobos','neg_noanchor','neg_premature','amb_pre_and_post','neg_invalid_before','neg_invalid_live','neg_expired','neg_duplicate']
if __name__=='__main__':
    os.makedirs('sc',exist_ok=True)
    for n in NAMES+['dup_same_bar','char_stop_broken_after_arm']:
        b=scen(n); open(f'sc/{n}.csv','w').write('\n'.join(','.join([str(T0+i*M)]+[f'{B+v*P:.5f}' for v in x]) for i,x in enumerate(b))+'\n'); print(n,len(b)//15)
