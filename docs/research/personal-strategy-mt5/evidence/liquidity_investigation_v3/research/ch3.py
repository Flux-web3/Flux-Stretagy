"""Charts for the third version. Drawing only, no trades, no statistics."""
from PIL import Image
import os,re,json,subprocess; import ch; from ch import *; from ch2 import path,CHK2
def s1():
    d=path([(0,4),(5,-6),(12,20),(17,8),(23,20),(33,-12),(42,17.5),(46,9),(50,18),(51,17),(58,2),(63,12),(70,-13),(79,18),(91,-31)],{50:[18,25,15.5,16]})
    a=P(d,0,len(d['p'])-1,1130,540,'invented prices',[('lvl',20,12,50,'sweep','double high','l','6 4'),('lvl',-6,5,36,'lvl','low of the longer-term range','l','6 4'),('zone',20,15.5,51,83,'ob','entry zone from leg 1','r'),
      ('m','1',12,20,-26,-34),('m','1',23,20,26,-34),('m','2',31,-6.5,-40,26),('m','3',42,17.6,-20,-40),('m','4',50,25,-32,-14),('m','5',57,2,-34,16),('m','5',70,-13,-34,16),('m','6',79,18,30,-46)],-36,36,'A · Short side. The low side is the mirror','')
    R=[['Stage','What happens','Status'],
     ['1 · Formation','Price turns at the same position more than once','<b>Your rule.</b> How the visits are counted is open: question 2'],
     ['2 · Establishment','Price moves away and breaks a longer-term range, not just the last small low','<b>Your rule.</b> Which range is open: question 1'],
     ['3 · Return','Price comes back. The place now counts as a liquidity zone. It may come back several times','<b>Your rule.</b> No fixed number of visits'],
     ['4 · Taking','Wick beyond and back, or a significant close, or multiple closes','<b>Your rule.</b> All three allowed. Not an entry signal'],
     ['5 · Setup','Leg 1, lower high, leg 2 with a clear break. Counts only after stage 4','<b>Your rule.</b> Existing rules, unchanged'],
     ['6 · Entry','First return to the zone, confirmed on the entry timeframe','<b>Your rule.</b> Existing rules, unchanged'],
     ['7 · Target','Chosen separately, on the other side: triple level, or a closer valid one that is more likely to be reached','<b>Your rule.</b> How to judge likelihood is open: question 6']]
    fig('S1','From liquidity to target: seven separate stages','Each stage needs its own evidence. None replaces the next.',[a,tbl(R)],[note(1,'Same position, turned twice','Not yet liquidity.','A','your clarification'),note(2,'Longer-term range broken','Now the double high is established.','A','rule; range open, question 1'),note(3,'Returned, not taken','Nothing happens. The zone stays open.','A','your clarification'),note(4,'Taken','Here by a wick.','A','see S2'),note(5,'Two legs','Now the setup can count.','A','rules S4 to S7'),note(6,'Entry','After confirmation on the lower timeframe.','A','rules S11, E1 to E5'),note('','What is left open','The drawing shows one break, after the second high. Whether every visit needs its own break is open.','U','question 2')],'Drawn by hand to show the order of events. Distances, number of visits and candle counts have no meaning.',('ob',),badge='syn')
def s2():
    def p(t,sub,tail,lab):
        pre=[[-18,-14,-19,-15],[-15,-10,-16,-11],[-11,-5,-12,-6],[-6,-2.5,-7,-3]]
        q=dict(p=pre+tail,t=[k*900000 for k in range(len(pre+tail))],base=1.1,pip=1e-4,dig=4)
        return P(q,0,len(q['p'])-1,1130,230,'invented prices',[('lvl',0,0,len(q['p'])-1,'sweep','triple high 1.1000','l','6 4')]+lab,-24,17,t,sub)
    A=p('A · A wick beyond, then back','High 1.1006, close 1.0996. The candle did not close above.',[[-3,6,-5,-4],[-4,-3,-11,-10],[-10,-8,-17,-16],[-16,-14,-21,-20]],[('m','A',4,6,30,-10)])
    B=p('B · One significant candle closes beyond','Close 1.1010, clearly above. Price turns afterwards.',[[-3,11,-4,10],[10,12,2,3],[3,4,-7,-6],[-6,-5,-17,-16]],[('m','B',4,10,-30,-12)])
    C=p('C · Multiple candles close beyond','Closes 1.1002, 1.1003, 1.1004. None is big; together they count.',[[-3,3,-4,2],[2,4,.5,3],[3,5,1.5,4],[4,5,-6,-5],[-5,-4,-16,-15]],[('m','C',6,4,30,-26)])
    fig('S2','Three ways to take equal-high or triple-high liquidity','Any one of the three is enough. For lows, turn the picture upside down.',[A,B,C],[note('A','Wick','Beyond the level and back.','A','your answer'),note('B','Significant close','What makes a candle "significant" is not defined.','U','question 5'),note('C','Multiple closes','How many, and whether in a row, is not defined.','U','question 5'),note('','After all three','No entry yet. The setup must still develop.','A','your clarification'),note('','The source today','Only A creates a starting event. B and C just use the level up.','X','lines 2664 to 2773')],'Drawn by hand. The prices and the three candles in C are examples, not limits.',(),badge='syn')
def l1():
    b=.864575; pip=1e-4; q=bars('USDCHF',15,u('23 Dec 11:00'),u('24 Dec 16:00'),b); S=u('24 Dec 12:46'); I=lambda s:ix(q,u(s)); y=lambda v:(v-b)/pip
    a=P(q,0,len(q['p'])-1,1130,580,'15m · times UTC',lines(q,b,pip,[(.8674,u('23 Dec 14:45'),None,'lvl','range high 0.867400, never broken','r','6 4'),(b,S,None,'ink','ENTRY','r','none'),(.86391,S,None,'stop','STOP','r','none'),(.86421,u('23 Dec 11:00'),u('24 Dec 02:15'),'lvl','previous day low 0.864210','lb','6 4'),(.863615,u('24 Dec 04:30'),None,'sweep','equal lows','lb','6 4')])+[('m','1',I('24 Dec 01:45'),y(.864005),-34,26),('m','2',I('24 Dec 04:30'),y(.863615),-14,42),('m','2',I('24 Dec 06:00'),y(.863625),4,42),('m','2',I('24 Dec 07:00'),y(.863625),22,42),('m','3',I('24 Dec 09:30'),y(.86577),0,-26),('m','4',I('24 Dec 13:00'),y(.8645),34,-46),('m','5',I('24 Dec 14:00'),y(.863515),-30,34)],-37,33,'A · The equal lows and the range above them','')
    T=[['What counts as "the longer-term range"?','High to break','Broken before the entry?'],
       ['Swing of 20 candles, 15m (source: "Intermediate")','0.867400','No'],['Swing of 50 candles, 15m (source: "Long-term")','0.867400','No'],['Swing on the 4-hour chart','0.867400','No'],['Previous day high','0.867400','No'],
       ['<i>For comparison: small 15m swing (3 candles)</i>','<i>0.864485</i>','<i>Yes, 07:15. This is the kind of local break you excluded</i>']]
    fig('L1','R15A under your clarified rules','USDCHF, 24 December 2026. On every longer-term reading in the source, the equal lows were not yet established.',[a,tbl(T)],[note(1,'Previous day low taken','Three closes below it; the first candle was strong. Most likely the starting event.','R','link rebuilt; question 5'),note(2,'Three visits','04:30, 06:00, 07:00. Between them price broke no longer-term range.','R'),note(3,'Highest point before the entry','0.865770. That is 16.3 pips below the range high.','R'),note(4,'Entry','Filled 13:03, stopped 13:34.','R'),note(5,'Equal lows broken','14:09, after the trade.','R'),note('','What follows','The equal lows did not start this setup. By every reading in the table they were also not yet an established level that had to be taken first.','N','question 1'),note('','Valid setup?','Only through the previous day low, and only if those closes meet your meaning of "significant" or "multiple".','U','question 5')],CHK2,('stop',),badge='real')
if __name__=='__main__':
    s1(); s2(); l1(); os.chdir(L_+'v3'); L=[]
    for f,(t,h) in Z.FIGS.items():
        nm=f'{f}_'+re.sub(r'[^a-z0-9]+','_',t.lower()).strip('_')[:60]; h=h.replace('EURUSD-like · invented','invented').replace('EURUSD-like','USDCHF' if f=='L1' else ''); open(f'html/{nm}.html','w').write(h); L.append(nm)
    for f in os.listdir('charts'): os.remove('charts/'+f)
    r=subprocess.run(['node',W2+'shot.cjs',json.dumps(L),L_+'v3/charts'],capture_output=True,text=True); print(r.stderr[:300],L)
    for n in L: im=Image.open(f'charts/{n}.png'); im.resize((1500,int(im.height*1500/im.width))).save(f'pv/{n[:2]}.png')
