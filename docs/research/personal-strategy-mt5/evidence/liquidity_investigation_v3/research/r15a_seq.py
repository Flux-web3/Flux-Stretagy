"""Description only: which level started the R15A setup, and where its four turning points are. No outcome is measured."""
import simx as X,levels as V,validate as W,numpy as np,datetime as D
f=lambda t:D.datetime.fromtimestamp(t/1000,D.timezone.utc).strftime('%d %b %H:%M')
z=1798156800000; t,S,B=V.build('USDCHF',15,W.START['USDCHF',z,15],z,keep=True); _,o,h,l,c=B
i=lambda s:int(np.searchsorted(t,int(D.datetime.strptime('2026 '+s,'%Y %d %b %H:%M').replace(tzinfo=D.timezone.utc).timestamp()*1000)))
print('ZONE meta p3 time',f(1798105500000))
piv=[(k,1,h[k]) for k in range(i('23 Dec 12:00'),i('24 Dec 12:00')) if h[k]>h[k-3:k].max() and h[k]>=h[k+1:k+4].max()]+[(k,-1,l[k]) for k in range(i('23 Dec 12:00'),i('24 Dec 12:00')) if l[k]<l[k-3:k].min() and l[k]<=l[k+1:k+4].min()]
piv.sort(); print([(f(t[k]),'H' if s>0 else 'L',round(p,6)) for k,s,p in piv])
L=[x for x in piv]
e=[x for x in L if x[1]==1 and t[x[0]]==1798105500000]
for p3 in e:
    for p2 in [x for x in L if x[1]==-1 and x[0]<p3[0]]:
        for p1 in [x for x in L if x[1]==1 and x[0]<p2[0]]:
            for p0 in [x for x in L if x[1]==-1 and x[0]<p1[0]]:
                q=(p1[2]-p2[2])/(p1[2]-p0[2]) if p1[2]>p0[2] else 9
                if abs(q-.4637681159)<1e-6: print('legs',[(f(t[x[0]]),round(x[2],6)) for x in(p0,p1,p2,p3)],'leg2 beyond',(c[p2[0]:p3[0]+4].max()-p1[2])/(p1[2]-p0[2]))
print('low-side levels that disappeared (taken) 23 Dec 12:00 - 24 Dec 09:00')
for k in range(i('22 Dec 12:00'),i('24 Dec 09:00')):
    a={(x[6]):x for x in S[k-1] if x[1]==-1}; b={x[6] for x in S[k]}
    for j,x in a.items():
        if j not in b and l[k]<x[0]: print(f(t[k]),x[2],round(x[0],6),'made',f(x[4]),'| bar o/h/l/c',*(round(v[k],6) for v in(o,h,l,c)))
print('equal low records'); seen=set()
for k in range(i('24 Dec 04:00'),i('24 Dec 15:00')):
    for x in S[k]:
        if x[2]=='Equal Low' and x[6] not in seen and x[4]>=t[i('24 Dec 04:00')]: seen.add(x[6]); print(f(t[k]+900000),x)
