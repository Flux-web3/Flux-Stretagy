"""Facts for the six answers. Fixed, already shown examples only. No trades, no statistics."""
from dg_find import *
q,at=setup('15 Aug 00:00'); t,o,h,l,c=q.T; I=lambda s:int(np.flatnonzero(t==r.u(s))[0])
H={n:np.flatnonzero(V.pivot(h,n,1)) for n in(3,20,50)}
print('D2: 50- and 20-candle highs around the visits')
for n in(20,50):
    for i in H[n]:
        if r.u('22 Oct 00:00')<=t[i]<=r.u('29 Oct 00:00'):
            b=[j for j in range(i+1,len(t)) if c[j]>h[i]]; w=[j for j in range(i+1,len(t)) if h[j]>h[i]]
            print(n,f(t[i]),round(h[i],6),'known',f(t[i+n]+Q),'first wick above',f(t[w[0]]) if w else '-','first close above',f(t[b[0]]) if b else '-')
for s in('27 Oct 07:45','28 Oct 18:45','28 Oct 20:45','28 Oct 22:00','28 Oct 23:30'):
    i=I(s); k=[j for j in H[50] if t[j+50]+Q<=t[i]+Q]; print(s,'low',round(l[i],6),'0.10 ATR pips',round(at[i]*1e3,2),'latest 50 high known',f(t[k[-1]]),round(h[k[-1]],6),'body low',round(min(o[i],c[i]),6))
print('R15A lows'); 
for s in('24 Dec 04:30','24 Dec 06:00','24 Dec 07:00','24 Dec 14:00'):
    i=I(s); k=[j for j in H[50] if t[j+50]+Q<=t[i]+Q]; print(s,round(l[i],6),round(c[i],6),'0.10 ATR pips',round(at[i]*1e3,2),'latest 50 high known',f(t[k[-1]]),round(h[k[-1]],6))
for s in('24 Dec 08:00','24 Dec 13:00'):
    i=I(s); k=[j for j in H[50] if t[j+50]+Q<=t[i]+Q]; print(s,'50 high known',round(h[k[-1]],6))
print('D6: turning highs 0.8670-0.8677 near B'); [print(f(t[i]),round(h[i],6),'0.10 ATR',round(at[i]*1e3,2)) for i in H[3] if t[i]>=r.u('19 Dec 00:00') and .8668<h[i]<.8678 and t[i]<r.u('24 Dec 12:45')]
