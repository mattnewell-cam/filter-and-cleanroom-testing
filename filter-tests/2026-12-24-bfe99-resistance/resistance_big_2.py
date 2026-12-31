"""Fourth fill, taken as the big bag (73 x 85 cm). Same net-air sum: flow through the filter minus the bag's leak, steady end = zero.
Second part: what each big-bag fill must have leaked if the layer is 6.1 Pa per cm/s, as both small-bag fills gave."""
import csv,statistics as st
from datetime import datetime
from resistance_small import vol
h=lambda a:datetime(2026,12,24,*map(int,a.split(':')))
def load(f): return [(datetime.fromisoformat(r['time']),float(r['pressure_pa'])) for r in csv.DictReader(open(f))]
def gross(q): return sum((y[0]-x[0]).total_seconds()*(x[1]+y[1])/2 for x,y in zip(q,q[1:]))
D=load('bag_fill_big_2.csv'); V=vol(73,85)
start=next(t for t,p in D if t>h('21:47:00') and p>15); off=next(t for t,p in D if t>h('21:54:30') and p<20)
avg=lambda a,b:st.mean(p for t,p in D if h(a)<=t<=h(b))
free=avg('21:50:30','21:51:30'); end=avg('21:54:24','21:54:31'); drop=h('21:51:45')
q=[(t,p) for t,p in D if start<=t<=off]; g=gross(q)
print('%.0f s, top %.1f, steady end %.1f Pa, %.1f L, gross %.0f Pa s'%((off-start).total_seconds(),free,end,V,g))
for n in(.5,1):
    net=sum((y[0]-x[0]).total_seconds()*((x[1]+y[1])/2-(end*(min(1,max(0,free-(x[1]+y[1])/2)/(free-end)))**n if x[0]>drop else 0)) for x,y in zip(q,q[1:]))
    print('n',n,'net %.0f: %.1f Pa per cm/s'%(net,43*net/V/1000))
print('up to the pressure starting to drop: %.1f'%(43*gross([a for a in q if a[0]<=drop])/V/1000))
R=6.1; F=load('bag_fill.csv'); q1=[a for a in F if h('20:45:57')<a[0]<datetime(2026,12,24,20,50,47,200000)]
for n,x,e in(('first',q1,34.4),('fourth',q,end)):
    T=(x[-1][0]-x[0][0]).total_seconds(); through=43*gross(x)/R/1000
    print(n,'at R 6.1: %.0f L through the filter, %.0f L leaked, %.0f L/min on average; leak at the end %.0f L/min'%(through,through-V,(through-V)/T*60,43*e/R*60/1000))
