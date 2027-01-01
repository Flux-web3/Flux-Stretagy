import simx as X,datetime as D
f=lambda t:D.datetime.fromtimestamp(t/1000,D.timezone.utc).strftime('%d %b %Y %H:%M')
Y=X.R.Y; o=[]; W=[]
for s in X.R.FX:
    P=X.prep(s,'15_1',1)
    for g in P:
        if g['plan'] and g['plan'][3] is None:
            v,p=X.pick(g,'tg','full',X.SETS['ALL']); m=(v>=10)&(v<=20)
            if m.any(): i=v[m].argmin(); o.append((g['t'],s,g['d'],g['plan'],float(v[m][i]),float(p[m][i])))
    t,_=X.run({s:P},('R3',))
    for x in t:
        g=x['g']; a,_=X.pick(g,'st','store',{'EQ'}); b,_=X.pick(g,'st','store',{'EQC'})
        if (a<0).any() and not (b<2).any(): W.append((x['fill'],s,x['d'],g['t'],g['plan'],float(a[a<0].max()),x['net']))
print('forgotten target',len(o)); 
for z in sorted(o)[-2:]: print(f(z[0]),z)
print('eq between entry and stop, no clean',len(W))
for z in sorted(W)[-2:]: print(f(z[3]),z)
