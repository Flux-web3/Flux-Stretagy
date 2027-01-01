import json,sys,glob
for s in sys.argv[1:]:
    d=json.load(open(f'out/w/{s}.json')); print('##',s,'secs',d['secs'])
    def g(v):
        try: x=float(v); return f'{(x-1.1)*1e4:.1f}' if .9<x<1.3 else v
        except: return v
    for a in d['alerts']: 
        a=a.split('|'); b=d['ohlc'][0][0]; t=(int(a[2])-b)//900000; print(' ',a[1],'bar',t-1,' '.join(g(x) for x in a[3:])[:230])
