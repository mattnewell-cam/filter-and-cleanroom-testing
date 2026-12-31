"""Each layer alone at 100 Pa after the slow burns, against its fresh sweep (../2026-12-27-abc-100pa). QF kept = lnP now / lnP fresh; error from scatter and counting."""
import csv,statistics as st
from math import log,sqrt
true=lambda c:c/(1-4.30e-7*c); s=lambda t:sum(float(x)*m for x,m in zip(t.split(':'),(3600,60,1)))
pr=[(s(r['time'][11:19]),float(r['pressure_pa'])) for r in csv.DictReader(open('pressure.csv'))]
def sweep(r):
    N=st.mean(true(.947*float(r[k])) for k in('inlet_before','inlet_after')); x=[float(v) for v in r['outlet_03_per_L'].split()]; y=[true(v) for v in x]; m=st.mean(y)
    return -log(m/N),max(st.stdev(y)/sqrt(len(y))/m,1/sqrt(sum(x)/30))
F={r['piece']:sweep(r) for r in csv.DictReader(open('../2026-12-27-abc-100pa/readings.csv'))}
from math import exp
for r in csv.DictReader(open('after.csv')):
    L,e=sweep(r); L0,e0=F[r['piece']]; p=st.mean(y for t,y in pr if s(r['start'])+5<=t<=s(r['end'])-10); k=L/L0
    print(f"after burn {r['after_burn']}, {r['piece']}: {p:.1f} Pa, {100*exp(-L0):.3f}% -> {100*exp(-L):.3f}% through, QF kept {100*k:.0f}% +-{100*k*sqrt((e/L)**2+(e0/L0)**2):.1f}")
f=[7.04,7.71,7.08,7.16]+[F[k][0]*2**.245 for k in'AB']; m,sd=st.mean(f),st.stdev(f); print('fresh pieces without C, -lnP at 50 Pa: mean %.2f sd %.2f (%.0f%%); first two old-fan pieces at %.1f and %.1f sd'%(m,sd,100*sd/m,(6.36-m)/sd,(5.70-m)/sd))
