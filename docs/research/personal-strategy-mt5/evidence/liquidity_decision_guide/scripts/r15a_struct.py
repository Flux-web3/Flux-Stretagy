"""R15A only, description: which structure levels the source knows stood above the equal lows, and when candles closed beyond them. One known example; no trades, no statistics."""
import levels as V,simx as X,numpy as np,datetime as D
f=lambda t:D.datetime.fromtimestamp(t/1000,D.timezone.utc).strftime('%d %b %H:%M')
u=lambda s:int(D.datetime.strptime('2026 '+s,'%Y %d %b %H:%M').replace(tzinfo=D.timezone.utc).timestamp()*1000)
def B(tf,a='01 Dec 00:00',z='24 Dec 23:59'):
    A=V.raw('USDCHF'); A=A[(A[:,0]>=u(a))&(A[:,0]<u(z))]; return V.agg(A,V.keyof(A[:,0],tf))
if __name__=='__main__':
    q=B('15'); t,o,h,l,c=q.T; E0=u('24 Dec 04:30')
    print('--- 15m turning highs/lows by length (n candles each side)')
    for n in(3,20,50):
        for sg,x,nm in((1,h,'high'),(-1,l,'low')):
            k=[i for i in np.flatnonzero(V.pivot(x,n,sg)) if t[i]>=u('20 Dec 00:00') and t[i]<=u('24 Dec 12:00')]
            if n==3: k=[i for i in k if t[i]>=u('23 Dec 12:00')]
            for i in k:
                known=t[min(i+n,len(t)-1)]+900000
                j=np.flatnonzero((c>x[i]) if sg==1 else (c<x[i])); j=[m for m in j if t[m]>=max(t[i]+900000,E0)]
                w=np.flatnonzero((h>x[i]) if sg==1 else (l<x[i])); w=[m for m in w if m>i]
                print(n,nm,f(t[i]),round(x[i],6),'known',f(known),'| first traded beyond',f(t[w[0]]) if w else '-','| first close beyond from 04:30 on (candle)',f(t[j[0]]) if j else '-')
    for tf in('240','D'):
        z=B(tf,'01 Nov 00:00'); 
        for sg,x,nm in((1,z[:,2],'high'),(-1,z[:,3],'low')):
            k=[i for i in np.flatnonzero(V.pivot(x,3,sg)) if z[i,0]>=u('10 Dec 00:00')]
            for i in k:
                j=np.flatnonzero((c>x[i]) if sg==1 else (c<x[i])); j=[m for m in j if t[m]>=E0]; print('HTF',tf,nm,f(z[i,0]),round(x[i],6),'close beyond after 04:30',f(t[j[0]]) if j else '-')
    d=B('D'); print('days'); [print(f(r[0]),*(round(v,6) for v in r[1:])) for r in d[-5:]]
    m=(t>=E0)&(t<u('24 Dec 13:30')); i=np.argmax(h[m]); print('highest from 04:30 to 13:30',h[m].max(),f(t[m][i]))
    w=(t>=u('24 Dec 13:15')); [print(f(a),*(round(v,6) for v in b)) for a,b in zip(t[w],q[w][:,1:])]
