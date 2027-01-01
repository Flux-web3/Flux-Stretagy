import r15a_struct as r,levels as V,numpy as np
q=r.B('15'); t,o,h,l,c=q.T
k=[i for i in range(len(t)) if r.u('24 Dec 01:30')<=t[i]<=r.u('24 Dec 02:45')]
tr=np.maximum(h[1:],c[:-1])-np.minimum(l[1:],c[:-1]); 
a=np.zeros(len(t)); a[14]=tr[:14].mean()
for i in range(15,len(t)): a[i]=(a[i-1]*13+tr[i-1])/14
for i in k: print(r.f(t[i]),o[i],h[i],l[i],c[i],'body/ATR',round(abs(c[i]-o[i])/a[i],2),'share',round(abs(c[i]-o[i])/(h[i]-l[i]),2))
w=r.B('W' ,'01 Dec 00:00') if False else None
print('gap pips',(0.8674-0.86577)*1e4)
m=(t>=r.u('24 Dec 04:30'))&(t<r.u('24 Dec 07:00')); print('max close/high between visits',c[m].max(),h[m].max())
