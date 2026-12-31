"""Stack 2 after 443 mg/m2, layers alone at 50 Pa, the same speed as stack 1's sweeps."""
import csv,sys,io,contextlib,statistics as st
from math import log,exp,sqrt
sys.argv=['x']
with contextlib.redirect_stdout(io.StringIO()): from after import kept,need,F,x as X1,O as O1,K,R as R1
true=lambda c:c/(1-4.30e-7*c)
for r in csv.DictReader(open('after2a_50.csv')):
    N=st.mean(true(.947*float(q)) for q in r['inlet_141_displayed'].split()); x=[true(float(q)) for q in r['outlet_142_displayed'].split()]; p=st.mean(x)/N; f=F[r['piece']]; e=st.stdev(x)/sqrt(len(x))/st.mean(x)
    print(f"{r['piece']}: inlet {N:.0f} outlet {st.mean(x):.0f} +-{100*e:.0f}%, {100*f:.3f}% -> {100*p:.3f}%, logs {-log(f)/log(10):.2f} -> {-log(p)/log(10):.2f}, QF kept {100*log(p)/log(f):.1f}% +-{100*sqrt(e*e+.12**2)/-log(f):.1f}")
lm=lambda a,b:(b-a)/log(b/a)
print('doses if ln P rises in a straight line with dose: stack 1 %.0f, stack 2 %.0f mg/m2'%(need/lm(F['1A']*F['1B'],R1['1A'][0]*R1['1B'][0]),162/21*(sum(q:=[float(v) for v in next(csv.DictReader(open('burn2.csv')))['outlet_03_per_L'].split()])-(q[0]+q[-1])/2)*.31*K*1e-9/lm(.00644*.00633,.0301*.00724)))
