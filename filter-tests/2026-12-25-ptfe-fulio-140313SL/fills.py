"""Resistance from three small-bag fills through the 74 mm holder: flow through the filter minus the bag's leak.
Pressure across the filter falls as the bag tightens; bag pressure = free - reading; leak = steady-end flow x (bag pressure/its end value)^n."""
import csv,statistics as st
from datetime import datetime
def load(f): return [(datetime.fromisoformat(r['time']),float(r['pressure_pa'])) for r in csv.DictReader(open(f))]
h=lambda a:datetime(2026,12,25,*map(int,a.split(':')))
V=(47**2*49.7/3.14159265-.112*47**3)/1000; A=43.0; X=load('pressure_8V_12V.csv')
def run(name,D,a,b,f,e,drop):
    # f: window for the free (loose bag) pressure; e: steady end, window or None; drop: when the bag starts to tighten
    q=[(t,p) for t,p in D if h(a)<=t<=h(b) and p>3]; s=q[0][0]
    m=lambda w:st.mean(p for t,p in q if h(w[0])<=t<=h(w[1])); free=m(f); end=m(e) if e else None
    I=lambda n:sum((y[0]-x[0]).total_seconds()*((x[1]+y[1])/2-(0 if n is None else end*min(1,max(0,free-(x[1]+y[1])/2)/(free-end))**n if x[0]>h(drop) else 0)) for x,y in zip(q,q[1:]))
    loose=sum((y[0]-x[0]).total_seconds()*(x[1]+y[1])/2 for x,y in zip(q,q[1:]) if x[0]<=h(drop))
    print(f'{name}: {s.time()} {(q[-1][0]-s).total_seconds():.0f} s, free {free:.1f}, end',None if end is None else round(end,1),
      '| to tightening %.0f Pa s = %.1f Pa per cm/s if full then'%(loose,A*loose/V/1000),'| all, no leak %.1f'%(A*I(None)/V/1000),
      '' if end is None else '| net of leak %s'%[round(A*I(n)/V/1000,1) for n in(.5,1)], '' if end is None else 'leak %.1f L/min per R=23.7'%(end/23.7*A*.06))
if __name__=='__main__':
    run('69 Pa',load('pressure.csv'),'12:40:05','12:44:30',('12:40:20','12:41:00'),('12:44:00','12:44:24'),'12:41:30')
    run('185 Pa',X,'12:58:55','13:01:20',('12:59:15','12:59:40'),('13:00:45','13:01:12'),'12:59:45')
    run('388 Pa',X,'13:03:38','13:04:40',('13:03:45','13:04:13'),None,'13:04:14')
    # 388 Pa run has no steady end; the other two leak about 1 Pa of filter flow per Pa in the bag, so use that
    q=[(t,p) for t,p in X if h('13:03:38')<=t<=h('13:04:24') and p>3]
    net=sum((y[0]-x[0]).total_seconds()*((x[1]+y[1])/2-(max(0,387.5-(x[1]+y[1])/2) if x[0]>h('13:04:14') else 0)) for x,y in zip(q,q[1:]))
    print('388 Pa net of leak, to 13:04:24: %.1f; velocity cm/s while loose:'%(A*net/V/1000),[round(p/r,1) for p,r in((68.6,22.5),(185.4,26.6),(387.5,A*net/V/1000))])
