"""Stack 1 after its burn: each layer alone at 50 Pa, QF kept, and the burn's dose from the outlet counts with the penetration forced to the measured end point."""
import csv,statistics as st
from math import exp,log,sqrt
from burn_estimate import PTS,K
true=lambda c:c/(1-4.30e-7*c); F={'1A':.000880,'1B':.000450,'2A':.000845,'2B':.000774}; R={}
for r in csv.DictReader(open('after1.csv')):
    N=st.mean(true(.947*float(q)) for q in r['inlet_141_displayed'].split()); x=[true(float(q)) for q in r['outlet_142_displayed'].split()]
    p=st.mean(x)/N; se=st.stdev(x)/sqrt(len(x))/st.mean(x); f=F[r['piece']]; R[r['piece']]=(p,log(p)/log(f))
    print(f"{r['piece']}: inlet {N:.0f}/L real, outlet {st.mean(x):.0f}/L (+-{100*se:.0f}%), {100*f:.3f}% -> {100*p:.3f}% through, logs {-log(f)/log(10):.2f} -> {-log(p)/log(10):.2f}, QF kept {100*R[r['piece']][1]:.0f}%")
def inv(q): return next(a[0]+(b[0]-a[0])*(a[1]-q)/(a[1]-b[1]) for a,b in zip(PTS,PTS[1:]) if a[1]>=q>=b[1])
def kept(d):
    for a,b in zip(PTS,PTS[1:]):
        if d<=b[0]: return a[1]+(b[1]-a[1])*(d-a[0])/(b[0]-a[0])
kA,kB=R['1A'][1],R['1B'][1]; DA,DB=inv(kA),inv(kB); print(f'single-layer curve (6.0 cm/s): {100*kA:.0f}% is reached at {DA:.0f} mg/m2, {100*kB:.0f}% at {DB:.0f}')
x=[float(q) for q in next(csv.DictReader(open('burn1.csv')))['outlet_03_per_L'].split()]; dt=360/(len(x)-1); O=dt*(sum(x)-(x[0]+x[-1])/2); need=O*.103*K*1e-9
LA,LB=-log(F['1A']),-log(F['1B'])
# D total on 1A: 1A follows the curve's shape stretched to end at kA; 1B's loss grows in proportion to the smoke that has got through 1A
n=4000; pa=[exp(-LA*kept(DA*(i+.5)/n)) for i in range(n)]; c=0; m=0
for q in pa: c+=q; m+=q*exp(-LB*(1-(1-kB)*c/sum(pa)))
D=need/(m/n); print(f'outlet integral {O:.0f}/L s; dose on 1A {D:.0f} mg/m2 (ln-linear in dose {need/((lambda a,b:(b-a)/log(b/a))(F["1A"]*F["1B"],R["1A"][0]*R["1B"][0])):.0f}); through 1A {100*sum(pa)/n:.2f}% on average, so {D*sum(pa)/n:.1f} mg/m2 on 1B by count; curve keeps {100*kept(D):.0f}% at 1A dose, {100*kept(D*sum(pa)/n):.0f}% at 1B dose; 1B loss equals {DB:.0f} mg/m2')
