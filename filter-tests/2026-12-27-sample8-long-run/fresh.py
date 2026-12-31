"""Four fresh sample 8 pieces one at a time at 100 Pa before the long run. Inlet x 0.947, undercount corrected."""
import csv,statistics as st
from math import log,sqrt
true=lambda c:c/(1-4.30e-7*c); s=lambda t:sum(float(x)*m for x,m in zip(t.split(':'),(3600,60,1)))
pr=[(s(r['time'][11:19]),float(r['pressure_pa'])) for r in csv.DictReader(open('pressure_fresh.csv'))]
for r in csv.DictReader(open('fresh.csv')):
    N=st.mean(true(.947*float(r[k])) for k in('inlet_before','inlet_after')); x=[float(v) for v in r['outlet_03_per_L'].split()]; y=[true(v) for v in x]; m=st.mean(y); L=log(N/m)
    p=st.mean(q for t,q in pr if s(r['start'])<=t<=s(r['end'])-10)
    print(f"{r['piece']}: {p:.1f} Pa, inlet {N:.0f}/L, outlet {m:.0f}/L +-{100*max(st.stdev(y)/sqrt(len(y))/m,1/sqrt(sum(x)/30)):.0f}%, through {100*m/N:.3f}%, {L/log(10):.2f} logs, QF {1000*L/p:.0f} /kPa")
