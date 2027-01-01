"""Plants eleven faults (the first nine, plus a wrong origin candle and a wrong origin session) in a copy of the exported results and shows that recon2.py reports each one. Prints fields only."""
import csv,json,shutil,subprocess,collections,os
def fresh():
    for f in os.listdir('out'):
        if f.startswith(('trades_','funnel_')) or f in('res_gap.json','spread_events.json','ses_items.json'): shutil.copy('out/'+f,'fault/out/'+f)
fresh(); p='fault/out/trades_fx_primary_3R.csv'; R=list(csv.reader(open(p))); h=R[0]; c=h.index; B=R[1:]
def sh(i,k,f): B[i][c(k)]=f(B[i][c(k)])
sh(0,'fill_ms',lambda v:str(int(v)+60000)); sh(1,'fill_price',lambda v:str(float(v)*1.001)); sh(2,'stop',lambda v:str(float(v)*1.0001)); sh(3,'net_r',lambda v:str(float(v)+1)); sh(4,'fill_session',lambda v:'Asia only' if v!='Asia only' else 'London only'); B.append(list(B[5])); lost=B.pop(6)
csv.writer(open(p,'w',newline='')).writerows([h]+B)
g=json.load(open('fault/out/res_gap.json')); g['gap']['3R']['list'].append([B[7][0],int(B[7][2]),int(B[7][1]),1,1]); json.dump(g,open('fault/out/res_gap.json','w'))
s=json.load(open('fault/out/spread_events.json')); i=next(i for i,x in enumerate(s) if x[4]=='stopped'); s[i][4]='spread only'; json.dump(s,open('fault/out/spread_events.json','w'))
z=json.load(open('fault/out/ses_items.json')); z['zones'][3][3]+=900000; z['trades'][4][5]='Outside all' if z['trades'][4][5]!='Outside all' else 'Asia only'; json.dump(z,open('fault/out/ses_items.json','w'))
subprocess.run(['python3','../recon2.py'],cwd='fault',stdout=subprocess.DEVNULL,check=True)
C=collections.Counter((r['area'],r['field']) for r in csv.DictReader(open('fault/out/discrepancies.csv')))
for k,v in C.items(): print(v,*k,sep=' | ')
