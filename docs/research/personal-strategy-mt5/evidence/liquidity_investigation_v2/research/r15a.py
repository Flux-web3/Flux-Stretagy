import pickle,json,numpy as np,datetime as D,simx as X,levels as V
f=lambda t:D.datetime.fromtimestamp(t/1000,D.timezone.utc).strftime('%d %b %Y %H:%M')
def show(sym,key):
    G=X.prep(sym,'15_1',1); g=[x for x in G if key(x) and x['plan']][0]; e,s,t1,fin=g['plan']; d=g['d']; r=g['r']; pip=X.R.P(sym); at=g['t']+60000
    print('\n==',sym,'long' if d==1 else 'short','signal',f(g['t']),'1m',f(g['it']),'entry',e,'stop',s,'risk pips',r/pip,'3R',t1,'final',fin,'%.1fR'%(abs(fin-e)/r if fin else 0),'structure',g['ref'])
    for nm in('store','full'):
        for x in sorted(g[nm],key=lambda x:-d*x[0]):
            p,dr,k=x[0],x[1],x[2]; b=d*(s-p)/r; m=d*(p-e)/r
            if (dr!=d and -1<=b<4) or (dr!=-d and 0<m<13 and nm=='store'): print(nm,'%-24s'%k,'%.6f'%p,'made',f(x[3]),'known',f(x[4]),'| from entry %.2f pips %.2fR | beyond stop %.2f pips %.2fR'%(d*(e-p)/pip,d*(e-p)/r,d*(s-p)/pip,b) if m<0 else '| target side %.2fR'%m,'' if fin is None else '| to final %.1f pips'%(abs(fin-p)/pip))
    q=X.R.quote(sym); T=q[:,0]; st,x=X.trade(sym,g,at,[(1.,t1)]); print(st, {k:x[k] for k in('fill','exit','net','stopped')} if x else '', f(x['fill']) if x else '',f(x['exit']) if x else '')
    return g,x
import sys
if __name__=='__main__':
    g,x=show('USDCHF',lambda x:abs((x['plan'] or (0,))[0]-.864575)<1e-6 and x['t']>1797e9)
    q=X.R.quote('USDCHF'); T=q[:,0]; j=int(np.searchsorted(T,x['exit'])); mid=(q[:,3]+q[:,7])/2; k=j+int(np.argmax(mid[j:]<.863615)); print('mid below all three lows at',f(T[k]),'minutes after stop',(T[k]-x['exit'])/6e4); w=mid[j:j+7200]; print('lowest mid in following',len(w),'min',w.min(),f(T[j+int(w.argmin())]),'high after that low within data',((q[j+int(w.argmin()):,2]+q[j+int(w.argmin()):,6])/2).max())
    A=V.raw('USDCHF'); A=A[(A[:,0]>=1798070400000-36e5*4)&(A[:,0]<1798131600000)]; B=V.agg(A,V.keyof(A[:,0],'15')); 
    for b in B:
        if b[3]<.86395: print(f(b[0]),'low',round(b[3],6))
    # real short: last filled short in the 3R test with clean equal highs 0-0.5R beyond the stop
    c=[]
    for s in X.R.FX:
        P=X.prep(s,'15_1',1); tr,_=X.run({s:P},('R3',))
        for t in tr:
            g=t['g']; v,p=X.pick(g,'st','store',{'EQC'})
            if t['d']==-1 and ((v>=0)&(v<=.5)).any(): c.append((t['fill'],s,g['t'],g['plan'][0],t['net']))
    c.sort(); print(len(c),c[-3:]); L=c[-1]; show(L[1],lambda x:x['t']==L[2] and x['plan'] and x['plan'][0]==L[3])
