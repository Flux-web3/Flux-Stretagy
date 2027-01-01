"""10_SESSIONS_AND_TIMING.md. Part A from out/res_ses.json (no profit), Part B performance."""
import json,sess
R=json.load(open('out/res_ses.json')); DT=json.load(open('out/res_data.json')); W=sess.W; f=lambda v,n=1:'–' if v is None else f'{v:.{n}f}'; s=lambda v,n=2:'–' if v is None else f'{v:+.{n}f}'
def T(h,rows): return '| '+' | '.join(h)+' |\n'+'|---'*len(h)+'|\n'+'\n'.join('| '+' | '.join(map(str,r)) +' |' for r in rows)+'\n'
def A(o,x):
    d=o[x]; tot=lambda k:sum(o[k].values()) or 1
    t=T(['Window','Zones that began here','Setups confirmed','Orders placed','Filled within 24 h','Never filled','Stop already traded','Trades filled here','Trades per week'],[[w,o['zone_origin'].get(w,0),f"{o['zones'].get(w,0)} ({100*o['zones'].get(w,0)/tot('zones'):.0f}%)",d['placed'][w]['orders'],d['placed'][w]['filled'],d['placed'][w]['unfilled'],d['placed'][w]['past'],q['n'],f(q.get('perweek'),2)] for w,q in zip(W,d['fill'])])
    t+='\n'+T(['Window at fill','Median wait to fill, min','Median spread, pips','Median 15-minute range before the fill, pips','Trades ended by the stop','Stopped within 5 min','Stopped within 30 min','Opened beyond the stop','Largest such gap, pips','Price beyond the stop in that minute, median / 95%'],[[w,f(q.get('wait'),0),f(q.get('spread')),f(q.get('r15')),f(q.get('stopped'),0)+'%',f(q.get('q5'),0)+'%',f(q.get('q30'),0)+'%',f(q.get('gap'),0)+'%',f(q.get('gapmax')),f(q.get('over'))+' / '+f(q.get('over95'))] for w,q in zip(W,d['fill'])])
    return t
def cross(o,x,k,a,b): m=o[x][k]; return T([a+' ↓ / '+b+' →']+W,[[w]+[m[w][v] for v in W] for w in W])
def perf(o,x): return T(['Window at fill','Trades','Won','Average','95% range','99.2% range','Worst drop','Reached +3R','Random entry, +3R'],[[q['w'],q['n'],f(q.get('win'),0)+'%',s(q.get('exp'))+'R',f"{s(q.get('lo'))} to {s(q.get('hi'))}",f"{s(q.get('lo99'))} to {s(q.get('hi99'))}",f(q.get('dd'))+'R',f(q.get('w3'),0)+'%',f((o[x]['rand'].get(q['w']) or {}).get('rnd'),0)+'%'] for q in o[x]['fill']+[o[x]['all'],o[x]['same'],o[x]['cross']]])
def hours(o,x): return T(['Hour']+[f'{h:02d}' for h in range(24)],[[n]+[c['n'] for c in o[x]['hour '+z]] for n,z in(('UTC','UTC'),('London','Europe/London'),('New York','America/New_York'))])
