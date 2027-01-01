from dg_find import *
q,at=setup(); t,o,h,l,c=q.T; I=lambda s:int(np.flatnonzero(t==r.u(s))[0])
a=I('19 Nov 22:45'); e=I('01 Dec 14:00')
for n,v in(('3-swing',.843655),('20-swing',.841745),('previous day',.84002),('50-swing and 4h',.837695),('previous week',.81741)):
    w=[i for i in range(a,e) if l[i]<v]; k=[i for i in range(a,e) if c[i]<v]; print(n,v,'wick',f(t[w[0]]) if w else '-','close',f(t[k[0]]) if k else '-')
j=I('19 Nov 22:00'); m=max(range(a,e),key=lambda i:h[i]); print('highest before taken',f(t[m]),h[m],'lowest',l[a:e].min(),f(t[a+int(np.argmin(l[a:e]))]))
for n in(20,50):
    k=[i for i in np.flatnonzero(V.pivot(l,n,-1)) if t[i+n]+Q<=t[a]+Q]; print(n,f(t[k[-1]]),l[k[-1]])
A=I('28 Oct 18:45'); print('after visit 1, break of',[(v,f(t[[i for i in range(I('27 Oct 08:45'),A) if c[i]>v][0]])) for v in(.8284,.827885)])
print('wick example: high/low/close', q[I('28 Oct 23:30')])
