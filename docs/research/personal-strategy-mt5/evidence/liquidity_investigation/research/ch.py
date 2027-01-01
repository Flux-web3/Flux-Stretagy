import sys,os,json,datetime as DT,html
L_='/tmp/claude-0/s/455726357394/scratchpad/liq/'; W2='/tmp/claude-0/s/455726357394/scratchpad/work2/'
import simx as X,levels as V,numpy as np
sys.path.insert(0,W2); os.chdir(W2); import viz as Z; os.chdir(L_)
P,note,fig,esc=Z.P,Z.note,Z.fig,Z.esc
tbl=lambda rows,w=1090:'<div class="pan" style="padding:8px 14px"><table style="border-collapse:collapse;font-size:14px;width:%dpx">'%w+''.join('<tr>'+''.join(f'<{"th" if i==0 else "td"} style="text-align:left;padding:6px 12px;border-bottom:1px solid #dfe4ea">{c}</{"th" if i==0 else "td"}>' for c in r)+'</tr>' for i,r in enumerate(rows))+'</table></div>'
u=lambda s:int(DT.datetime.strptime('2026 '+s,'%Y %d %b %H:%M').replace(tzinfo=DT.timezone.utc).timestamp()*1000)
lab=lambda t:DT.datetime.fromtimestamp(t/1000,DT.timezone.utc).strftime('%d %b %H:%M')
def bars(s,tf,a,b,base):
    A=V.raw(s); A=A[(A[:,0]>=a)&(A[:,0]<b)]; B=np.array(V.agg(A,V.keyof(A[:,0],str(tf)))); pip=X.R.P(s)
    return dict(p=[[(v-base)/pip for v in x[1:5]] for x in B],t=[int(x[0]) for x in B],base=base,pip=pip,dig=3 if pip==.01 else 5,lab=lab)
def ix(q,t): return max(0,int(np.searchsorted(q['t'],t,'right'))-1)
def lines(q,base,pip,rows):
    n=len(q['p'])-1; return [('lvl',(p-base)/pip,max(0,ix(q,a)),n if b is None else ix(q,b),c,l,pos,da) for p,a,b,c,l,pos,da in rows]
CHK='Prices are the recorded candles (middle of bid and ask), times UTC. Levels were rebuilt from the raw candles and compared with the lists the test wrote. Simulated: no order was ever sent.'
def l1():
    b=.864575; pip=1e-4; q=bars('USDCHF',15,u('24 Dec 01:00'),u('24 Dec 17:30'),b); m=bars('USDCHF',1,u('24 Dec 12:35'),u('24 Dec 14:20'),b); w=bars('USDCHF',60,u('17 Dec 08:00'),u('24 Dec 22:00'),b); S=u('24 Dec 12:46')
    a=P(q,0,len(q['p'])-1,1130,470,'15m · times UTC',lines(q,b,pip,[(b,S,None,'ink','ENTRY 0.864575','r','none'),(.86391,S,None,'stop','STOP 0.863910','r','none'),(.863615,u('24 Dec 04:30'),None,'sweep','three equal lows 0.863615 to 0.863625','lb','6 4')])+[('m','1',ix(q,u('24 Dec 04:30')),(.863615-b)/pip,0,40),('m','2',ix(q,u('24 Dec 06:00')),(.863625-b)/pip,0,40),('m','3',ix(q,u('24 Dec 07:00')),(.863625-b)/pip,0,40),('m','4',ix(q,u('24 Dec 14:00')),(.863515-b)/pip,-30,34)],-37,14,'A · How the lows formed, and what happened','')
    c=P(m,0,len(m['p'])-1,1130,350,'1m · times UTC',lines(m,b,pip,[(b,S,None,'ink','ENTRY','r','none'),(.86391,S,None,'stop','STOP','r','none'),(.863625,u('24 Dec 12:35'),None,'sweep','equal lows: 2.85 to 2.95 pips below the stop','lb','6 4')])+[('v',ix(m,u('24 Dec 13:03')),'filled 13:03'),('v',ix(m,u('24 Dec 13:34')),'stopped 13:34'),('v',ix(m,u('24 Dec 14:09')),'lows taken 14:09',0,'end')],-14,12,'B · The entry in close-up','')
    T=[(.8658815,'equal highs 1.97R'),(.8674,'daily, session, swing highs 4.25R; Asia open 3.92R'),(.8694225,'equal highs, PDH 7.29R'),(.870305,'daily, session, swing highs 8.62R'),(.8718925,'FINAL TARGET USED: equal highs 11.0R')]
    n=len(w['p'])-1; e=P(w,0,n,1130,430,'1h · times UTC',lines(w,b,pip,[(b,S-864e5,None,'ink','ENTRY','l','none')]+[(p,S-3*864e5,None,'tgt',l,'l','6 4') for p,l in T]+[(.86259,S-2*864e5,None,'sweep','daily, session, swing lows: 1.98R beyond the stop','lb','6 4')]),None,None,'C · The main untouched levels around this long','Several levels at one price are written once. The test looked only at levels 10R to 20R away for the final target.')
    fig('L1','The refused long, rebuilt from raw prices','USDCHF, 24 December 2026. The trade in chart R15A.',[a,c,e,tbl([['Distance of the three lows','Pips','In risk (1R = 6.65 pips)'],['Below the entry','9.50 to 9.60','1.43R to 1.44R'],['Below the stop','2.85 to 2.95','0.43R to 0.44R'],['From the final target, 0.871893','82.7 to 82.8','12.4R']])],
    [note(1,'First low 0.863615','04:30','R','raw candles'),note(2,'Second low 0.863625','06:00. 0.1 pip higher. Known as a pair at 06:45.','R'),note(3,'Third low 0.863625','07:00. Known at 07:45. No candle went below until after the stop.','R'),note(4,'The lows were taken','14:09, 35 minutes after the stop. Price fell to 0.861345 by 15:18.','R'),note('','Was the stop in the way?','Yes. The stop was between price and the lows. Price could not reach them without hitting it first.','R'),note('','Why the code allowed it','It stored these lows, but only as context. The order step looks at levels on the target side only. No line compares lows behind the stop with the entry.','I','source lines 1134, 1945'),note('','Not proof','One example. Chart L5 shows how often this happens in general.','N')],CHK,('stop','tgt'),badge='real')
def l2():
    b=.540855; pip=1e-4; q=bars('NZDUSD',15,u('03 Dec 04:00'),u('08 Dec 14:00'),b); m=bars('NZDUSD',1,u('07 Dec 21:00'),u('08 Dec 08:30'),b); S=u('07 Dec 21:16')
    a=P(q,0,len(q['p'])-1,1130,480,'15m · times UTC',lines(q,b,pip,[(b,S,None,'ink','ENTRY','r','none'),(.54118,S,None,'stop','STOP','l','none'),(.541235,u('03 Dec 10:00'),None,'sweep','equal highs 0.541235','l','6 4'),(.53697,S-864e5//2,None,'tgt','FINAL TARGET 0.536970 = 12.0R','lb','6 4')]),-44,16,'A · The equal highs are four days old','')
    c=P(m,0,len(m['p'])-1,1130,350,'1m · times UTC',lines(m,b,pip,[(b,S,None,'ink','ENTRY 0.540855','l','none'),(.54118,S,None,'stop','STOP 0.541180','lb','none'),(.541235,u('07 Dec 21:00'),None,'sweep','equal highs 0.541235: 0.55 pips above the stop','l','6 4')])+[('v',ix(m,u('08 Dec 06:16')),'filled 06:16',0,'end'),('v',ix(m,u('08 Dec 07:28')),'stopped 07:28')],None,None,'B · The entry in close-up','')
    fig('L2','The same situation for a short','NZDUSD, 7 and 8 December 2026. Chosen by a fixed rule: the last filled short of the 3R test with clean equal highs up to 0.5R beyond the stop.',[a,c,tbl([['Distance of the equal highs','Pips','In risk (1R = 3.25 pips)'],['Above the entry','3.80','1.17R'],['Above the stop','0.55','0.17R'],['From the final target','42.7','13.1R']])],
    [note('','The two highs','Both formed on 3 December between 10:00 and 11:00. Known at 11:45. Untouched for four days.','R'),note('','They are also other levels','The same price is the London high and a swing high. One price, several categories.','R'),note('','Result','−1.28R. Costs are large here because the risk is only 3.25 pips.','R'),note('','Mirror of L1','Equal highs just above a short, instead of equal lows just below a long.','A','your correction'),note('','What this raises','Do levels from four days ago count like those from this morning?','U','decision 5')],CHK,('stop','tgt'),badge='real')
def l3():
    b=206.7835; pip=.01; q=bars('GBPJPY',15,u('22 Dec 08:00'),u('24 Dec 12:00'),b); S=u('23 Dec 10:46')
    a=P(q,0,len(q['p'])-1,1130,440,'15m · times UTC',lines(q,b,pip,[(b,S,None,'ink','ENTRY 206.784','r','none'),(206.85,S,None,'stop','STOP 206.850','r','none'),(206.793,u('23 Dec 09:00'),S,'sweep','equal highs 206.793','l','6 4'),(206.898,u('22 Dec 21:45'),S,'sweep','Asia high 206.898','l','6 4'),(206.584,S,None,'tgt','3R','rb','6 4')]),None,None,'A · Short that won: +2.89R at 3R','Equal highs lie between entry and stop, 0.14R above the entry. Older equal highs lie 0.12R and the Asia high 0.72R beyond the stop.')
    b2=206.977; q=bars('GBPJPY',15,u('24 Dec 08:00'),u('24 Dec 22:00'),b2); S=u('24 Dec 17:31'); w=bars('GBPJPY',60,u('15 Dec 12:00'),u('24 Dec 22:00'),b2)
    c=P(q,0,len(q['p'])-1,1130,330,'15m · times UTC',lines(q,b2,pip,[(b2,S,None,'ink','ENTRY 206.977','r','none'),(206.895,S,None,'stop','STOP 206.895','r','none'),(206.888,u('24 Dec 13:00'),S,'fvg','New York open 206.888','l','6 4'),(206.83675,u('24 Dec 13:00'),None,'sweep','equal lows and overlap low','lb','6 4')]),None,None,'B · A session open just behind the stop','The New York open lies 0.09R beyond the stop. The source uses an open up on its own first candle, so it never counts there.')
    d=P(w,0,len(w['p'])-1,1130,330,'1h · times UTC',lines(w,b2,pip,[(b2,S-864e5,None,'ink','ENTRY','r','none'),(207.8315,u('16 Dec 00:00'),None,'tgt','daily high of 16 December = 10.4R','r','6 4')]),None,None,'C · Same setup: a target the code had forgotten','No target between 10R and 20R was found, so there was no trade with your targets. The daily high of 16 December was untouched, but the store keeps only the newest 150 records.')
    fig('L3','Three cases your decision must cover','GBPJPY, December 2026. A and C are the last of their kind in the data, whatever the result. B is the same setup as C.',[a,c,d],[note('A','A level inside the stop','Equal highs between entry and stop. Does that refuse the trade? This one won.','U','decision 4'),note('B','Session opens','You named them as liquidity. The source cannot use them. How long does an open stay untouched?','U','decision 7'),note('C','Forgotten levels','680 of the 801 signals without a target had one that the code no longer knew.','U','decision 9')],CHK,('stop','tgt'),badge='real')
# ---- plain statistics charts
B1,B2,GR,TX,T2='#257de0','#c2570c','#e4e8ed','#191919','#5d6b7a'
def svg(w,h,b): return f'<div class="pan"><svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" style="display:block">{"".join(b)}</svg></div>'
tx=lambda x,y,s,a='start',z=13,c=TX,w=400:f'<text x="{x:.1f}" y="{y:.1f}" font-size="{z}" fill="{c}" text-anchor="{a}" font-weight="{w}">{esc(s)}</text>'
def forest(rows,x0,x1,w=1130,st=.2):
    h=34*len(rows)+60; L=330; Rr=190; Xx=lambda v:L+(v-x0)/(x1-x0)*(w-L-Rr); b=[]
    v=x0
    while v<=x1+1e-9: b+=[f'<line x1="{Xx(v):.1f}" x2="{Xx(v):.1f}" y1="14" y2="{h-34}" stroke="{TX if abs(v)<1e-9 else GR}" stroke-width="{1.4 if abs(v)<1e-9 else 1}"/>',tx(Xx(v),h-14,f'{v:+.1f}R' if abs(v)>1e-9 else '0','middle',12,T2)]; v+=st
    for i,(n,a) in enumerate(rows):
        y=34+34*i; b+=[tx(8,y+5,n),f'<line x1="{Xx(max(x0,a["lo"])):.1f}" x2="{Xx(min(x1,a["hi"])):.1f}" y1="{y}" y2="{y}" stroke="{B1}" stroke-width="2"/>',f'<circle cx="{Xx(a["net"]):.1f}" cy="{y}" r="5.5" fill="{B1}" stroke="#fff" stroke-width="2"/>',tx(w-Rr+14,y+5,f'{a["net"]:+.2f}R · {int(a["n"])} trades')]
    return svg(w,h,b)
def grid(n): return {r['cfg']:r['all'] for r in json.load(open(L_+f'out/grid_{n}.json'))}
NM={'EQC':'Equal lows/highs, both swings intact','EQ':'Equal lows/highs, as the source stores them','SW':'Swing lows/highs','PD':'Previous day','PWM':'Previous week, month','HTF':'4h, daily, weekly swings','SES':'Session lows/highs','OPEN':'Session opens'}
def l4():
    D=[r for r in json.load(open(L_+'out/dist_15_1.json'))['row'] if r['mem']=='store']; N=len(D); BN=[(-9,0,'between entry and stop'),(0,.5,'0 to 0.5R'),(.5,1,'0.5 to 1R'),(1,2,'1 to 2R'),(2,1e9,'further, or none')]; ramp=['#0b4a94','#257de0','#7fb2ee','#c5dcf7','#eceff3']; b=[]; x=0
    for i,(a,z,l) in enumerate(BN): b+=[f'<rect x="{330+x}" y="10" width="14" height="14" rx="2" fill="{ramp[i]}"/>',tx(350+x,22,l,z=12.5)]; x+=170 if i==0 else 110
    for i,k in enumerate(NM):
        y=44+38*i; b.append(tx(8,y+17,NM[k])); v=np.array([1e8 if r['st_'+k] is None else r['st_'+k] for r in D]); x=330
        for j,(a,z,l) in enumerate(BN):
            s=((v>a)&(v<=z)).mean() if j else (v<=0).mean(); ww=s*780
            b.append(f'<rect x="{x:.1f}" y="{y}" width="{max(0,ww-2):.1f}" height="26" rx="2" fill="{ramp[j]}"/>'); 
            if ww>34: b.append(tx(x+ww/2-1,y+17,f'{100*s:.0f}%','middle',12,'#fff' if j<2 else TX))
            x+=ww
    fig('L4','How close is the nearest untouched level behind the entry?',f'{N:,} Forex orders on 15m/1m, one per setup. Distance is measured from the stop, in risk (R).',[svg(1130,360,b)],[note('','Read it like this','First bar: for a long, how near is the nearest pair of equal lows below the entry?','N'),note('','Levels are almost always near','A rule that uses every category refuses nearly every trade.','R'),note('','Not all are the same','Weekly and monthly levels are rarely near. Swings and session levels usually are.','R'),note('','No distance is recommended','The bands only show what each distance would mean.','S')],'Same store as the test. Session opens use an assumption: untouched from the candle after the opening candle until price returns. Daily levels rebuilt a second time with separate code: the same for all 1,579 signals with a plan.',badge='real')
def l5():
    A=json.load(open(L_+'out/dist_15_1.json'))['att']; rows=[]
    for k in NM:
        z=[x for x in A if x['k']==k and 0<=x['dr']<10]; rows.append((NM[k],np.mean([x['h24'] for x in z]),np.mean([x['m24'] for x in z]),len(z)))
    b=[f'<circle cx="340" cy="17" r="5.5" fill="{B1}"/>',tx(352,22,'the real level',z=12.5),f'<circle cx="470" cy="17" r="5.5" fill="{B2}"/>',tx(482,22,'a price equally far on the other side',z=12.5)]; Xx=lambda v:330+v/.7*620
    for v in(0,.1,.2,.3,.4,.5,.6,.7): b+=[f'<line x1="{Xx(v):.1f}" x2="{Xx(v):.1f}" y1="36" y2="350" stroke="{GR}"/>',tx(Xx(v),370,f'{100*v:.0f}%','middle',12,T2)]
    for i,(n,r,m,c) in enumerate(rows):
        y=58+38*i; b+=[tx(8,y+5,n),f'<line x1="{Xx(r):.1f}" x2="{Xx(m):.1f}" y1="{y}" y2="{y}" stroke="#c3cbd4" stroke-width="2"/>',f'<circle cx="{Xx(m):.1f}" cy="{y}" r="6" fill="{B2}" stroke="#fff" stroke-width="2"/>',f'<circle cx="{Xx(r):.1f}" cy="{y}" r="6" fill="{B1}" stroke="#fff" stroke-width="2"/>',tx(970,y+5,f'{100*r:.0f}% / {100*m:.0f}% · {c}')]
    fig('L5','Does price go to these levels more often than elsewhere?','Forex, 15m. Nearest untouched level behind the entry, less than 10R from price at the time of the order. Share reached within 24 hours.',[svg(1130,385,b)],[note('','The comparison','If a level attracts price, it should be reached more often than a price equally far away on the other side.','N'),note('','What it shows','Within 24 hours the two are close for every category. Within five days swing levels were reached a little more often: 70% against 64%.','R'),note('','What it does not show','Only moments with a setup were measured. At these moments the setup itself points away from the level. It does not say your observation is wrong.','N')],'Middle of bid and ask, one count per setup, levels never forgotten. The numbers right: level / other side · number of cases.',badge='real')
def l6():
    g=grid('15_1'); K=lambda *a:g[repr(a)]; al=lambda k,s,m:((k,s,m,'store'),None,False)
    rows=[('Used now: half 3R, half at 10–20R',K(('T0',),None,False)),('Same, but no level is forgotten',K(('T0F',),None,False)),('Used in the comparison: all at 3R',K(('R3',),None,False)),('All at nearest level, at least 1R away',K(*al('T1','ALL',1.))),('All at nearest level, at least 3R away',K(*al('T1','ALL',3.))),('All at nearest equal highs/lows, at least 3R',K(*al('T1','EQC',3.))),('Half at nearest level, half at 10–20R',K(*al('T2','ALL',1.)))]
    r2=[('No refusal',K(('T0',),None,False))]+[(f'{n} within {x:g}R',K(('T0',),('st',s,x,'store'),False)) for s,n in(('EQC','Equal, both intact,'),('EQ','Equal, as stored,'),('PD','Previous day,'),('ALL','Any level except opens,')) for x in(.5,1.,2.)]
    fig('L6','What different readings would have done','Forex, 15m/1m, the recorded signals replayed in time order. Average result per trade after costs, with the 95% range.',['<div class="pan" style="padding:8px 14px;width:1130px;font-size:15px"><b>A · Different targets, no refusal</b></div>',forest(rows,-1.,.6),'<div class="pan" style="padding:8px 14px;width:1130px;font-size:15px"><b>B · Your current targets, with refusal of levels behind the stop</b></div>',forest(r2,-1.,.6)],[note('','Every distance is experimental','None is your rule, and none is recommended.','S'),note('','No reading turns positive','Every average is below zero.','R'),note('','Wide ranges at the bottom','Refusing every nearby level leaves too few trades to judge.','R'),note('','Not a rerun','Setups that only exist under your corrected rule are missing here.','U','investigation, part 6')],'The last range goes on to +0.74R, beyond the edge. Same fills, costs and one-position rule as the finished test. Without changes the replay gives exactly the earlier 400 and 823 trades.',badge='real')
def flush():
    import subprocess; os.chdir(L_); os.makedirs('html',exist_ok=True); L=[]
    import re
    for f,(t,h) in Z.FIGS.items(): nm=f'{f}_'+re.sub(r'[^a-z0-9]+','_',t.lower()).strip('_')[:60]; open(f'html/{nm}.html','w').write(re.sub(r'<div class="lg">.*?</div>','',h) if f in('L4','L5','L6') else h.replace('EURUSD-like',{'L1':'USDCHF','L2':'NZDUSD','L3':'GBPJPY'}.get(f,''))); L.append(nm)
    print(subprocess.run(['node',W2+'shot.cjs',json.dumps(L),L_+'charts'],capture_output=True,text=True),L)
    from PIL import Image
    os.makedirs('pv',exist_ok=True)
    for n in L: im=Image.open(f'charts/{n}.png'); im.resize((1500,int(im.height*1500/im.width))).save(f'pv/{n[:2]}.png')
if __name__=='__main__':
    for k in sys.argv[1:] or ('l1','l2','l3','l4','l5','l6'): globals()[k]()
    flush()
