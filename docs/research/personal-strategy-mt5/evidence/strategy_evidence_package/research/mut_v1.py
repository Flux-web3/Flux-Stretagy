"""Mutants of the research copy: each breaks exactly one rule."""
from mk import *
b=build(); V={}
def two(s,f):
    for y in('bull','bear'): s=f(s,y)
    return s
V['x_noconsume']=two(b,lambda s,y:one(s,f'if {y}ObTouched and {y}ObDeparted','if false'))
V['x_gapnoconsume']=two(b,lambda s,y:one(s,f'else if {y}GapDeparted and ','else if false and '))
V['x_nodepart']=two(b,lambda s,y:one(s,f'if {y}ObTouched and {y}ObDeparted',f'if {y}ObTouched'))
V['x_wicktwoleg']=one(one(b,' and f_leg_closes_beyond(b2, b3, v1, 1)',''),' and f_leg_closes_beyond(b2, b3, v1, -1)','')
V['x_ltfwick']=one(one(b,'if legClose > p1Price','if true'),'if legClose < p1Price','if true')
V['x_nomonitor']=one(b,'bool scanStopBreached = scannerState.direction != 0 and','bool scanStopBreached = false and')
V['x_nolate']=one(b,'                                    brokenBeforePublication := true','                                    brokenBeforePublication := false')
V['x_bufsign']=one(b,'float stopBufferPrice = researchStopBufferUnits * researchPip','float stopBufferPrice = -researchStopBufferUnits * researchPip')
V['x_gapstart']=one(b,'                                selectedEntryPrice := metaGapEnd','                                selectedEntryPrice := metaGapStart')
V['x_nopref']=one(b,'obUsable ? metaObNear : scannerSlot == 2 ? gapReference : na','scannerSlot == 2 ? gapReference : na')
V['x_noguard']=one(b,'(na(scannerState.fLastConfirmedParentObId) or candidateParentObId != scannerState.fLastConfirmedParentObId)','candidateParentObId != scannerState.fLastConfirmedParentObId')
V['x_htfbypass']=one(one(b,'bool htfBiasConfigurationValid = not enableHtfRegimeFilter or htfBiasIsHigher','bool htfBiasConfigurationValid = true'),'(htfBiasIsHigher and (htfStrongDirection == 0 or','(true or (htfStrongDirection == 0 or',2)
for n,s in V.items(): open(f'pine/{n}.pine','w').write(fast(s))
print(len(V))
