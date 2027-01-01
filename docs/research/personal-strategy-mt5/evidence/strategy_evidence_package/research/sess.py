"""Session windows in local time with daylight saving. Boundaries: start included, end excluded."""
import datetime as D,functools
from zoneinfo import ZoneInfo
S={'Asia':('Asia/Tokyo',9,18),'London':('Europe/London',8,17),'New York':('America/New_York',8,17)}
W=['Asia only','Asia-London','London only','London-New York','New York only','Outside all']
Z={k:ZoneInfo(v[0]) for k,v in S.items()}
def inside(ms):
    u=D.datetime.fromtimestamp(ms/1000,D.timezone.utc); r=[]
    for k,(z,a,b) in S.items():
        l=u.astimezone(Z[k])
        if l.weekday()<5 and a<=l.hour<b: r.append(k)
    return tuple(r)
M={('Asia',):'Asia only',('Asia','London'):'Asia-London',('London',):'London only',('London','New York'):'London-New York',('New York',):'New York only',():'Outside all'}
def win(ms): return M[inside(ms)]
if __name__=='__main__':
    t=lambda s:int(D.datetime.fromisoformat(s+'+00:00').timestamp()*1000)
    def ck(s,w): assert win(t(s))==w,(s,win(t(s)),w)
    ck('2026-01-14 12:59','London only');ck('2026-01-14 13:00','London-New York');ck('2026-01-14 16:59','London-New York');ck('2026-01-14 17:00','New York only');ck('2026-01-14 21:59','New York only');ck('2026-01-14 22:00','Outside all');ck('2026-01-14 08:30','Asia-London');ck('2026-01-14 23:30','Outside all');ck('2026-01-14 09:00','London only')
    ck('2026-07-15 07:00','Asia-London');ck('2026-07-15 12:00','London-New York');ck('2026-07-15 16:00','New York only');ck('2026-07-15 21:00','Outside all')
    # weeks when only the USA has changed its clocks (8-29 March 2026) and in autumn (25 October - 1 November 2026): five hours of overlap
    ck('2026-03-10 12:00','London-New York');ck('2026-03-10 16:59','London-New York');ck('2026-03-10 11:59','London only');ck('2026-10-27 12:00','London-New York');ck('2026-10-27 16:59','London-New York')
    ck('2026-01-10 14:00','Outside all');ck('2026-01-11 23:59','Outside all');ck('2026-01-12 00:00','Asia only')
    print('session checks passed: 21')
