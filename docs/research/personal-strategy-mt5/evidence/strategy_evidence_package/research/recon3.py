"""Second program, all other result tables: count, wins, total and drawdown of every row recomputed from the raw events. Prints differences only, no result figures. Usage: recon3.py main|exposed|tf|gold"""
import json,sys,collections,csv
import recon2 as R
part=sys.argv[1]; bad=[]; n=0
def summary(tr):
    tr=sorted(tr,key=lambda x:x['fill']); v=[x['net'] for x in tr]; c=p=d=0.
    for y in v: c+=y; p=max(p,c); d=max(d,p-c)
    return dict(n=len(v),tot=sum(v),win=100*sum(y>0 for y in v)/max(1,len(v)),dd=d)
def cmp(tab,row,mine,ref):
    global n
    for k in('n','tot','win','dd') if ref.get('n') else ('n',):
        n+=1; a,b=mine[k],ref.get(k)
        # drawdown depends on the order of trades filled in the same minute; everything else does not
        if b is None or abs(a-b)>1e-6*max(1,abs(a)): bad.append([part,tab,row,k,a,b,''])
def ev(syms,tf,tag,keep):
    return {s:[g for g in R.events(s,tf,tag)[0] if keep(s,g['t'])] for s in syms}
def run(E,buf,ex,mode='D'):
    o=[]
    for s in E: o+=[dict(x,sym=s,d=k[2]) for k,x in R.study(s,buf,ex=='doc',E[s],mode)[0].items()]
    return o
prim=lambda s,t:s not in R.OLDP or t>=R.Y
if part in('main','exposed'):
    M=json.load(open('out/res_main.json'))
    if part=='main':
        E=ev(R.FX,'15_1','p',prim); T={}
        for r in M['modes']: T[r['mode'],r['exit']]=run(E,1,r['exit'],r['mode']); cmp('modes',r['mode']+r['exit'],summary(T[r['mode'],r['exit']]),r)
        for r in M['buf']: cmp('buffer',f"{r['buf']}{r['exit']}",summary(run(E,r['buf'],r['exit'])),r)
        for ex in('doc','3R'):
            t=T['D',ex]
            for k,r in M['pair'+ex].items(): cmp('pair'+ex,k,summary([x for x in t if x['sym']==k]),r)
            for k,r in M['dir'+ex].items(): cmp('direction'+ex,k,summary([x for x in t if x['d']==int(k)]),r)
            for k,r in M['opt'+ex].items(): cmp('source leg'+ex,k,summary([x for x in t if x['opt']==k]),r)
            for k,r in M['scalp'+ex].items(): cmp('scalp'+ex,k,summary([x for x in t if str(x['scalp'])==k]),r)
            cmp('set'+ex,'new',summary([x for x in t if x['sym'] not in R.OLDP and x['fill']<R.Y]),M['sets'+ex]['new']); cmp('set'+ex,'time',summary([x for x in t if x['fill']>=R.Y]),M['sets'+ex]['time'])
    else:
        E=ev(sorted(R.OLDP),'15_1','p',lambda s,t:t<R.Y)
        for ex in('doc','3R'):
            cmp('exposed',ex,summary(run(E,1,ex)),M['sets'+ex]['exposed'])
            for r in M['exposed_modes'+ex]: cmp('exposed modes'+ex,r['mode'],summary(run(E,1,ex,r['mode'])),r)
if part=='tf':
    c={}
    for r in json.load(open('out/res_tf.json'))['tf']:
        k=(r['tf'],r['tag'])
        if k not in c: c={k:ev(R.FX,*k,prim)}
        cmp('timeframes',f"{k} {r['exit']}",summary(run(c[k],1,r['exit'])),r)
if part=='gold':
    M=json.load(open('out/res_gold.json')); E=ev(['XAUUSD'],'15_1','p',lambda s,t:True)
    for r in M['buf']: cmp('gold buffer',f"{r['buf']}{r['exit']}",summary(run(E,r['buf'],r['exit'])),r)
    for r in M['modes']: cmp('gold modes',r['mode']+r['exit'],summary(run(E,5,r['exit'],r['mode'])),r)
R.X.clear(); csv.writer(open(f'out/discrepancies_tables_{part}.csv','w')).writerows([['part','table','row','field','expected (second program)','observed (study)','resolution']]+bad); print(part,'comparisons',n,'differences',len(bad),collections.Counter(x[3] for x in bad))
