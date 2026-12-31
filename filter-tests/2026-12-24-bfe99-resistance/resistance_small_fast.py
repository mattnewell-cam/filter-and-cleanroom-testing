"""Third fill: the small bag again (23.3 L), about 60 Pa. Same net-air sum: flow through the filter minus the bag's leak, steady end = zero."""
import csv,statistics as st
from datetime import datetime
from resistance_small import vol
D=[(datetime.fromisoformat(r['time']),float(r['pressure_pa'])) for r in csv.DictReader(open('bag_fill_small_fast.csv'))]
h=lambda a:datetime(2026,12,24,*map(int,a.split(':')))
avg=lambda a,b:st.mean(p for t,p in D if h(a)<=t<=h(b))
start=next(t for t,p in D if t>h('21:33:55') and p>3); off=next(t for t,p in D if t>h('21:35:10') and p<6)
free=avg('21:34:40','21:34:50'); end=avg('21:35:05','21:35:11'); drop=h('21:34:50'); V=vol(47,49.7)
q=[(t,p) for t,p in D if start<=t<=off]
print('start',start.time(),'off',off.time(),'%.0f s, free %.1f, steady end %.1f Pa, %.1f L'%((off-start).total_seconds(),free,end,V))
print('zero before %.2f, last reading %s %.2f'%(avg('21:33:55','21:34:01'),D[-1][0].time(),D[-1][1]))
raw=sum((y[0]-x[0]).total_seconds()*(x[1]+y[1])/2 for x,y in zip(q,q[1:]))
for n in(.5,1):
    net=sum((y[0]-x[0]).total_seconds()*((x[1]+y[1])/2-(end*(max(0,free-(x[1]+y[1])/2)/(free-end))**n if x[0]>drop else 0)) for x,y in zip(q,q[1:]))
    print('n',n,'raw %.0f net %.0f Pa s: %.2f Pa per cm/s'%(raw,net,43.0*net/V/1000))
