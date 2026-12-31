"""Stack 2's pieces, each alone at 200 Pa before its burn. Old-fan curve: -lnP ~ pressure^-0.24 to -0.26, from each piece's own 50 Pa reading."""
import csv,statistics as st
from math import log,exp,sqrt
true=lambda c:c/(1-4.30e-7*c); F={'2A':.000845,'2B':.000774}; Q=1
for r in csv.DictReader(open('fresh200.csv')):
    N=st.mean(true(.947*float(q)) for q in r['inlet_141_displayed'].split()); x=[true(float(q)) for q in r['outlet_142_displayed'].split()]; p=st.mean(x)/N; a=-log(F[r['piece']]); b=-log(p); Q*=p
    print(r['piece'],'inlet %.0f outlet %.0f +-%.1f%% through %.3f%% logs %.2f exponent in pressure %.3f'%(N,st.mean(x),100*st.stdev(x)/sqrt(len(x))/st.mean(x),100*p,b/log(10),log(b/a)/log(4)),'| old-fan curve gives %.2f-%.2f%%'%tuple(100*exp(-a*4**k) for k in(-.24,-.26)))
print('stack at 400 Pa %.2e, %.2f logs'%(Q,-log(Q)/log(10)))
