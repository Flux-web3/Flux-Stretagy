"""Research-only copy. Every edit is a named rule applied to the canonical text, which is only read.
R1 zone leaves / first return consumes      R2 close-only two-leg breaks (setup and entry timeframe)
R5 level taken by a wick back inside, one significant close beyond, or several closes in a row; one small close is not enough
R6 second leg must close beyond by a minimum share of leg 1
R7 Option B: no imbalance in leg 1, plus a pullback over 70% of the whole leg or a previous high/low broken by leg 2 only
R8 pullback of 75% of leg 1 ends leg 1's zones
R3 stop buffer, no imposed maximum stop     R4 order block / imbalance entry references
D1 scanner can arm    D3 no plan after its zone or stop has traded    T event log (alerts only)"""
import re,hashlib,sys
SRC='/home/user/Flux-Stretagy/pine/liquidity_structure_engine.pine'
S0=open(SRC).read(); assert hashlib.sha256(S0.encode()).hexdigest().startswith('3b0efa9b')
def one(s,a,b,n=1):
    assert s.count(a)==n,(a[:110],s.count(a)); return s.replace(a,b)
def line(s,pat):
    m=re.findall(r'(?m)^.*'+pat+r'.*\n',s); assert len(m)==1,(pat,len(m)); return m[0]

def build(s=S0):
    # ---------- inputs ----------
    a=line(s,r'^bool showLtfTradePlanLevels = ')
    s=one(s,a,a+'''string researchEntryMode = input.string("D Order block preferred", "Entry reference", options=["A Order block", "B Imbalance end", "C Imbalance midpoint (narrow only)", "D Order block preferred", "E Order block joined to imbalance"], group=G8)
float researchStopBufferUnits = input.float(1.0, "Stop buffer beyond the entry high / low (pips)", minval=0.0, maxval=100.0, step=0.5, group=G8)
float researchPipSize = input.float(0.0, "Pip size override (0 = source rule)", minval=0.0, group=G8)
float researchNarrowAtr = input.float(0.5, "Narrow imbalance: maximum height in ATR (assumption)", minval=0.0, group=G8)
float researchLegTwoShare = input.float(0.15, "Second leg: minimum close beyond leg 1, as a share of leg 1", minval=0.0, maxval=2.0, step=0.05, group=G8)
int researchGrabCloses = input.int(3, "Several candles: closes in a row beyond the level that count as a break", minval=1, maxval=20, group=G8)
float researchLegOneMaxRetrace = input.float(0.75, "Pullback that ends leg 1's zones, as a share of leg 1", minval=0.1, maxval=2.0, step=0.05, group=G8)
bool researchOptionBNeedsDeepPullback = input.bool(false, "Leg 2 zone needs all three conditions", group=G8)
float researchOptionBMinRetrace = input.float(0.70, "Deep pullback, as a share of the whole first leg", minval=0.1, maxval=1.0, step=0.05, group=G8)
''')
    # ---------- R5: taking the low / high ----------
    a=line(s,r'^bool liquidityWickBreakHold = ')
    s=one(s,a,a+'''// A strong level is taken by a wick that closes back, by one significant candle that closes beyond it, or by
// several candles in a row that close beyond it. One small close beyond is not enough.
var array<float> pendingBreakPrices = na
var array<int> pendingBreakSides = na
var array<int> pendingBreakBars = na
var array<int> pendingBreakCounts = na
var array<float> pendingBreakExtremes = na
if na(pendingBreakPrices)
    pendingBreakPrices := array.new<float>()
    pendingBreakSides := array.new<int>()
    pendingBreakBars := array.new<int>()
    pendingBreakCounts := array.new<int>()
    pendingBreakExtremes := array.new<float>()

f_push_grab_anchor(int grabId, int startBar, float levelPrice, float extreme, bool above) =>
    array<int> grabIds = above ? bearishParentAnchorSweepIds : bullishParentAnchorSweepIds
    array<int> grabBars = above ? bearishParentAnchorSweepBars : bullishParentAnchorSweepBars
    array<float> grabTops = above ? bearishParentAnchorSweepTops : bullishParentAnchorSweepTops
    array<float> grabBottoms = above ? bearishParentAnchorSweepBottoms : bullishParentAnchorSweepBottoms
    array<int> grabStates = above ? bearishParentAnchorSweepStates : bullishParentAnchorSweepStates
    int lastGrab = array.size(grabIds) - 1
    bool sameBar = false
    if lastGrab >= 0
        sameBar := array.get(grabBars, lastGrab) == startBar
    if not sameBar
        array.push(grabIds, grabId)
        array.push(grabBars, startBar)
        array.push(grabTops, above ? extreme : levelPrice)
        array.push(grabBottoms, above ? levelPrice : extreme)
        array.push(grabStates, 0)
    grabId

// Diagnostic only: does the first leg start at the furthest point reached since the grab?
f_starts_at_grab_extreme(bool above, int grabId, float startPrice) =>
    array<int> grabIds = above ? bearishParentAnchorSweepIds : bullishParentAnchorSweepIds
    bool atExtreme = false
    int found = array.indexof(grabIds, grabId)
    if found >= 0
        float furthest = above ? array.get(bearishParentAnchorSweepTops, found) : array.get(bullishParentAnchorSweepBottoms, found)
        atExtreme := above ? startPrice >= furthest : startPrice <= furthest
    atExtreme
''')
    a='if barstate.isconfirmed and array.size(liquidityLevelIds) > 0\n    for levelIndex = array.size(liquidityLevelIds) - 1 to 0\n        if array.get(liquidityLevelStates, levelIndex) == 0\n            int levelId ='
    s=one(s,a,'''float breakCandleAtr = ta.atr(14)
bool breakCandleSignificant = math.abs(close - open) >= breakCandleAtr * displacementAtrMultiple and math.abs(close - open) / math.max(high - low, syminfo.mintick) >= displacementBodyShare
// Small breaks from earlier candles: keep counting while closes stay beyond the level.
if barstate.isconfirmed and array.size(pendingBreakPrices) > 0
    for pendingIndex = array.size(pendingBreakPrices) - 1 to 0
        float pendingPrice = array.get(pendingBreakPrices, pendingIndex)
        int pendingSide = array.get(pendingBreakSides, pendingIndex)
        bool stillBeyond = pendingSide == 1 ? close > pendingPrice : close < pendingPrice
        int closesBeyond = array.get(pendingBreakCounts, pendingIndex) + 1
        float pendingExtreme = pendingSide == 1 ? math.max(array.get(pendingBreakExtremes, pendingIndex), high) : math.min(array.get(pendingBreakExtremes, pendingIndex), low)
        array.set(pendingBreakCounts, pendingIndex, closesBeyond)
        array.set(pendingBreakExtremes, pendingIndex, pendingExtreme)
        bool nowSignificant = breakCandleSignificant and (pendingSide == 1 ? close > open : close < open)
        bool breakAccepted = stillBeyond and (closesBeyond >= researchGrabCloses or nowSignificant)
        if breakAccepted
            f_push_grab_anchor(nextActionableSweepId, array.get(pendingBreakBars, pendingIndex), pendingPrice, pendingExtreme, pendingSide == 1)
            nextActionableSweepId += 1
        if breakAccepted or not stillBeyond
            array.remove(pendingBreakPrices, pendingIndex)
            array.remove(pendingBreakSides, pendingIndex)
            array.remove(pendingBreakBars, pendingIndex)
            array.remove(pendingBreakCounts, pendingIndex)
            array.remove(pendingBreakExtremes, pendingIndex)

'''+a)
    for st,al in((3,'closeBreakAbove'),(2,'wickHoldAbove')):
        a=f'                array.set(liquidityLevelStates, levelIndex, {st})\n'
        s=one(s,a,a+f'''                if (levelClass == "Intermediate" or levelClass == "Long-term"){" and close == levelPrice" if st==2 else ""}
                    bool grabAccepted = close == levelPrice or breakCandleSignificant and ({al} ? close > open : close < open) or researchGrabCloses <= 1
                    if grabAccepted
                        f_push_grab_anchor(nextActionableSweepId, bar_index, levelPrice, {al} ? high : low, {al})
                        nextActionableSweepId += 1
                    else
                        array.push(pendingBreakPrices, levelPrice)
                        array.push(pendingBreakSides, {al} ? 1 : -1)
                        array.push(pendingBreakBars, bar_index)
                        array.push(pendingBreakCounts, 1)
                        array.push(pendingBreakExtremes, {al} ? high : low)
''')
    # the grab's extreme moves with price until the first leg starts; a deeper low does not cancel it
    for Y,v,cmp,far,ext in(('bullish','low < anchorBottom','low','Bottoms','low'),('bearish','high > anchorTop','high','Tops','high')):
        s=one(s,f'                int newAnchorState = {v} ? 2 : anchorAge',f'''                if {v}
                    array.set({Y}ParentAnchorSweep{far}, anchorIndex, {ext})
                int newAnchorState = anchorAge''')
    # entry timeframe: the same three ways
    a=line(s,r'^                    bool lowerBullSweep = '); b=line(s,r'^                    bool lowerBearSweep = ')
    s=one(s,b,''); s=one(s,a,'''                    float grabBody = math.abs(intrabarClose - intrabarOpen)
                    bool grabStrong = not na(intrabarAtr) and grabBody >= intrabarAtr * entryTimeframeDisplacementAtrMultiple and grabBody / math.max(intrabarHigh - intrabarLow, syminfo.mintick) >= entryTimeframeDisplacementBodyShare
                    scannerState.fClosesBelow := not na(scannerState.fLastPivotLow) and intrabarClose < scannerState.fLastPivotLow ? scannerState.fClosesBelow + 1 : 0
                    scannerState.fClosesAbove := not na(scannerState.fLastPivotHigh) and intrabarClose > scannerState.fLastPivotHigh ? scannerState.fClosesAbove + 1 : 0
                    bool lowWick = not scannerState.fLastPivotLowBroken and intrabarLow < scannerState.fLastPivotLow and intrabarClose >= scannerState.fLastPivotLow
                    bool highWick = not scannerState.fLastPivotHighBroken and intrabarHigh > scannerState.fLastPivotHigh and intrabarClose <= scannerState.fLastPivotHigh
                    bool lowTaken = lowWick or scannerState.fClosesBelow >= researchGrabCloses or (scannerState.fClosesBelow > 0 and grabStrong and intrabarClose < intrabarOpen)
                    bool highTaken = highWick or scannerState.fClosesAbove >= researchGrabCloses or (scannerState.fClosesAbove > 0 and grabStrong and intrabarClose > intrabarOpen)
                    bool lowerBullSweep = scannerState.direction == 1 and not na(scannerState.fLastPivotLow) and not scannerState.fLastPivotLowSwept and lowTaken
                    bool lowerBearSweep = scannerState.direction == -1 and not na(scannerState.fLastPivotHigh) and not scannerState.fLastPivotHighSwept and highTaken
''')
    for k,v in(('Bull','Below'),('Bear','Above')):
        a=f'array.push(scannerState.f{k}SweepSequences, scannerState.fSequence)'
        s=one(s,a,f'array.push(scannerState.f{k}SweepSequences, scannerState.fSequence - math.max(scannerState.fCloses{v} - 1, 0))')
    for k,v in(('Low','Below'),('High','Above')):
        for l in set(re.findall(rf'(?m)^( +)scannerState\.fLastPivot{k}Broken := false\n',s)):
            a=f'\n{l}scannerState.fLastPivot{k}Broken := false\n'; s=s.replace(a,a+f'{l}scannerState.fCloses{v} := 0\n')
    # ---------- R2: close-only structure for the two-leg setup ----------
    a=line(s,r'^bool bullishParentBosEvent = '); s=one(s,a,'''// Two-leg structure uses closes only, including the bias that separates BOS from CHoCH.
var int closeSwingBias = 0
var int closeInternalBias = 0
bool bullishParentBosEvent = (swCloseUp and closeSwingBias != -1) or (inCloseUp and closeInternalBias != -1)
''')
    a=line(s,r'^bool bearishParentBosEvent = '); s=one(s,a,'''bool bearishParentBosEvent = (swCloseDown and closeSwingBias != 1) or (inCloseDown and closeInternalBias != 1)
closeSwingBias := swCloseUp ? 1 : swCloseDown ? -1 : closeSwingBias
closeInternalBias := inCloseUp ? 1 : inCloseDown ? -1 : closeInternalBias
''')
    a='// First-leg entry OB: the last opposing candle immediately before the earliest\n'
    s=one(s,a,'''// How far the best close after fromBar, up to and including toBar, lies beyond the level, as a share of leg 1.
// Zero or less: no candle closed beyond the level.
f_leg_close_share(int fromBar, int toBar, float level, float legStart, int direction) =>
    float bestShare = -1.0
    int scanStart = math.max(fromBar + 1, bar_index - 4997)
    if scanStart <= toBar
        for candleBar = scanStart to toBar
            float candidateClose = close[bar_index - candleBar]
            bestShare := math.max(bestShare, (candidateClose - level) * direction / math.max(math.abs(level - legStart), syminfo.mintick))
    bestShare

// Imbalance used as an entry reference: a three-candle gap of the qualifying leg. start = edge price
// meets first on the way back, end = far edge (first candle's wick). The first gap of the leg is used:
// it belongs to the same first impulse from which the source selects the order block.
f_find_leg_gap(int firstBar, int lastBar, int direction, int obBar, float obTop, float obBottom) =>
    int gapBar = na
    float gapStart = na
    float gapEnd = na
    float gapOrigin = na
    float gapAtr = na
    int gapJoined = 0
    int scanStart = math.max(firstBar + 2, bar_index - 4997)
    if scanStart <= lastBar
        for candleBar = scanStart to lastBar
            int offset = bar_index - candleBar
            bool isGap = direction == 1 ? low[offset] > high[offset + 2] : low[offset + 2] > high[offset]
            if isGap and na(gapBar)
                gapBar := candleBar
                gapStart := direction == 1 ? low[offset] : high[offset]
                gapEnd := direction == 1 ? high[offset + 2] : low[offset + 2]
                gapOrigin := direction == 1 ? low[offset + 2] : high[offset + 2]
                gapAtr := engineAtr14[offset]
                if not na(obBar)
                    bool overlaps = direction == 1 ? obTop > gapEnd and obBottom < gapStart : obBottom < gapEnd and obTop > gapStart
                    gapJoined := overlaps ? 2 : candleBar - 2 == obBar ? 1 : 0
    [gapBar, gapStart, gapEnd, gapOrigin, gapAtr, gapJoined]

f_impulse_is_displacement(int obBar, int direction) =>
    bool strong = false
    if not na(obBar)
        for candleBar = obBar + 1 to math.min(obBar + 3, bar_index)
            int offset = bar_index - candleBar
            float candleBody = math.abs(close[offset] - open[offset])
            if (direction == 1 ? close[offset] > open[offset] : close[offset] < open[offset]) and candleBody >= engineAtr14[offset] * firstLegDisplacementAtrMultiple and candleBody / math.max(high[offset] - low[offset], syminfo.mintick) >= firstLegDisplacementBodyShare
                strong := true
    strong

'''+a)
    # f_impulse uses inputs declared later in the file: move those two inputs up
    for v in('firstLegDisplacementAtrMultiple','firstLegDisplacementBodyShare'):
        l=line(s,r'^float '+v+' = input'); s=one(s,l,''); s=one(s,'// How far the best close after fromBar, up',l.replace('group=G4','group="04 · Double Legs"')+'// How far the best close after fromBar, up')
    for d,x,y in((1,'bullish','bull'),(-1,'bearish','bear')):
        a=line(s,r'^        bool '+x+'Sequence = '); n=x+'Sequence'
        s=one(s,a,a.replace(f'bool {n} =',f'bool {y}WickSequence =')+f'''        float {y}LegTwoShare = {y}WickSequence ? f_leg_close_share(b2, b3, v1, v0, {d}) : -1.0
        bool {n} = {y}LegTwoShare > 0 and {y}LegTwoShare >= researchLegTwoShare - 0.000001
''')
    a='        bool optionAEnabled = '
    s=one(s,a,'''        if (bullWickSequence and not bullishSequence and bullishAnchorSweepValid) or (bearWickSequence and not bearishSequence and bearishAnchorSweepValid)
            float failedShare = bullWickSequence ? bullLegTwoShare : bearLegTwoShare
            alert("T|" + (failedShare > 0 ? "SMALLBREAK" : "WICKONLY") + "|" + str.tostring(time_close) + "|0|0|" + str.tostring(v1) + "|" + str.tostring(failedShare), alert.freq_all)
            if showDoubleLegs
                f_add_label(b3, v3, (failedShare > 0 ? "NO SETUP · second leg closed only " + str.tostring(failedShare * 100, "#.0") + "% of leg 1 beyond " : "NO SETUP · second leg only wicked beyond ") + str.tostring(v1, format.mintick), bullWickSequence, false)
'''+a)
    # ---------- R4: an imbalance can qualify without a block ----------
    for d,x,y in((1,'bullish','bull'),(-1,'bearish','bear')):
        for leg,nm,bs in(('Entry','OptionAQualified','b0, b1'),('Second','OptionBQualified','b2, b3')):
            a=line(s,rf'^        bool {y}{nm} = '); o=f'not na({y}{leg}ObOriginBar)'
            s=one(s,a,f'        [{y}{leg}GapBar, {y}{leg}GapStart, {y}{leg}GapEnd, {y}{leg}GapOrigin, {y}{leg}GapAtr, {y}{leg}GapJoined] = f_find_leg_gap({bs}, {d}, {y}{leg}ObOriginBar, {y}{leg}ObTop, {y}{leg}ObBottom)\n'+one(a,o,f'(not na({y}{leg}ObOriginBar) or not na({y}{leg}GapBar))'))
    # ---------- R7: Option B = no imbalance in leg 1, and leg 2 (not leg 1) closes beyond the last swing high/low of the move before the grab ----------
    # ---------- R8: a pullback of 75% or more of leg 1 ends leg 1's zones ----------
    a='        bool optionAEnabled = '
    s=one(s,a,'''        // Last swing high (long) or low (short) of the move into the grab: the newest one before the first pivot.
        float bullPriorLevel = na
        float bearPriorLevel = na
        if n >= 5
            for priorIndex = n - 5 to 0
                if array.get(dlTypes, priorIndex) == 1 and na(bullPriorLevel)
                    bullPriorLevel := array.get(dlPrices, priorIndex)
                if array.get(dlTypes, priorIndex) == -1 and na(bearPriorLevel)
                    bearPriorLevel := array.get(dlPrices, priorIndex)
        bool bullPriorBrokenLegOne = bullishSequence and not na(bullPriorLevel) and f_leg_close_share(b0, b1, bullPriorLevel, v0, 1) > 0
        bool bullPriorBrokenLegTwo = bullishSequence and not na(bullPriorLevel) and f_leg_close_share(b2, b3, bullPriorLevel, v0, 1) > 0
        bool bearPriorBrokenLegOne = bearishSequence and not na(bearPriorLevel) and f_leg_close_share(b0, b1, bearPriorLevel, v0, -1) > 0
        bool bearPriorBrokenLegTwo = bearishSequence and not na(bearPriorLevel) and f_leg_close_share(b2, b3, bearPriorLevel, v0, -1) > 0
        float legOneRetrace = math.abs(v1 - v2) / math.max(math.abs(v1 - v0), syminfo.mintick)
        bool legOneAlive = legOneRetrace < researchLegOneMaxRetrace - 0.000001
        // Leg 2 supplies the entry when leg 1 has no imbalance (always needed) and at least one of these also holds:
        // the pullback took more than 70% of the whole first leg, or only leg 2 broke the last high / low before the grab.
        // One of the legs must have closed beyond that last high / low in every case.
        bool legOneDeep = legOneRetrace > researchOptionBMinRetrace + 0.000001
        bool bullOnlyLegTwoBroke = bullPriorBrokenLegTwo and not bullPriorBrokenLegOne
        bool bearOnlyLegTwoBroke = bearPriorBrokenLegTwo and not bearPriorBrokenLegOne
        bool bullTwoOfThree = researchOptionBNeedsDeepPullback ? legOneDeep and bullOnlyLegTwoBroke : bullOnlyLegTwoBroke or (legOneDeep and bullPriorBrokenLegOne)
        bool bearTwoOfThree = researchOptionBNeedsDeepPullback ? legOneDeep and bearOnlyLegTwoBroke : bearOnlyLegTwoBroke or (legOneDeep and bearPriorBrokenLegOne)
'''+a)
    for x,y in(('bullish','bull'),('bearish','bear')):
        s=one(s,f'and {y}FirstLegMomentumOk and',f'and legOneAlive and {y}FirstLegMomentumOk and')
        s=one(s,f'ObOriginBar) or not na({y}EntryGapBar)) and {y}BreakInEitherLeg',f'ObOriginBar) or not na({y}EntryGapBar)) and ({y}BreakInEitherLeg or {y}PriorBrokenLegOne or {y}PriorBrokenLegTwo)')
        s=one(s,f'{x}AnchorSweepValid and not {y}FirstLegMomentumOk and not {y}BreakInFirstLeg and {y}BreakInSecondLeg',f'{x}AnchorSweepValid and not {y}FirstLegHasFvg and {y}TwoOfThree')
    # zone arrays
    new=[('ZoneTypes','int'),('Departed','bool'),('InvalidEdges','float'),('Metas','string')]
    a='var array<int> firstLegEntryObResolutionBars = na\n'; s=one(s,a,a+''.join(f'var array<{t}> firstLegEntryOb{n} = na\n' for n,t in new))
    a='    firstLegEntryObResolutionBars := array.new<int>()\n'; s=one(s,a,a+''.join(f'    firstLegEntryOb{n} := array.new<{t}>()\n' for n,t in new))
    a='                    array.shift(firstLegEntryObStates)\n'; s=one(s,a,a+''.join(f'                    array.shift(firstLegEntryOb{n})\n' for n,_ in new),2)
    for d,y,Y in((1,'bull','Bull'),(-1,'bear','Bear')):
        far='Bottom' if d==1 else 'Top'; near='Top' if d==1 else 'Bottom'
        clear=f'low[obOffset] > {y}ChosenObTop' if d==1 else f'high[obOffset] < {y}ChosenObBottom'
        # R1 retrospective part
        s=one(s,f'            int {y}ObInitialState = 0\n',f'            int {y}ObInitialState = 0\n            bool {y}ObDeparted = false\n')
        a=f'                        else if {y}ObTouched\n                            {y}ObInitialState := 1\n                            {y}ObResolutionBar := bar_index - obOffset\n'
        s=one(s,a,a.replace(f'if {y}ObTouched',f'if {y}ObTouched and {y}ObDeparted')+f'                        else if {clear}\n                            {y}ObDeparted := true\n')
        a=f'            int {y}EntryObId = nextFirstLegEntryObId\n'
        s=one(s,a,f'''            if na({y}ChosenObOriginBar)
                {y}ObInitialState := 4
                {y}ObResolutionBar := bar_index
            int {y}GapBar = {y}UseOptionB ? {y}SecondGapBar : {y}EntryGapBar
            float {y}GapStart = {y}UseOptionB ? {y}SecondGapStart : {y}EntryGapStart
            float {y}GapEnd = {y}UseOptionB ? {y}SecondGapEnd : {y}EntryGapEnd
            float {y}GapOrigin = {y}UseOptionB ? {y}SecondGapOrigin : {y}EntryGapOrigin
            float {y}GapAtr = {y}UseOptionB ? {y}SecondGapAtr : {y}EntryGapAtr
            int {y}GapJoined = {y}UseOptionB ? {y}SecondGapJoined : {y}EntryGapJoined
            float {y}StructuralEdge = not na({y}ChosenObOriginBar) ? {y}ChosenOb{far} : {y}GapOrigin
            string {y}ZoneMeta = str.tostring({y}ChosenOb{near}) + "|" + str.tostring({y}ChosenOb{far}) + "|" + str.tostring({y}GapStart) + "|" + str.tostring({y}GapEnd) + "|" + str.tostring({y}GapAtr) + "|" + str.tostring({y}GapJoined) + "|" + (f_impulse_is_displacement({y}ChosenObOriginBar, {d}) ? "1" : "0") + "|" + ({y}UseOptionB ? "B" : "A") + "|" + ({y}CountertrendScalp ? "1" : "0")
'''+a)
        # R4: parallel imbalance zone with its own lifecycle
        gclear='low[gapOffset] > '+y+'GapStart' if d==1 else 'high[gapOffset] < '+y+'GapStart'
        gtouch='low[gapOffset] <= '+y+'GapStart' if d==1 else 'high[gapOffset] >= '+y+'GapStart'
        ginv='low[gapOffset] < '+y+'StructuralEdge' if d==1 else 'high[gapOffset] > '+y+'StructuralEdge'
        a=f'                string {y}EntryObLabel = '
        i=s.index(a); k=s.rindex('            firstLegEntryObCreated := true\n',0,i); e=k+len('            firstLegEntryObCreated := true\n')
        s=s[:e]+f'''            array.push(firstLegEntryObZoneTypes, 1)
            array.push(firstLegEntryObDeparted, {y}ObDeparted)
            array.push(firstLegEntryObInvalidEdges, {y}StructuralEdge)
            array.push(firstLegEntryObMetas, {y}ZoneMeta)
            alert("T|LEG2|" + str.tostring(time_close) + "|0|" + str.tostring({y}ParentSetupId) + "|" + str.tostring({y}LegTwoShare) + "|" + (f_starts_at_grab_extreme({"false" if d==1 else "true"}, {y}ishAnchorSweepId, v0) ? "1" : "0") + "|" + str.tostring(legOneRetrace) + "|" + ({y}UseOptionB ? (legOneDeep ? ({y}OnlyLegTwoBroke ? "B123" : "B12") : "B13") : {y}BreakInEitherLeg ? "bos" : "prior"), alert.freq_all)
            alert("T|ZONE|" + str.tostring(time_close) + "|0|" + str.tostring({y}EntryObId) + "|1|" + str.tostring({y}ObInitialState) + "|{d}|" + str.tostring({y}ParentSetupId) + "|" + {y}ZoneMeta + "|" + str.tostring(time[bar_index - b3]) + "|" + str.tostring({y}ObResolutionBar - bar_index) + "|" + str.tostring({y}ishAnchorSweepId), alert.freq_all)
            if not na({y}GapBar)
                int {y}GapState = 0
                bool {y}GapDeparted = false
                int {y}GapResolutionBar = na
                int {y}GapScanOffset = math.min(bar_index - {y}GapBar - 1, maxFirstLegEntryBlockLifeBars)
                if {y}GapScanOffset >= 0
                    for gapOffset = {y}GapScanOffset to 0
                        if {y}GapState == 0
                            if {ginv}
                                {y}GapState := 2
                                {y}GapResolutionBar := bar_index - gapOffset
                            else if {y}GapDeparted and {gtouch}
                                {y}GapState := 1
                                {y}GapResolutionBar := bar_index - gapOffset
                            else if {gclear}
                                {y}GapDeparted := true
                if bar_index - {y}GapBar > maxFirstLegEntryBlockLifeBars and {y}GapState == 0
                    {y}GapState := 3
                    {y}GapResolutionBar := bar_index
                int {y}GapZoneId = nextFirstLegEntryObId
                nextFirstLegEntryObId += 1
                array.push(firstLegEntryObBoxes, box.new(left={y}GapBar - 2, top=math.max({y}GapStart, {y}GapEnd), right=bar_index, bottom=math.min({y}GapStart, {y}GapEnd), xloc=xloc.bar_index, extend=extend.none, bgcolor=color.new(color.gray, 90), border_color=color.new(color.gray, 60)))
                array.push(firstLegEntryObIds, {y}GapZoneId)
                array.push(firstLegEntryObParentSetupIds, {y}ParentSetupId)
                array.push(firstLegEntryObParentSweepIds, {y}ishAnchorSweepId)
                array.push(firstLegEntryObLegNumbers, {y}ChosenObLegNumber)
                array.push(firstLegEntryObScalpOnly, {y}CountertrendScalp)
                array.push(firstLegEntryObProtectedExtremes, {y}ProtectedExtreme)
                array.push(firstLegEntryObSupportLiquidityIds, na)
                array.push(firstLegEntryObSupportConsumed, false)
                array.push(firstLegEntryObSupportLiquidityKinds, "")
                array.push(firstLegEntryObSupportLiquidityPrices, na)
                array.push(firstLegEntryObDirections, {d})
                array.push(firstLegEntryObTops, math.max({y}GapStart, {y}GapEnd))
                array.push(firstLegEntryObBottoms, math.min({y}GapStart, {y}GapEnd))
                array.push(firstLegEntryObCreatedBars, bar_index)
                array.push(firstLegEntryObResolutionBars, {y}GapResolutionBar)
                array.push(firstLegEntryObStates, {y}GapState)
                array.push(firstLegEntryObZoneTypes, 2)
                array.push(firstLegEntryObDeparted, {y}GapDeparted)
                array.push(firstLegEntryObInvalidEdges, {y}StructuralEdge)
                array.push(firstLegEntryObMetas, {y}ZoneMeta)
                alert("T|ZONE|" + str.tostring(time_close) + "|0|" + str.tostring({y}GapZoneId) + "|2|" + str.tostring({y}GapState) + "|{d}|" + str.tostring({y}ParentSetupId) + "|" + {y}ZoneMeta + "|" + str.tostring(time[bar_index - b3]) + "|" + str.tostring({y}GapResolutionBar - bar_index) + "|" + str.tostring({y}ishAnchorSweepId), alert.freq_all)
                if showDoubleLegs and {y}GapState != 0
                    f_add_label({y}GapResolutionBar, {y}GapStart, "{Y} imbalance #" + str.tostring({y}GapZoneId) + ({y}GapState == 1 ? " · consumed before confirmation" : " · already invalid"), {'true' if d==1 else 'false'}, false)
'''+s[e:]
        s=one(s,f'str.tostring({y}ParentSetupId) + " · already retested"',f'str.tostring({y}ParentSetupId) + " · consumed before confirmation"')
    # ---------- R1 live part ----------
    a=line(s,r'^            bool entryObInvalidated = '); s=one(s,a,'''            int entryObZoneType = array.get(firstLegEntryObZoneTypes, entryObIndex)
            float entryObInvalidEdge = array.get(firstLegEntryObInvalidEdges, entryObIndex)
            bool entryObInvalidated = entryObDirection == 1 ? (blockBreakRule == "Wick" ? low < entryObInvalidEdge : close < entryObInvalidEdge) : (blockBreakRule == "Wick" ? high > entryObInvalidEdge : close > entryObInvalidEdge)
''')
    a=line(s,r'^            bool entryObTouched = '); s=one(s,a,'''            bool entryObDeparted = array.get(firstLegEntryObDeparted, entryObIndex)
            bool entryObTouched = entryObDeparted and (entryObDirection == 1 ? low <= entryObTop : high >= entryObBottom)
            if not entryObDeparted and (entryObDirection == 1 ? low > entryObTop : high < entryObBottom)
                array.set(firstLegEntryObDeparted, entryObIndex, true)
''')
    a=line(s,r'^                bool entryObQueueOverflow = '); s=one(s,a,a.replace('= f_queue','= entryObZoneType == 2 ? false : f_queue'))
    # resolution log
    s=s.rstrip('\n')+'''

if barstate.isconfirmed and array.size(firstLegEntryObIds) > 0
    for logIndex = 0 to array.size(firstLegEntryObIds) - 1
        if array.get(firstLegEntryObCreatedBars, logIndex) != bar_index and array.get(firstLegEntryObStates, logIndex) != 0 and array.get(firstLegEntryObResolutionBars, logIndex) == bar_index
            alert("T|RES|" + str.tostring(time_close) + "|0|" + str.tostring(array.get(firstLegEntryObIds, logIndex)) + "|" + str.tostring(array.get(firstLegEntryObStates, logIndex)), alert.freq_all)
'''
    # ---------- scanner ----------
    i=s.index('type LtfEntryScanner\n'); j=s.index('\n\n',i); s=s[:j]+'\n    array<float> fAllCloses = na\n    string meta = ""\n    int fClosesBelow = 0\n    int fClosesAbove = 0'+s[j:]
    a='parentState == 1 and parentResolutionBar == bar_index and parentCreatedBar < bar_index'
    s=one(s,a,a+' and array.get(firstLegEntryObZoneTypes, parentIndex) == scannerSlot')
    s=one(s,'bool intrabarReachedParentOb = intrabarLow <= parentTop and intrabarHigh >= parentBottom','bool intrabarReachedParentOb = array.get(firstLegEntryObDirections, parentIndex) == 1 ? intrabarLow <= parentTop : intrabarHigh >= parentBottom')
    C='candidateParentObId != scannerState.fLastConfirmedParentObId'
    s=one(s,'intrabarReachedParentOb and '+C,f'intrabarReachedParentOb and (na(scannerState.fLastConfirmedParentObId) or {C})')
    a='(scannerState.direction == 1 ? parentBottom : parentTop)\n'
    s=one(s,a,'array.get(firstLegEntryObInvalidEdges, parentIndex)\n                                scannerState.meta := array.get(firstLegEntryObMetas, parentIndex)\n                                scannerState.fAllCloses := array.new<float>()\n                                alert("T|ARM|" + str.tostring(time_close) + "|" + str.tostring(intrabarTime) + "|" + str.tostring(candidateParentObId), alert.freq_all)\n')
    a='                if scannerState.direction != 0 and not scannerState.fPatternReady\n                    scannerState.fSequence += 1\n'
    s=one(s,a,'''                // D3: the scan ends as soon as price trades beyond the structural level under the stop.
                bool scanStopBreached = scannerState.direction != 0 and (scannerState.direction == 1 ? intrabarLow < scannerState.stopReference : intrabarHigh > scannerState.stopReference)
                if scanStopBreached
                    alert("T|STOPBREACH|" + str.tostring(time_close) + "|" + str.tostring(intrabarTime) + "|" + str.tostring(scannerState.obId), alert.freq_all)
                    if showEntryTimeframeLabels
                        f_add_label(bar_index, scannerState.stopReference, "LTF scan cancelled · zone broken before confirmation · no entry", scannerState.direction == 1, false)
                    scannerState.fLastConfirmedParentObId := scannerState.obId
                    scannerState.direction := 0
                    scannerState.sweepId := na
                    scannerState.parentSetupId := na
                    scannerState.obId := na
'''+a+'                    array.push(scannerState.fAllCloses, intrabarClose)\n')
    for d,x,y in((1,'Bull','ltfBullReady'),(-1,'Bear','ltfBearReady')):
        a=line(s,rf'^                        bool lower{x}Sequence = ')
        s=one(s,a,a.replace(f'lower{x}Sequence =',f'lower{x}WickSequence =')+f'''                        bool lower{x}Sequence = false
                        if lower{x}WickSequence and scannerState.direction == {d}
                            float leg{x}Needed = p1Price + (p1Price - p0Price) * researchLegTwoShare
                            for closeSequence = p2Sequence + 1 to p3Sequence
                                float legClose = array.get(scannerState.fAllCloses, closeSequence - 1)
                                if legClose {'>' if d==1 else '<'} p1Price and legClose {'>=' if d==1 else '<='} leg{x}Needed {'-' if d==1 else '+'} syminfo.mintick * 0.001
                                    lower{x}Sequence := true
''')
    a='                        if ltfBullReady or ltfBearReady\n'
    s=one(s,a,'''                        if (scannerState.direction == 1 and lowerBullWickSequence and not ltfBullReady) or (scannerState.direction == -1 and lowerBearWickSequence and not ltfBearReady)
                            bool trSw = scannerState.direction == 1 ? lowerBullSweepFresh : lowerBearSweepFresh
                            bool trMo = scannerState.direction == 1 ? lowerBullMomentumInFirstLeg : lowerBearMomentumInFirstLeg
                            bool trBo = scannerState.direction == 1 ? lowerBullBosInLeg : lowerBearBosInLeg
                            bool trCl = scannerState.direction == 1 ? lowerBullSequence : lowerBearSequence
                            bool trAny = false
                            for closeSequence = p2Sequence + 1 to p3Sequence
                                if scannerState.direction * (array.get(scannerState.fAllCloses, closeSequence - 1) - p1Price) > 0
                                    trAny := true
                            alert("T|LTFREJ|" + str.tostring(time_close) + "|" + str.tostring(intrabarTime) + "|" + str.tostring(scannerState.obId) + "|" + (trSw ? "" : "noSweep ") + (trMo ? "" : "noMomentum ") + (trBo ? "" : "noBOS ") + (trCl ? "" : trAny ? "smallBreak" : "wickOnly"), alert.freq_all)
'''+a)
    # gap edges for the entry timeframe: keep both sides
    s=one(s,'                            float fvgBoundaryEntry = na\n','                            float fvgBoundaryEntry = na\n                            float fvgFarEdge = na\n')
    s=one(s,'                                        fvgBoundaryEntry := array.get(scannerState.fBullFvgTops, fvgIndex)\n','                                        fvgBoundaryEntry := array.get(scannerState.fBullFvgTops, fvgIndex)\n                                        fvgFarEdge := array.get(scannerState.fBullFvgBottoms, fvgIndex)\n')
    s=one(s,'                                        fvgBoundaryEntry := array.get(scannerState.fBearFvgBottoms, fvgIndex)\n','                                        fvgBoundaryEntry := array.get(scannerState.fBearFvgBottoms, fvgIndex)\n                                        fvgFarEdge := array.get(scannerState.fBearFvgTops, fvgIndex)\n')
    # ---------- R3 + R4 plan ----------
    i=s.index('                            float stopBufferPrice = countertrendStopBufferUnits'); j=s.index('                            float firstTargetPrice = stopValid')
    s=s[:i]+'''                            float researchPip = researchPipSize > 0 ? researchPipSize : f_price_base_unit()
                            float stopBufferPrice = researchStopBufferUnits * researchPip
                            float structuralStop = scannerState.scalpOnly ? p2Price : scannerState.stopReference
                            float entryStopReference = readyDirection == 1 ? math.floor((structuralStop - stopBufferPrice) / syminfo.mintick + 0.000001) * syminfo.mintick : math.ceil((structuralStop + stopBufferPrice) / syminfo.mintick - 0.000001) * syminfo.mintick
                            array<string> zoneFields = str.split(scannerState.meta, "|")
                            float metaObNear = str.tonumber(array.get(zoneFields, 0))
                            float metaGapStart = str.tonumber(array.get(zoneFields, 2))
                            float metaGapEnd = str.tonumber(array.get(zoneFields, 3))
                            float metaGapAtr = str.tonumber(array.get(zoneFields, 4))
                            bool metaJoined = array.get(zoneFields, 5) != "0"
                            bool metaStrong = array.get(zoneFields, 6) == "1"
                            // The order block of the same setup stays usable unless it is absent, expired, broken
                            // or was already consumed before confirmation.
                            int setupObState = 4
                            for zoneIndex = 0 to array.size(firstLegEntryObIds) - 1
                                if array.get(firstLegEntryObParentSetupIds, zoneIndex) == scannerState.parentSetupId and array.get(firstLegEntryObZoneTypes, zoneIndex) == 1
                                    int storedObState = array.get(firstLegEntryObStates, zoneIndex)
                                    setupObState := storedObState == 1 and array.get(firstLegEntryObResolutionBars, zoneIndex) > array.get(firstLegEntryObCreatedBars, zoneIndex) ? 0 : storedObState
                            bool obUsable = not na(metaObNear) and setupObState == 0
                            float gapHeight = math.abs(metaGapStart - metaGapEnd)
                            bool gapNarrow = not na(gapHeight) and not na(metaGapAtr) and gapHeight <= metaGapAtr * researchNarrowAtr
                            float gapReference = gapNarrow ? (metaGapStart + metaGapEnd) / 2.0 : metaGapEnd
                            string modeKey = str.substring(researchEntryMode, 0, 1)
                            float selectedEntryPrice = na
                            if modeKey == "A" and scannerSlot == 1
                                selectedEntryPrice := metaObNear
                            if modeKey == "B" and scannerSlot == 2
                                selectedEntryPrice := metaGapEnd
                            if modeKey == "C" and scannerSlot == 2 and gapNarrow
                                selectedEntryPrice := gapReference
                            if modeKey == "D"
                                selectedEntryPrice := obUsable ? metaObNear : scannerSlot == 2 ? gapReference : na
                            if modeKey == "E" and scannerSlot == 1 and metaJoined and metaStrong
                                selectedEntryPrice := metaObNear
                            // One plan per setup.
                            if array.includes(researchPlannedSetups, scannerState.parentSetupId)
                                selectedEntryPrice := na
                            // Countertrend scalp: the entry-timeframe stop is used when it lies behind the entry; otherwise the zone's own structural level.
                            if scannerState.scalpOnly and not na(selectedEntryPrice) and readyDirection * (selectedEntryPrice - p2Price) <= 0
                                structuralStop := scannerState.stopReference
                                entryStopReference := readyDirection == 1 ? math.floor((structuralStop - stopBufferPrice) / syminfo.mintick + 0.000001) * syminfo.mintick : math.ceil((structuralStop + stopBufferPrice) / syminfo.mintick - 0.000001) * syminfo.mintick
                            // The plan is published at the chart candle's close: reject it if the level broke meanwhile.
                            bool brokenBeforePublication = false
                            for laterIndex = intrabarIndex to array.size(scannerTimes) - 1
                                if readyDirection == 1 ? array.get(scannerLows, laterIndex) < structuralStop : array.get(scannerHighs, laterIndex) > structuralStop
                                    brokenBeforePublication := true
                            string levelList = ""
                            if array.size(liquidityLevelIds) > 0
                                for levelIndex = 0 to array.size(liquidityLevelIds) - 1
                                    if array.get(liquidityLevelStates, levelIndex) == 0 and array.get(liquidityLevelDirections, levelIndex) == readyDirection
                                        levelList += str.tostring(array.get(liquidityLevelPrices, levelIndex)) + ","
                            alert("T|SIG|" + str.tostring(time_close) + "|" + str.tostring(intrabarTime) + "|" + str.tostring(scannerState.obId) + "|" + str.tostring(scannerSlot) + "|" + str.tostring(readyDirection) + "|" + str.tostring(scannerState.parentSetupId) + "|" + (brokenBeforePublication ? "1" : "0") + "|" + str.tostring(setupObState) + "|" + str.tostring(scannerState.stopReference) + "|" + str.tostring(p2Price) + "|" + str.tostring(fvgBoundaryEntry) + "|" + str.tostring(fvgFarEdge) + "|" + str.tostring(intrabarAtr) + "|" + str.tostring(intrabarClose) + "|" + scannerState.meta + "|" + levelList, alert.freq_all)
                            float initialRisk = na(selectedEntryPrice) ? na : readyDirection == 1 ? selectedEntryPrice - entryStopReference : entryStopReference - selectedEntryPrice
                            bool stopValid = not na(initialRisk) and initialRisk > 0 and not na(entryStopReference) and not brokenBeforePublication
'''+s[j:]
    a='                            float acceptedEntryPrice = tradePlanValid ? selectedEntryPrice : na\n'
    s=one(s,a,a+'''                            if tradePlanValid
                                array.push(researchPlannedSetups, scannerState.parentSetupId)
                                alert("T|PLAN|" + str.tostring(time_close) + "|" + str.tostring(intrabarTime) + "|" + str.tostring(scannerState.obId) + "|" + str.tostring(readyDirection) + "|" + str.tostring(acceptedEntryPrice) + "|" + str.tostring(entryStopReference) + "|" + str.tostring(firstTargetPrice) + "|" + str.tostring(finalTargetPrice), alert.freq_all)
''')
    s=one(s,'"LTF sequence confirmed but selected entry exceeds the " + str.tostring(maxEntryStopLossUnits, "#.0") + " pip/tick maximum stop-loss cap or has invalid stop placement · no entry"','"LTF sequence confirmed · no valid entry reference or stop for this mode · no entry"')
    a='var array<int> firstLegEntryObZoneTypes = na\n'; s=one(s,a,a+'var array<int> researchPlannedSetups = na\n')
    a='    firstLegEntryObZoneTypes := array.new<int>()\n'; s=one(s,a,a+'    researchPlannedSetups := array.new<int>()\n')
    a='                    if scannerState.direction != 0 and scannerState.ltfAge > maxEntryTimeframePatternBars\n'
    s=one(s,a,a+'''                        alert("T|TIMEOUT|" + str.tostring(time_close) + "|" + str.tostring(intrabarTime) + "|" + str.tostring(scannerState.obId), alert.freq_all)
                        if showEntryTimeframeLabels
                            f_add_label(bar_index, close, "LTF scan expired · no confirmation within " + str.tostring(maxEntryTimeframePatternBars) + " bars · no entry", scannerState.direction == 1, false)
''')
    # slot 1 scans order blocks, slot 2 scans imbalances, both on entry timeframe 1
    a=line(s,r'^f_process_entry_scanner\(entryScanner1,'); b=line(s,r'^f_process_entry_scanner\(entryScanner2,'); c=line(s,r'^f_process_entry_scanner\(entryScanner3,')
    s=one(s,b,a.replace('entryScanner1','entryScanner2').replace('entryLowerTimeframe1, 1,','entryLowerTimeframe1, 2,')); s=one(s,c,'')
    # HTF rejection log; leg 1 ended by a deep pullback
    a='        bool bullSetupQualifiedRaw = '
    s=one(s,a,'''        if not legOneAlive and not bullOptionBQualified and not bearOptionBQualified and ((bullishSequence and bullishAnchorSweepValid and bullFirstLegMomentumOk) or (bearishSequence and bearishAnchorSweepValid and bearFirstLegMomentumOk))
            alert("T|DEEP|" + str.tostring(time_close) + "|0|0|" + str.tostring(legOneRetrace), alert.freq_all)
            if showDoubleLegs
                f_add_label(b3, v3, "NO SETUP · pullback took " + str.tostring(legOneRetrace * 100, "#") + "% of leg 1", bullishSequence, false)
'''+a)
    a='        // Annotate otherwise-qualified parent patterns rejected by the separate HTF regime gate.\n'
    s=one(s,a,'''        if (bullSetupQualifiedRaw and not bullHtfAllowed) or (bearSetupQualifiedRaw and not bearHtfAllowed)
            alert("T|HTFREJ|" + str.tostring(time_close) + "|0|0|" + (htfBiasIsHigher ? "strong opposite trend" : "invalid filter timeframe"), alert.freq_all)
'''+a)
    return s
OFF="showPivotLabels showInternalPivotLabels showWickBreaks showCloseBreaks showChoch showBlockLifecycleLabels showLiquidityLabels showLtfTradePlanLevels showEntryTimeframeLabels showHtfRegimeDiagnostics trackHtf1Structure trackHtf2Structure enableHtfStructureAlerts trackHtf1Fvgs trackHtf2Fvgs showHtfFvgLabels enableHtfFvgAlerts trackLtf1Projection trackLtf2Projection enableLtfProjectionAlerts showDoubleLegs showFirstLegRetracement".split()
def fast(s):
    for o in OFF:
        s,k=re.subn(r'(?m)^(bool '+o+r' = input\.bool\()true',r'\1false',s); assert k==1,(o,k)
    return s
if __name__=='__main__':
    s=build(); open('pine/research.pine','w').write(s); open('pine/research_f.pine','w').write(fast(s)); print(len(s.split('\n')))
