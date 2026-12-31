"""Pieces A, B, C one at a time at 100 Pa. Inlet x 0.947 (counter 141 to 142, assumed the usual way round), both undercount corrected."""
import csv,statistics as st
from math import log,sqrt
true=lambda c:c/(1-4.30e-7*c); s=lambda t:sum(float(x)*m for x,m in zip(t.split(':'),(3600,60,1)))
pr=[(s(r['time'][11:19]),float(r['pressure_pa'])) for r in csv.DictReader(open('pressure.csv'))]
for r in csv.DictReader(open('readings.csv')):
    p=st.mean(y for t,y in pr if s(r['fan_on'])+15<=t<=s(r['fan_off'])-15); N=st.mean(true(.947*float(r[k])) for k in('inlet_before','inlet_after'))
    x=[true(float(v)) for v in r['outlet_03_per_L'].split()]; m=st.mean(x); q=m/N
    print(f"{r['piece']}: {p:.1f} Pa, inlet {N:.0f}/L, outlet {m:.0f}/L +-{100*st.stdev(x)/sqrt(len(x))/m:.0f}%, through {100*q:.3f}%, {-log(q)/log(10):.2f} logs, QF {-1000*log(q)/p:.1f} /kPa")
