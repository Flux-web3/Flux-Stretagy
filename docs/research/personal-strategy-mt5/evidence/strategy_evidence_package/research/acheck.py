"""Older documented scenarios (candles in ../work/sc) under the final research rules. Expected values from the rules, not copied from output.
name | inputs | expected"""
import json,sys,subprocess,os
D={"researchEntryMode":"D Order block preferred"}
cu=lambda c,d='Low':D|{"enableCustomLiquidity1":True,"customLiquidityPrice1":1.0978,"customLiquidityClass1":c,"customLiquidityDirection1":d}
PL=(-18.5,-22.0,-8.0,30.1); SC=(-18.5,-22.0,-8.0,32.0)
T=[('long',D,dict(path='A',plan=PL,nplan=1),'D-01 M-23 11A'),('long_S',D,dict(plan=PL,nplan=1),'D-02'),('fvgonly',D,dict(path='A'),'D-13 imbalance alone is momentum'),
('n_nosweep',D,dict(zones=0),'L-12 no grab'),('n_context',D,dict(zones=0),'L-22 session low only'),('n_context',cu('Context only'),dict(zones=0),'L-17'),('n_context',cu('Intermediate'),dict(path='A'),'L-17 L-18'),('n_context',cu('Long-term'),dict(path='A'),'L-17 L-18'),('n_context',cu('Long-term','High'),dict(longs=0),'L-18 wrong side'),
('n_nomom',D,dict(zones=0),'D-33 no momentum'),('n_share',D,dict(zones=0),'momentum body share'),('n_anchorinv',D,dict(path='A'),'deeper low keeps the grab'),
('n_dup',D,dict(nplan=1,plan=PL),'T-12'),('n_expired',D,dict(plan=None,exp=1),'L-08 block expiry'),('n_inv',D,dict(plan=None),'M-25'),('n_preinv',D,dict(plan=None),'broken before confirmation'),('n_overlap',D,dict(plan=None),'neighbour overlap'),('n_prem',D,dict(plan=None),'first return before confirmation'),
('n_noltfsweep',D,dict(sig=0,plan=None),'T-08 T-24'),('n_stopbreach',D,dict(breach=1,plan=None),'T-07'),('n_stopbreach_S',D,dict(breach=1,plan=None),'T-07'),
('n_notarget',D,dict(plan=(-18.5,-22.0,-8.0,18.9)),'P-121'),('n_wide',D,dict(sig=1,plan=None),'P-121 P-124 only target 4.6R away'),
('optB',D,dict(path='B'),'D-30 D-34'),('optB_S',D,dict(path='B'),'D-31'),('n_optBprot',D,dict(path='B',breach=1,plan=None),'D-30 protected low broken'),
('htf_up',D,dict(plan=PL),'P-87 continuation'),('htf_down',D,dict(htfrej=1,plan=None),'P-89 against strong trend'),('htf_down',D|{"enableHtfRegimeFilter":False},dict(htfrej=0),'P-95'),
('scalp',D,dict(scalp=1,plan=SC),'P-93 P-112 P-113'),('scalp_S',D,dict(scalp=1,plan=SC),'P-93 mirror'),('n_scalpstop',D,dict(scalp=1,plan=SC),'P-111'),('scalp',D|{"allowCountertrendScalps":False},dict(scalp=0,htfrej=1,plan=None),'P-102'),
('n_nobos',D,dict(path='A',zones=2),'D-23 replaced: leg 2 closes above the last high of the down-move'),('wickfirst',D,dict(path='A',zones=2),'D-23 replaced')]
nm=lambda i:f'{T[i][0]}.{i}'
def got(p,sg):
    A=[a.split('|') for a in json.load(open(p))['alerts']]; n=lambda k:sum(a[1]==k for a in A); Z=[a for a in A if a[1]=='ZONE']; P=[a for a in A if a[1]=='PLAN']
    return dict(zones=len(Z),longs=sum(a[7]=='1' for a in Z),path=''.join(sorted({a[16] for a in Z})),scalp=int(any(a[17]=='1' for a in Z)),plan=tuple(round((float(x)-1.1)*1e4*sg,1) for x in P[0][6:10]) if P else None,nplan=len(P),sig=int(n('SIG')>0),breach=int(n('STOPBREACH')>0),htfrej=int(n('HTFREJ')>0),exp=int(any(a[1]=='RES' and a[5]=='3' for a in A)))
if sys.argv[1]=='jobs':
    for i in range(len(T)): print(i)
elif sys.argv[1]=='run':
    i=int(sys.argv[2]); s,inp,_,_=T[i]; o=f'out/a10/{nm(i)}.json'
    if not os.path.exists(o):
        f=f'../work2/sc/{s}.csv'; f=f if os.path.exists(f) else f'../work/sc/{s}.csv'; b=f'scw/a{i}.bin'; a,z=subprocess.run(['python3','tobin.py',f,b],capture_output=True,text=True).stdout.split()
        r=subprocess.run(['node','runs.mjs',b,a,z,'15','1','0.00001','forex','USD','pine/research_s.pine',o,json.dumps(inp),'L'],capture_output=True,text=True)
        if r.returncode: print(nm(i),[l for l in r.stderr.split('\n') if 'rror' in l and len(l)<300][:2])
else:
    n=b=0
    for i,(s,inp,e,ref) in enumerate(T):
        g=got(f'out/a10/{nm(i)}.json',-1 if s.endswith('_S') else 1)
        for k,v in e.items():
            ok=g[k]==v if k!='plan' or not v or not g[k] else all(abs(x-y)<.11 for x,y in zip(g[k],v)); n+=1; b+=not ok
            if not ok or '-v' in sys.argv: print('ok ' if ok else 'BAD',s,ref,k,'got',g[k],'expected',v)
    print('documented scenarios',len(T),'assertions',n,'failed',b)
