import json,os
def s(p):
    if not os.path.exists(p): return None
    A=[a.split('|') for a in json.load(open(p))['alerts']]; g=lambda v:round((float(v)-1.1)*1e4,1)
    n=lambda k:sum(a[1]==k for a in A)
    return dict(zones=n('ZONE'),path=''.join(sorted({a[16] for a in A if a[1]=='ZONE'})),scalp=sum(a[1]=='ZONE' and a[17]=='1' for a in A),wick=n('WICKONLY'),small=n('SMALLBREAK'),htfrej=n('HTFREJ'),arm=n('ARM'),sig=n('SIG'),plan=[tuple(g(x) for x in a[6:10]) for a in A if a[1]=='PLAN'])
for f in sorted(os.listdir('out/w')):
    a,b=s('out/w/'+f),s('out/w2/'+f); print('SAME ' if a and b and (a|{'path':0})==(b|{'path':0}) else 'CHANGED',f[:-5],b if a==b else (a,b))
