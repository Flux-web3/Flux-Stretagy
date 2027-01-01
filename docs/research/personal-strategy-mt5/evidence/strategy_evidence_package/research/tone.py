import sys,json,subprocess,os
s,tf,ltf,var,nm,inp=json.loads(sys.stdin.readline() if len(sys.argv)<2 else sys.argv[1]); o=f'out/t10/{nm}.json'
if os.path.exists(o): sys.exit()
f=f'sc/{s}'
if not os.path.exists(f+'.rng'): open(f+'.rng','w').write(subprocess.run(['python3','tobin.py',f+'.csv',f+'.bin'],capture_output=True,text=True).stdout)
a,b=open(f+'.rng').read().split(); b=str(int(b)-60000+int(ltf)*60000)
r=subprocess.run(['node','runs.mjs',f+'.bin',a,b,tf,ltf,'0.00001','forex','USD',f'pine/{"research_s" if var=="research" else var}.pine',o,inp,'L'],capture_output=True,text=True)
if r.returncode: print(nm,[l for l in r.stderr.split('\n') if 'rror' in l and len(l)<300][:2])
