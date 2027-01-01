"""research.pine -> proposed canonical file: research log messages removed, nothing else."""
import re,difflib,subprocess
s=open('pine/research.pine').read().split('\n')
def cut(a,b_incl,n=1):
    global s
    i=[k for k,l in enumerate(s) if a in l]; assert len(i)==n,(a,len(i))
    for k in i[::-1]:
        e=k
        while b_incl not in s[e]: e+=1
        del s[k:e+1]
cut('if (scannerState.direction == 1 and lowerBullWickSequence and not ltfBullReady)','"T|LTFREJ|')
cut('string levelList = ""','"T|SIG|')
cut('if barstate.isconfirmed and array.size(firstLegEntryObIds) > 0','"T|RES|',1) if sum('if barstate.isconfirmed and array.size(firstLegEntryObIds) > 0' in l for l in s)==1 else None
s=[l for l in s if 'alert("T|' not in l]
ind=lambda l:len(l)-len(l.lstrip())
while True:                                    # drop blocks left empty
    ch=False
    for i in range(len(s)-1,-1,-1):
        l=s[i].strip()
        if l.startswith(('if ','for ','else')) and not l.startswith('//'):
            j=i+1
            while j<len(s) and not s[j].strip(): j+=1
            if j>=len(s) or ind(s[j])<=ind(s[i]): del s[i]; ch=True; print('empty block removed:',l[:90])
    if not ch: break
t='\n'.join(s).rstrip()+'\n'; assert '"T|' not in t; assert not re.search(r'\brule[A-Z]',t); t=re.sub(r'\bresearch([A-Z])',r'rule\1',t); assert not re.search(r'(?i)research',t),re.findall(r'(?i).*research.*',t)[:5]; open('pine/proposed.pine','w').write(t); print(len(s))
