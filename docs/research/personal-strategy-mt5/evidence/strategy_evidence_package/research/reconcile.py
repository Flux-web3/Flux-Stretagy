"""Independent reconciliation. Uses no module of the study: only the manifest, the raw minute files, the event files, the exported trades and the summary files."""
import json,os,sys,csv,collections,math,numpy as np
bad=[]; jobs=[l.split() for l in open('mjobs2') if l.strip()]; print('manifest lines',len(jobs),'distinct',len({tuple(j) for j in jobs}))
name=lambda j:f'{j[0]}.{j[4]}_{j[5]}.{j[6]}.{j[2]}.{j[3]}.json'
exp={name(j) for j in jobs}; got={f for f in os.listdir('ev2') if f.endswith('.json')}; print('expected files',len(exp),'found',len(exp&got),'missing',len(exp-got),'unexpected',len(got-exp),'left-over error or temp files',[f for f in os.listdir('ev2') if not f.endswith('.json')][:5]); bad+=sorted(exp-got)+sorted(got-exp)
M={}; ev=collections.Counter(); win=collections.defaultdict(list); H=0; out_of=0; order=0
for j in jobs:
    s,ws,st,en,tf=j[0],int(j[1]),int(j[2]),int(j[3]),int(j[4]); win[s,j[4],j[5],j[6]].append((st,en))
    if s not in M: M[s]=np.fromfile(f'm1/{s}.bin','<f8').reshape(-1,5)[:,0]
    f='ev2/'+name(j)
    try: r=json.load(open(f))
    except Exception as e: bad.append((f,str(e))); continue
    t=M[s]; ms=tf*60000; a,b=np.searchsorted(t,[ws//ms*ms,en]); n=len(np.unique(t[a:b]//ms))
    if n!=r['bars']: bad.append((f,'candles',n,r['bars']))
    p=[m.split('|') for m in r['alerts']]; T=[int(x[2]) for x in p]; order+=any(y<x for x,y in zip(T,T[1:])); out_of+=sum(x>en+ms or x<ws for x in T); ev.update(x[1] for x,y in zip(p,T) if st<y<=en); H+=1
for k,v in win.items():
    v=sorted(set(v))
    for (a,b),(c,d) in zip(v,v[1:]):
        if b!=c: bad.append((k,'window join',b,c))
print('readable files',H,'events outside the run window',out_of,'files with events out of time order',order); print('series',len(win)); print('events inside windows',dict(ev))
print('PROBLEMS',len(bad)); [print('  ',x) for x in bad[:20]]
if len(sys.argv)>1:   # trades and summaries
    S=json.load(open('out/res_main.json')); G=json.load(open('out/res_gold.json')); Q={}
    for nm,ex in(('fx_primary','doc'),('fx_primary','3R'),('gold','doc'),('gold','3R')):
        R=list(csv.DictReader(open(f'out/trades_{nm}_{ex}.csv'))); err=0; used=collections.defaultdict(list)
        for x in R:
            s=x['symbol']; d=int(x['direction']); 
            if s not in Q: Q[s]=np.load(f'm1/{s}_q.npy')
            q=Q[s]; pip=.1 if s=='XAUUSD' else .01 if s.endswith('JPY') else .0001; slip,comm=(.5,.7) if s=='XAUUSD' else (.2,.7); lim,px,st=map(float,(x['limit'],x['fill_price'],x['stop'])); used[s].append((int(x['order_ms']),int(x['exit_ms'])))
            i=np.searchsorted(q[:,0],int(x['order_ms'])); f=None
            for k in range(i,len(q)):                     # 1 bo 2 bh 3 bl 4 bc 5 ao 6 ah 7 al 8 ac
                if q[k,0]>=int(x['order_ms'])+864e5: break
                if (d==1 and q[k,7]<=lim) or (d==-1 and q[k,2]>=lim): f=k; break
            if f is None or int(q[f,0])!=int(x['fill_ms']): err+=1; bad.append((nm,ex,s,x['fill_ms'],'fill time')); continue
            p=min(lim,q[f,5]) if d==1 else max(lim,q[f,1])
            if abs(p-px)>1e-9: err+=1; bad.append((nm,ex,s,'fill price',p,px)); continue
            if ex=='3R':                                  # whole trade again, one minute after the other
                r=abs(p-st); tp=lim+d*3*abs(lim-st); g=None
                for k in range(f,len(q)):
                    if q[k,0]>=q[f,0]+120*864e5: g=d*((q[k-1,4] if d==1 else q[k-1,8])-p); sl=0; break
                    if d==1 and q[k,3]<=st: g=min(st,q[k,1])-p; sl=slip; break
                    if d==-1 and q[k,6]>=st: g=p-max(st,q[k,5]); sl=slip; break
                    if k>f and (q[k,2]>=tp if d==1 else q[k,7]<=tp): g=d*(tp-p); sl=0; break
                else: g=d*((q[-1,4] if d==1 else q[-1,8])-p); sl=0
                nr=(g-(sl+comm)*pip)/r
                if abs(nr-float(x['net_r']))>1e-6 or abs(g/r-float(x['gross_r']))>1e-6: err+=1; bad.append((nm,ex,s,'result differs'))
        for s,v in used.items():
            v.sort(); bad+=[(nm,ex,s,'two trades at once',a,b) for a,b in zip(v,v[1:]) if b[0]<a[1]]
        n=[float(x['net_r']) for x in sorted(R,key=lambda x:int(x['fill_ms']))]; eq=pk=dd=0.
        for v in n: eq+=v; pk=max(pk,eq); dd=max(dd,pk-eq)
        W=sum(v for v in n if v>0); L=-sum(v for v in n if v<0); mine=dict(n=len(n),tot=sum(n),exp=sum(n)/max(1,len(n)),win=100*sum(v>0 for v in n)/max(1,len(n)),pf=W/L if L else None,dd=dd)
        ref=next(z for z in (S if nm!='gold' else G)['modes' if nm!='gold' else 'buf'] if z['exit']==ex and (z.get('mode')=='D' if nm!='gold' else z['buf']==5))
        diff=[k for k in mine if (mine[k] is None)!=(ref.get(k) is None) or mine[k] is not None and abs(mine[k]-ref[k])>1e-6*max(1,abs(mine[k]))]
        print(nm,ex,'trades',len(R),'re-simulated differences',err,'summary fields that differ',diff); bad+=[(nm,ex,'summary',k) for k in diff]
    print('PROBLEMS IN TOTAL',len(bad)); [print('  ',x) for x in bad[:20]]
