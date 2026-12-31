"""74 mm holder, FLO-140313SL: pressure integrals of the logged runs, and resistance from the 12:40 fill (leak subtracted, small bag 23.3 L)."""
import csv,sys
from datetime import datetime
D=[(datetime.fromisoformat(r['time']),float(r['pressure_pa'])) for r in csv.DictReader(open('pressure.csv'))]
h=lambda a:datetime(2026,12,25,*map(int,a.split(':')))
for a,b in(('12:19:50','12:21:10'),('12:29:40','12:31:10'),('12:33:10','12:36:20'),('12:40:05','12:44:30')):
    q=[(t,p) for t,p in D if h(a)<=t<=h(b) and p>3]; I=sum((y[0]-x[0]).total_seconds()*(x[1]+y[1])/2 for x,y in zip(q,q[1:]))
    print(q[0][0].time(),q[-1][0].time(),'%.0f s raw %.0f Pa s; litres at 23.7: %.1f'%((q[-1][0]-q[0][0]).total_seconds(),I,I*43/23.7/1000))
q=[(t,p) for t,p in D if h('12:40:05')<=t<=h('12:44:30') and p>3]; end=34.5
for drop in('12:41:30','12:42:50'):
  for free in(66,68):
    for n in(.5,1):
      net=sum((y[0]-x[0]).total_seconds()*((x[1]+y[1])/2-(end*min(1,(max(0,free-(x[1]+y[1])/2)/(free-end)))**n if x[0]>h(drop) else 0)) for x,y in zip(q,q[1:]))
      print(drop,free,n,'net %.0f  R small bag %.1f  big %.1f'%(net,43*net/23318,43*net/100600))
