s=open('mk.py').read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(a[:80],s.count(a)); s=s.replace(a,b)
r('''        bool legOneDeepEnough = not researchOptionBNeedsDeepPullback or legOneRetrace > researchOptionBMinRetrace + 0.000001
''','''        // Leg 2 supplies the entry when leg 1 has no imbalance (always needed) and at least one of these also holds:
        // the pullback took more than 70% of the whole first leg, or only leg 2 broke the last high / low before the grab.
        bool legOneDeep = legOneRetrace > researchOptionBMinRetrace + 0.000001
        bool bullOnlyLegTwoBroke = bullPriorBrokenLegTwo and not bullPriorBrokenLegOne
        bool bearOnlyLegTwoBroke = bearPriorBrokenLegTwo and not bearPriorBrokenLegOne
        bool bullTwoOfThree = researchOptionBNeedsDeepPullback ? legOneDeep and bullOnlyLegTwoBroke : bullOnlyLegTwoBroke or (legOneDeep and (bullPriorBrokenLegOne or bullBreakInEitherLeg))
        bool bearTwoOfThree = researchOptionBNeedsDeepPullback ? legOneDeep and bearOnlyLegTwoBroke : bearOnlyLegTwoBroke or (legOneDeep and (bearPriorBrokenLegOne or bearBreakInEitherLeg))
''')
r("and legOneDeepEnough and not {y}FirstLegHasFvg and not {y}PriorBrokenLegOne and {y}PriorBrokenLegTwo","and not {y}FirstLegHasFvg and {y}TwoOfThree")
n=s.count('({y}UseOptionB ? "B" :'); print('log sites',n)
r('({y}UseOptionB ? "B" :','({y}UseOptionB ? (legOneDeep ? ({y}OnlyLegTwoBroke ? "B123" : "B12") : "B13") :',n)
r('"Leg 2 zone also needs the deep pullback below"','"Leg 2 zone needs all three conditions"')
r('"Deep pullback, as a share of leg 1"','"Deep pullback, as a share of the whole first leg"')
s=s.replace("R7 Option B: no imbalance in leg 1, only leg 2 breaks the previous high/low (70% pullback optional)","R7 Option B: no imbalance in leg 1, plus a pullback over 70% of the whole leg or a previous high/low broken by leg 2 only")
m=open('mut.py').read(); i=m.index("V['x_legonedisp']"); j=m.index("V['x_bosonly']")
m=m[:i]+"""V['x_legonedisp']=two(b,lambda s,y:one(s,f'not {y}FirstLegHasFvg and {y}TwoOfThree',f'not {y}FirstLegMomentumOk and {y}TwoOfThree'))
V['x_onlyone']=two(b,lambda s,y:one(s,f'not {y}FirstLegHasFvg and {y}TwoOfThree',f'not {y}FirstLegHasFvg'))
V['x_not12']=two(b,lambda s,y:one(s,f': {y}OnlyLegTwoBroke or (legOneDeep and ({y}PriorBrokenLegOne or {y}BreakInEitherLeg))',f': {y}OnlyLegTwoBroke'))
V['x_not13']=two(b,lambda s,y:one(s,f': {y}OnlyLegTwoBroke or (legOneDeep and ({y}PriorBrokenLegOne or {y}BreakInEitherLeg))',f': legOneDeep and ({y}PriorBrokenLegOne or {y}PriorBrokenLegTwo or {y}BreakInEitherLeg)'))
V['x_fvgok']=two(b,lambda s,y:one(s,f'not {y}FirstLegHasFvg and {y}TwoOfThree',f'{y}TwoOfThree'))
"""+m[j:]
t=open('tests.py').read()
def q(a,b):
    global t; assert t.count(a)==1,(a,t.count(a)); t=t.replace(a,b)
q("    if k in('b72','b83','bflat','downA','downB'):","""    if k in('b12','b69','b77','bflat72','d72'):
        # b12: leg 1 (-4 to 48) breaks the old high itself; pullback low 10.5 = 72%. b69: 12.1 = 69%. b77: 8 = 77%. bflat72: nobody breaks the old high. d72: leg 1 has an imbalance.
        if k=='bflat72': return H(B+OB+leg(3,20,6,2)+leg(20,5.7,5,2)+[(5.7,30,5.2,29),(29,33,27,31),(31,32,26,27),(27,28,22,23),(23,24,18,19),(19,20,15,16)])+drift(16,20,60,n)
        if k=='d72': return H(B+[(8,9,-4,-3),(-3,6.3,-3.8,-2.5)]+[(-2.5,17,-3,16)]+leg(16,30,5,2)+leg(30,8,6,2)+[(8,40,7.5,39)]+leg(39,58,5,2)+[(58,62,56,57),(57,58,52,53),(53,54,47,48),(48,49,42,43)])+drift(43,20,60,n)
        lo={'b12':12.5,'b69':14.1,'b77':10}[k]; d=lo-26
        return H(B+OB+leg(3,46,12,2)+leg(46,lo,6,2)+[(lo,48+d,lo-.5,47+d)]+leg(47+d,66,8,2)+[(66,70,64,65),(65,66,60,61),(61,62,55,56),(56,57,50,51)])+drift(51,20,60,n)
    if k in('b72','b83','bflat','downA','downB'):""")
q("add('bflat',{'zones':0},m(Af)); add('downA'","""for k,v in(('b72','B123'),('b83','B123'),('optB2','B13'),('downB','B13'),('b12','B12'),('b77','B12')): add(k,{'zones':2,'path':'B','brk':v},m(Af))
add('b69',{'zones':0},m(Af)); add('b12',{'zones':0},m(Af,researchOptionBNeedsDeepPullback=True)); add('bflat72',{'zones':0},m(Af)); add('d72',{'zones':2,'path':'A'},m(Af))
add('bflat',{'zones':0},m(Af)); add('downA'""")
q("add('optB2bos1',{'zones':2},m(Af),'x_legoneprior'); add('bflat',{'zones':2},m(Af),'x_noprior')","add('optB2bos1',{'zones':2},m(Af),'x_onlyone'); add('bflat',{'zones':2},m(Af),'x_onlyone'); add('b12',{'zones':0},m(Af),'x_not12'); add('optB2',{'zones':0},m(Af),'x_not13'); add('d72',{'path':'B'},m(Af),'x_fvgok')")
open('mk.py','w').write(s); open('mut.py','w').write(m); open('tests.py','w').write(t.replace('out/t8/','out/t9/'))
