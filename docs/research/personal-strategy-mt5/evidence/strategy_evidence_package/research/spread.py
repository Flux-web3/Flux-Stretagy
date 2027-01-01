"""Plan Amendment 7: MT5 stop-trigger conventions on the recorded bid and ask. Counts only, no results. Writes out/res_spread.json"""
import origin as O,evalr as E,sim,json,numpy as np
from ses import prim,FX
def bidlevel(s,q):
    """bid high (short) / low (long) of the 15m candle whose midpoint extreme is the study's structural level"""
    k=O.level_candle(s['sym'],int(s['key'][1]),s['d'],s['ref'])
    return None if k is None else float(O.bars(s['sym'])[4 if s['d']==1 else 3][k])
LOG=[]   # one line per order, for the independent check
def go(S,bufs):
    out=[]
    for b in bufs:
        for d in(-1,1):
            c=dict(buf=b,d=d,signals=0,nolevel=0,invalid_spread=0,invalid_bid=0,unfilled=0,filled=0,stopped=0,spread_only=0,never24=0,spr=[],left=[]); done=set()
            for s in S:
                if s['d']!=d or s['scalp'] or s['key'] in done: continue
                p=E.plan(s,'D',b)
                if isinstance(p,str): continue
                done.add(s['key']); c['signals']+=1; q=E.quotes(s['sym']); pip=sim.PIP(s['sym']); L=bidlevel(s,q)
                k0=[s['sym'],int(s['key'][1]),d,b]
                if L is None: c['nolevel']+=1; LOG.append(k0+['nolevel']); continue
                st=L-d*b*pip; e=p[0]; i=np.searchsorted(q.t,s['t']+60000); z=np.searchsorted(q.t,s['t']+60000+864e5)
                if i>=z: c['unfilled']+=1; LOG.append(k0+['unfilled']); continue
                bo,ao=q.b[i,0],q.a[i,0]
                if d==-1:
                    if bo>=st: c['invalid_bid']+=1; LOG.append(k0+['invalid_bid']); continue
                    if ao>=st: c['invalid_spread']+=1; LOG.append(k0+['invalid_spread']); continue
                    f=sim.first(q.b[i:z,1]>=e)                       # a sell limit fills on bid
                else:
                    if bo<=st: c['invalid_bid']+=1; LOG.append(k0+['invalid_bid']); continue
                    f=sim.first(q.a[i:z,2]<=e)                       # a buy limit fills on ask
                if f is None: c['unfilled']+=1; LOG.append(k0+['unfilled']); continue
                c['filled']+=1; k=i+f; end=np.searchsorted(q.t,q.t[k]+120*864e5); en=max(e,q.b[k,0]) if d==-1 else min(e,q.a[k,0]); r=abs(en-st)
                # exit at 3R or at the stop, whichever comes first; the stop wins inside one minute
                if d==-1: hs=sim.first(q.a[k:end,1]>=st); ht=sim.first(q.a[k+1:end,2]<=en-3*r)
                else: hs=sim.first(q.b[k:end,2]<=st); ht=sim.first(q.b[k+1:end,1]>=en+3*r)
                if hs is None or(ht is not None and ht+1<hs): LOG.append(k0+['not stopped']); continue
                c['stopped']+=1; h=k+hs; sp=(q.a[h,0]-q.b[h,0])/pip; c['spr'].append(sp); c['left'].append(b-sp if d==-1 else b)
                LOG.append(k0+['stopped',int(q.t[h])])
                if d==-1 and q.b[h,1]<st:
                    c['spread_only']+=1; y=np.searchsorted(q.t,q.t[h]+864e5); nv=bool(q.b[h:y,1].max()<st); c['never24']+=nv; LOG[-1][4]='spread only, never within 24h' if nv else 'spread only'
            for k in('spr','left'): v=c.pop(k); c[k]=[float(np.percentile(v,x)) for x in(5,50,95)] if v else None
            out.append(c)
    return out
if __name__=='__main__':
    S=[]
    for s in FX: S+=[x for x in E.load(s,'15_1')[0] if prim(x)]
    k=lambda s:(s['it'],s['slot']); S.sort(key=k); json.dump(dict(fx=go(S,(.5,1,1.5,2,2.5,3)),gold=go(sorted(E.load('XAUUSD','15_1')[0],key=k),(1,5,10))),open('out/res_spread.json','w')); json.dump(LOG,open('out/spread_events.json','w')); print('done')
