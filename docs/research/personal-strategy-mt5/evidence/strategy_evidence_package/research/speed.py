"""research_s.pine = research_f.pine with the entry-timeframe requests moved to the top. Only pure input/validity lines move; no rule text changes."""
import re
L=open('pine/research_f.pine').read().split('\n')
want=[r'(bool enableEntryLtf[123]|string entryLowerTimeframe[123]) = input',r'bool entrySlot[123]Lower =',r'bool entrySlot[23]Duplicate =',r'bool entryTimeframeValid[123] =',r'string entrySlot[123]RequestTimeframe =',r'\[entryLtf[23]?Times, .*request\.security_lower_tf']
mv=[i for w in want for i,l in enumerate(L) if re.match(w,l)]; assert len(mv)==6+3+2+3+3+3,len(mv)
G={m for i in mv for m in re.findall(r'group=(\w+)',L[i])}; gi=[i for i,l in enumerate(L) if any(re.match(rf'(string )?{g} = ',l) for g in G)]; assert len(gi)==len(G),(G,gi)
top=next(i for i,l in enumerate(L) if l.startswith('indicator(')); 
while not L[top].rstrip().endswith(')'): top+=1
s=set(mv)|set(gi); out=L[:top+1]+[L[i] for i in gi]+[L[i] for i in sorted(mv)]+[l for i,l in enumerate(L) if i>top and i not in s]
assert sorted(out)==sorted(L); open('pine/research_s.pine','w').write('\n'.join(out)); print(len(L),len(out),'moved',len(s))
s=open('pine/research_s.pine').read(); s,n=re.subn(r'(?m)^(string \w+RequestTimeframe = .*\? \w+ : )timeframe\.period$',r'\1"M"',s); print('unused slots redirected',n); open('pine/research_s.pine','w').write(s)
s=open('pine/research_s.pine').read(); s,n=re.subn(r'calc_bars_count=100000\b','calc_bars_count=1000000',s); print('history limit lines',n); open('pine/research_s.pine','w').write(s)
