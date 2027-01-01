"""Details of the chosen illustrations: source pairing, departures, candles. No trades."""
from dg_find import *
import csv
q,at=setup(); t,o,h,l,c=q.T; I=lambda s:int(np.flatnonzero(t==r.u(s))[0])
pl=np.flatnonzero(V.pivot(l,3,-1)); ph=np.flatnonzero(V.pivot(h,3,1)); 
def pools(P,x,a,b,sg):
    act=[]
    for i in range(I(a),I(b)+1):
        for p in act[:]:
            if (x[i]-p[0])*sg>0:
                act.remove(p)
                if p[3]>=t[I(a)]: print('   source: pool',round(p[0],7),'used up',f(t[i]),'extreme',round(x[i],6),'close',round(c[i],6),'WICK' if (c[i]-p[0])*sg<=0 else 'CLOSE BEYOND')
        k=i-3
        if k in P:
            pr=[p for p in P if p<k and k-p<=500 and abs(x[p]-x[k])<=.1*at[k]]
            if pr:
                m=pr[-1]; av=(x[m]+x[k])/2
                if not any(abs(av-p[0])<=.1*at[k] for p in act): act.append((av,m,k,t[i])); print('   source: pool',round(av,7),'from',f(t[m]),round(x[m],6),'+',f(t[k]),round(x[k],6),'known after',f(t[i]),'tol pips',round(.1*at[k]*1e4,2))
                else: print('   source: ignored, already tracked: turning point',f(t[k]),round(x[k],6))
print('LOWS Oct'); pools(set(pl),l,'27 Oct 00:00','29 Oct 03:00',-1) if False else pools(list(pl),l,'27 Oct 00:00','29 Oct 03:00',-1)
print('HIGHS Nov'); pools(list(ph),h,'04 Nov 00:00','06 Nov 12:00',1)
print('HIGHS 19 Nov'); pools(list(ph),h,'19 Nov 18:00','19 Nov 23:30',1)
def cand(a,b):
    for i in range(I(a),I(b)+1): print(f(t[i]),*(round(v,6) for v in q[i][1:]),'ATR%',round(abs(c[i]-o[i])/at[i],2),'share',round(abs(c[i]-o[i])/(h[i]-l[i]+1e-12),2))
cand('28 Oct 22:45','29 Oct 01:00'); print(); cand('01 Dec 13:30','01 Dec 15:15')
E3=[I(s) for s in('27 Oct 07:45','28 Oct 18:45','28 Oct 20:45','28 Oct 22:00','28 Oct 23:30')]
for a,b in zip(E3,E3[1:]): j=a+np.argmax(h[a:b+1]); print('between',f(t[a]),f(t[b]),'highest',round(h[j],6),f(t[j]),'lowest inside',round(l[a+1:b].min(),6))
z=r.B('240','01 Aug 00:00'); zh=np.flatnonzero(V.pivot(z[:,2],3,1)); d=r.B('D','01 Aug 00:00'); h20=np.flatnonzero(V.pivot(h,20,1)); h50=np.flatnonzero(V.pivot(h,50,1))
for a in E3[:4]:
    T=t[a]+4*Q; k=np.flatnonzero(d[:,0]<=T)[-1]; print('range highs known after visit',f(t[a]),'s20',last(h20,h,t,20,T)[0],'s50',last(h50,h,t,50,T)[0],'4h',last(zh,z[:,2],z[:,0],3,T,144e5)[0],'PDH',d[k-1,2])
print('== previous day level taken only by small closes (source strong test failed), newest first')
n=0
for k in range(len(d)-1,40,-1):
    for sg,lv in((1,d[k-1,2]),(-1,d[k-1,3])):
        m=np.flatnonzero((t>=d[k,0])&(t<d[k,0]+864e5)); x=h if sg==1 else l; w=[i for i in m if (x[i]-lv)*sg>0]
        if not w: continue
        i=w[0]
        if i+4>=len(t): continue
        cl=[(c[j]-lv)*sg>0 for j in range(i,i+4)]; st=[abs(c[j]-o[j])>=at[j] and abs(c[j]-o[j])/(h[j]-l[j])>=.65 for j in range(i,i+4)]
        if all(cl[:3]) and not any(st[:3]) and n<5: n+=1; print('day',f(d[k,0]),sg,lv,[(f(t[j]),round(c[j],6),round(abs(c[j]-o[j])/at[j],2)) for j in range(i,i+5)],'then back at',next((f(t[j]) for j in range(i+3,len(t)) if (c[j]-lv)*sg<0),'-'))
print('== R15A target side')
S=set()
for x in csv.DictReader(open('/tmp/claude-0/s/455726357394/scratchpad/liq/tables/levels_per_signal.csv')):
    if x['symbol']=='USDCHF' and x['timeframes']=='15_1' and x['signal_utc'].startswith('2026-12-24 12:4') and x['side']!='behind entry': S.add((float(x['distance_from_entry_R']),x['price'],x['record'],x['category'],x['name'],x['made_utc'],x['final_target']))
for x in sorted(S): 
    if x[0]<22: print(*x)
