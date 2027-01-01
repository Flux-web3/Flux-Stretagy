"""The 10R to 20R limits are inclusive, for longs and mirrored shorts, on 5-digit, 3-digit and gold prices."""
import evalr as E
n=0
for sym,base,pip,tick in(('EURUSD',1.1,1e-4,1e-5),('USDJPY',150.,.01,.001),('XAUUSD',2500.,.1,.001)):
    for risk in(3,4.3,7.7,12.9,31):
        for k in range(200):
            e0=round(base+k*37*tick,6)
            for d in(1,-1):
                for off,R,ok in((0,10,1),(0,20,1),(-1,10,0),(1,10,1),(1,20,0),(-1,20,1)):
                    st=round(e0-d*risk*pip,6); r=d*(e0-st); lv=round(e0+d*(R*r+off*tick),6)
                    s=dict(late=False,obn=e0,obst=0,gs=None,ge=None,gatr=None,slot=1,d=d,sym=sym,p2=e0,ref=st,scalp=False,liq=[lv],px=e0,join=0,strong=0)
                    p=E.plan(s,'D',0); n+=1; assert (p[3] is not None)==bool(ok),(sym,d,risk,off,R,abs(lv-e0)/r)
print('10R/20R limit checks passed:',n)
