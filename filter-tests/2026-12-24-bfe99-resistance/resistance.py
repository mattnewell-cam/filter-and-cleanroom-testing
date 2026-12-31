"""Resistance of one BFE99 25 gsm layer from a 100 L bag fill.
Net air into the bag = flow through the filter - leak out of the bag. In units of pressure across the filter:
net = P - leak(bag pressure), with leak = P at the steady end, so the steady end counts as zero.
Bag pressure = fan pressure - P. Fan pressure rises as flow falls: `rise` Pa between the free fill and the steady end.
Leak ~ (bag pressure)^n: n = 0.5 for open gaps, 1 for fine pores. Start = bag released, end = fan off."""
import csv,statistics as st
from datetime import datetime
D=[(datetime.fromisoformat(r['time']),float(r['pressure_pa'])) for r in csv.DictReader(open('bag_fill.csv'))]
h=lambda a:datetime(2026,12,24,*map(int,a.split(':')))
rel=max((p,t) for t,p in D if h('20:45:50')<=t<=h('20:46:05'))[1]
off=next(t for t,p in D if t>h('20:50:40') and p<20)
free=st.mean(p for t,p in D if h('20:46:05')<=t<=h('20:49:20')); end=st.mean(p for t,p in D if h('20:50:25')<=t<=h('20:50:43'))
q=[(t,p) for t,p in D if rel<t<off]
def total(rise,n):
    s=0
    for a,b in zip(q,q[1:]):
        p=(a[1]+b[1])/2; fan=free+rise*min(1,max(0,(free-p)/(free-end))); bag=max(0,fan-p) if a[0]>h('20:49:20') else 0   # bag slack until then; sensor noise would otherwise count as leak
        s+=(b[0]-a[0]).total_seconds()*(p-end*(bag/(free+rise-end))**n)
    return s
if __name__=='__main__':
    print('released',rel.time(),'off',off.time(),'free %.1f Pa, steady end %.1f Pa'%(free,end))
    print('no leak subtracted %.0f Pa s'%sum((b[0]-a[0]).total_seconds()*(a[1]+b[1])/2 for a,b in zip(q,q[1:])))
    for rise in(0,5,15):
        for n in(.5,.65,1):
            x=total(rise,n); print('fan rise %2d Pa, bag at end %.0f Pa, n %.2f: %.0f Pa s  74 mm %.2f, 60 mm %.2f Pa per cm/s'%(rise,free+rise-end,n,x,43.0*x/1e5,28.3*x/1e5))
