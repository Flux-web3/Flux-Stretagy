"""Charts for the corrected documents. Drawing only."""
import sys,re,json,os,random; import ch
from ch import *
CHK2='Prices are the recorded candles (middle of bid and ask), times UTC. Simulated: no order was ever sent.'
def path(pts,special):
    random.seed(4); v=[]
    for (i,a),(j,b) in zip(pts,pts[1:]): v+=[a+(b-a)*k/(j-i) for k in range(j-i)]
    v.append(pts[-1][1]); o=[]; turn={i:p for i,p in pts}
    for k in range(1,len(v)):
        a,b=v[k-1],v[k]; hi,lo=max(a,b)+random.uniform(.2,.9),min(a,b)-random.uniform(.2,.9)
        for q in(k,k-1):
            if q in turn: hi=min(hi,max(turn[q],a,b)) if turn[q]>=max(a,b)-.01 else hi; lo=max(lo,min(turn[q],a,b)) if turn[q]<=min(a,b)+.01 else lo
        o.append([a,hi,lo,b])
    for k,b in special.items(): o[k]=b
    return dict(p=o,t=[k*900000 for k in range(len(o))],base=1.1,pip=1e-4,dig=4)
def s1():
    d=path([(0,-4),(8,20),(14,9),(20,20),(27,6),(34,19),(35,17),(41,1),(46,12),(53,-13),(62,19),(72,-22)],{34:[19,26,16.5,17]})
    a=P(d,0,len(d['p'])-1,1130,520,'invented prices',[('lvl',20,7,34,'sweep','double high','l','6 4'),('zone',22,17,33,66,'ob','entry zone from leg 1','r'),('lvl',6,26,42,'lvl','last low before the grab','lb'),('m','1',19,20,-10,-40),('m','2',26,6.5,0,44),('m','3',34,26,30,-14),('m','4',40,1.5,-30,34),('m','5',45,12,26,-26),('m','6',52,-13,-34,20),('m','7',61,19,24,-52)],-27,34,'A · Short side. The low side is the mirror','')
    R=[['Step','Event','What your source does today','Your clarified intent'],
     ['1','<b>Level forms.</b> Two highs at about the same price','Two turning points within 0.10 ATR, at most 500 candles apart','Not yet a level at the moment of the second high'],
     ['2','<b>Price moves away.</b> The level is established','Counts it once 3 candles have closed without a higher high. No distance is measured','Only now is it liquidity'],
     ['3','<b>Price takes the level</b>','Records the event. Equal highs are "Context only", so by themselves they start nothing','Preferred first event of the setup. <b>Not an entry signal</b>'],
     ['4–6','<b>Setup develops.</b> Leg 1, lower high, leg 2 with a clear break; one leg closes below the last low before the grab','Same idea; your later answers are in the research copy only','Your existing confirmed rules, unchanged'],
     ['7','<b>Entry.</b> First return to the zone, confirmed on the entry timeframe','Same','Your existing entry rules. The double high is <b>not</b> the entry place'],
     ['8','<b>Target</b>','Nearest untouched level 10R to 20R away; does not know triple lows','Triple lows (highs for a long) are especially important candidates']]
    fig('S1','From double high to entry: separate events','What happens in which order. The events are separate; none replaces another.',[a,tbl(R)],[note(1,'Second high','A possible double high. Not liquidity yet.','A','your clarification'),note(2,'Moved away','Now it is an established level. How far is far enough is open.','U','decision 1'),note(3,'Taken','A wick above that closes back, as drawn. Your rule also allows a significant close or several closes for an old high.','A','rule S3; decision 5'),note(4,'Leg 1','Closes below the last low before the grab.','A','rule S6'),note(5,'Lower high','The pullback of leg 1.','A','rule S4'),note(6,'Leg 2','Closes clearly below leg 1.','A','rule S5'),note(7,'First return','Only here can an entry follow, after confirmation on the lower timeframe.','A','rules S11, E1 to E5'),note('','Low side','Double low, taken downwards, two legs up, long. The source mirrors every step.','I','L-18, ADR-021')],'Drawn by hand to show the order of events. Distances and candle counts have no meaning.',('ob',),badge='syn')
def l1():
    b=.864575; pip=1e-4; q=bars('USDCHF',15,u('23 Dec 22:00'),u('24 Dec 16:30'),b); S=u('24 Dec 12:46'); I=lambda s:ix(q,u(s)); y=lambda v:(v-b)/pip
    a=P(q,0,len(q['p'])-1,1130,560,'15m · times UTC',lines(q,b,pip,[(b,S,None,'ink','ENTRY 0.864575','r','none'),(.86391,S,None,'stop','STOP 0.863910','r','none'),(.86421,u('23 Dec 22:00'),u('24 Dec 02:15'),'lvl','previous day low 0.864210','lb','6 4'),(.863615,u('24 Dec 04:30'),None,'sweep','three equal lows','lb','6 4')])+[('m','1',I('24 Dec 01:45'),y(.864005),-34,26),('m','2',I('24 Dec 04:30'),y(.863615),0,40),('m','2',I('24 Dec 06:00'),y(.863625),0,40),('m','3',I('24 Dec 07:00'),y(.863625),0,40),('m','4',I('24 Dec 07:30'),y(.865005),0,-28),('m','5',I('24 Dec 08:00'),y(.864015),26,30),('m','6',I('24 Dec 09:30'),y(.86577),0,-24),('m','7',I('24 Dec 13:00'),y(.8645),36,-46),('m','8',I('24 Dec 14:00'),y(.863515),-30,34)],-37,16,'A · The order of events','')
    fig('L1','R15A in the right order','USDCHF, 24 December 2026. The setup grew out of the equal lows; it did not start by taking them.',[a,tbl([['Point of the setup','Time','Price'],['Start of leg 1 = <b>the third equal low</b>','07:00','0.863625'],['End of leg 1','07:30','0.865005'],['Higher low','08:00','0.864015 (pullback 71.7% of leg 1)'],['End of leg 2','09:30','0.865770']])],
    [note(1,'A level is taken','The previous day low (also a 20-candle low). Three closes below it, 01:45 to 02:15.','R','link rebuilt, see text'),note(2,'Two equal lows','04:30 and 06:00. Known to the code at 06:45.','R'),note(3,'Third low','07:00. Price leaves from here. This is also where leg 1 starts.','R'),note(4,'Leg 1','','R'),note(5,'Higher low','The stop goes 1 pip below this point.','R'),note(6,'Leg 2','','R'),note(7,'Entry filled, 13:03','Stopped 13:34.','R'),note(8,'Equal lows taken, 14:09','After the trade was over.','R'),note('','Valid or not?','<b>Not invalid because of the lows.</b> Under the confirmed rules it was a normal setup started by the previous day low. It did not follow your preferred order, where the equal lows are taken first.','A','your clarification')],CHK2,('stop',),badge='real')
def l3():
    b2=206.977; pip=.01; q=bars('GBPJPY',15,u('24 Dec 08:00'),u('24 Dec 22:00'),b2); S=u('24 Dec 17:31'); w=bars('GBPJPY',60,u('15 Dec 12:00'),u('24 Dec 22:00'),b2)
    c=P(q,0,len(q['p'])-1,1130,330,'15m · times UTC',lines(q,b2,pip,[(206.888,u('24 Dec 13:00'),None,'lvl','New York open 206.888','l','6 4')]),None,None,'A · A session open that is never "untouched"','Price left the open upwards and did not come back that day. The source uses an open up on its own first candle.')
    d=P(w,0,len(w['p'])-1,1130,330,'1h · times UTC',lines(w,b2,pip,[(b2,S-864e5,None,'ink','ENTRY','r','none'),(207.8315,u('16 Dec 00:00'),None,'tgt','daily high of 16 December = 10.4R','r','6 4')]),None,None,'B · A target the code had forgotten','The daily high was untouched, but the store keeps only the newest 150 records. So no target between 10R and 20R was found.')
    fig('L3','Session opens and forgotten levels','GBPJPY, December 2026.',[c,d],[note('A','Session opens','You named them as liquidity. How long does one stay valid?','U','decision 7'),note('B','Forgotten levels','680 of the 801 signals without a target had one the code no longer knew.','U','decision 9')],CHK2,('tgt',),badge='real')
def l6():
    g=grid('15_1'); K=lambda *a:g[repr(a)]; al=lambda k,s,m:((k,s,m,'store'),None,False)
    rows=[('Used in the test: half 3R, half at 10–20R',K(('T0',),None,False)),('Same, but no level is forgotten',K(('T0F',),None,False)),('Comparison in the test: all at 3R',K(('R3',),None,False)),('All at nearest level, at least 1R away',K(*al('T1','ALL',1.))),('All at nearest level, at least 3R away',K(*al('T1','ALL',3.))),('All at nearest equal highs/lows, at least 3R',K(*al('T1','EQC',3.))),('Half at nearest level, half at 10–20R',K(*al('T2','ALL',1.)))]
    fig('L6','Target experiments on the recorded signals','Forex, 15m/1m. Average result per trade after costs, with the 95% range. Calculated before your clarification.',[forest(rows,-1.,.4)],[note('','What it is','The old signals with other targets. None is your rule.','S'),note('','What it is not','It does not test your sequence. Setups started only by taking equal highs or lows were never recorded.','U','investigation, part 6'),note('','Triple highs and lows','Not tested. The code does not know them.','U','decision 6')],'Same fills, costs and one-position rule as the finished test. These figures were not recalculated.',badge='real')
def l2(): ch.l2(); t,h=Z.FIGS['L2']; Z.FIGS['L2']=('Equal highs behind a short',h.replace('The same situation for a short','Equal highs behind a short').replace('Mirror of L1','What it shows').replace('Equal highs just above a short, instead of equal lows just below a long.','Untaken equal highs can lie just behind a stop. This is an observation. It does not make the short invalid.').replace('decision 5','decision 8'))
def l4(): ch.l4(); t,h=Z.FIGS['L4']; Z.FIGS['L4']=(t,h.replace('A rule that uses every category refuses nearly every trade.','Having one nearby is the normal case, not a warning sign.').replace('No distance is recommended','Description only').replace('The bands only show what each distance would mean.','No band is a rule. A near level does not make an entry invalid.'))
if __name__=='__main__':
    s1(); l1(); l2(); l3(); l4(); ch.l5(); l6()
    import subprocess; from PIL import Image
    os.chdir(L_+'v2'); L=[]
    for f,(t,h) in Z.FIGS.items():
        nm=f'{f}_'+re.sub(r'[^a-z0-9]+','_',t.lower()).strip('_')[:60]; h=re.sub(r'<div class="lg">.*?</div>','',h) if f in('L4','L5','L6') else h.replace('EURUSD-like · invented','invented').replace('EURUSD-like',{'L1':'USDCHF','L2':'NZDUSD','L3':'GBPJPY'}.get(f,'')); open(f'html/{nm}.html','w').write(h); L.append(nm)
    for f in os.listdir('charts'): os.remove('charts/'+f)
    r=subprocess.run(['node',W2+'shot.cjs',json.dumps(L),L_+'v2/charts'],capture_output=True,text=True); print(r.stdout,r.stderr[:300],L)
    for n in L: im=Image.open(f'charts/{n}.png'); im.resize((1500,int(im.height*1500/im.width))).save(f'pv/{n[:2]}.png')
