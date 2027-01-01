import numpy as np, sim
def mk(rows,sp=.0002):
    r=[]
    for i,(o,h,l,c) in enumerate(rows): r.append([i*60000.,o,h,l,c,o+sp,h+sp,l+sp,c+sp])
    return sim.prep(sim.Q(np.array(r)))
C0=dict(comm=0,slip=0,sp=0.); C1=dict(comm=.7,slip=.2,sp=0.); n=[0]
def ok(a,b,m): assert np.allclose(a,b,atol=1e-9),(m,a,b); n[0]+=1
P=1.1
u=lambda *v:tuple(P+x*1e-4 for x in v)
flat=[u(10,10,10,10)]*2
q=mk(flat+[u(10,10,4.0,5)]+[u(5,40,5,39)])       # bid low 4.0, ask low 6.0
f=sim.fill(q,1,0,P+6e-4,P); ok(f,(2,P+6e-4),'long limit needs the ask'); assert sim.fill(q,1,0,P+5.9e-4,P)=='unfilled'; n[0]+=1
ok(sim.manage(q,1,2,P+6e-4,P,P+24e-4,P+36e-4,C0,1e-4)[0],.5*3+.5*5,'half 3R half 5R')
ok(sim.manage(q,1,2,P+6e-4,P,P+24e-4,P+36e-4,C1,1e-4)[1],4-.7/6,'commission')
q=mk(flat+[u(10,10,4,5),u(5,30,-1,2)]); ok(sim.manage(q,1,2,P+6e-4,P,P+24e-4,P+30e-4,C0,1e-4)[0],-1,'stop first in a shared minute')
ok(sim.manage(q,1,2,P+6e-4,P,P+24e-4,P+30e-4,C1,1e-4)[1],-1-.9/6,'slippage and commission on a stop')
q=mk(flat+[u(10,10,4,5),u(-3,1,-4,0)]); ok(sim.manage(q,1,2,P+6e-4,P,P+24e-4,P+30e-4,C0,1e-4)[0],-9/6,'gap through the stop fills at the open')
q=mk(flat+[u(10,30,-1,5)]); ok(sim.manage(q,1,2,P+6e-4,P,P+24e-4,P+30e-4,C0,1e-4)[0],-1,'stop in the fill minute')
q=mk(flat+[u(10,30,4,29),u(29,29,28,28)]); ok(sim.race(q,1,2,P+6e-4,P)[1],23/6,'no target in the fill minute')
q=mk([u(2,2,2,2)]*3); f=sim.fill(q,1,0,P+6e-4,P); ok(f,(0,P+4e-4),'limit through the market fills at the better open'); assert sim.fill(q,1,0,P+6e-4,P+3e-4)=='past stop'; n[0]+=1
# short: sells at bid, exits at ask
q=mk([u(0,0,0,0)]*2+[u(0,5,0,4)]+[u(4,4,-30,-29)]); f=sim.fill(q,-1,0,P+5e-4,P+10e-4); ok(f,(2,-(P+5e-4)),'short limit on the bid')
ok(sim.manage(q,-1,2,f[1],P+10e-4,P-10e-4,P-20e-4,C0,1e-4)[0],.5*3+.5*5,'short exits on the ask')
q=mk([u(0,0,0,0)]*2+[u(0,5,0,4)]+[u(4,8.5,4,8)]); ok(sim.manage(q,-1,2,-(P+5e-4),P+10e-4,P-10e-4,P-20e-4,C0,1e-4)[0],-1,'short stop on the ask: bid 8.5 + 2 spread')
q=mk([u(9,9,9,9)]*3); assert sim.fill(q,1,0,P+6e-4,P,exp=120000)=='unfilled'; n[0]+=1
print('simulator checks passed:',n[0])
