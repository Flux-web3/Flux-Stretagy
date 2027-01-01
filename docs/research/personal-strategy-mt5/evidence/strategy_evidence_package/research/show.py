import json,sys
for s in sys.argv[1:]:
    d=json.load(open(f'out/{s}.json')); print('##',s,d['secs'],d['bars'])
    for a in d['alerts']:
        if 'WICKONLY' in a or 'HTFREJ' in a: pass
        print('  ',a[:330])
