"""Stack 2 after both parts of its burn: layers alone at 200 and 50 Pa, dose of part 2 with both ends measured, and the comparison with stack 1 at 50 Pa.
2A's second inlet at 200 Pa was read out as '683.36', taken as 683,360."""
import csv,sys,io,contextlib,statistics as st
from math import log,exp,sqrt
sys.argv=['x']
with contextlib.redirect_stdout(io.StringIO()): from after import kept,inv,need,F,K,R as R1
true=lambda c:c/(1-4.30e-7*c); F0={('2A','200'):.00644,('2B','200'):.00633,('2A','50'):F['2A'],('2B','50'):F['2B']}; P={}; Q={}
for r in csv.DictReader(open('after2b.csv')):
    k=(r['piece'],r['pressure_pa']); N=st.mean(true(.947*float(q)) for q in r['inlet_141_displayed'].split()); x=[true(float(q)) for q in r['outlet_142_displayed'].split()]; p=st.mean(x)/N; f=F0[k]; e=st.stdev(x)/sqrt(len(x))/st.mean(x); P[k]=p; Q[k]=log(p)/log(f)
    print(f"{k[0]} {k[1]:>3} Pa: inlet {N:.0f} outlet {st.mean(x):.0f} +-{100*e:.1f}%, {100*f:.3f}% -> {100*p:.3f}%, logs {-log(f)/log(10):.2f} -> {-log(p)/log(10):.2f}, QF kept {100*Q[k]:.1f}%")
lm=lambda a,b:(b-a)/log(b/a)
def need_(f,T): x=[true(float(q)) for q in next(csv.DictReader(open(f)))['outlet_03_per_L'].split()]; return T/(len(x)-1)*(sum(x)-(x[0]+x[-1])/2)*.31*K*1e-9
s0,s1,s2=.00644*.00633,.0301*.00724,P['2A','200']*P['2B','200']; d2=need_('burn2b.csv',114)/lm(s1,s2); tot=443+d2; lin1=need_('burn2.csv',162)/lm(s0,s1)
print(f'part 2 dose {d2:.0f}, total {tot:.0f} mg/m2 (straight-line method for part 1 too: {lin1+d2:.0f})')
q1=100*R1['1A'][1]; a,b=65.6,100*Q['2A','50']; sc=830/inv(q1/100)
print(f'stack 1 front curve (shape scaled) at {tot:.0f}: {100*kept(tot/sc):.0f}%; it would reach {b:.0f}% at {inv(b/100)*sc:.0f}')
i=lambda d,x0,x1,y0,y1:y0+(y1-y0)*log(d/x0)/log(x1/x0)
print(f"2A at stack 1's dose: {i(830,443,tot,a,b):.0f}% against 1A {q1:.0f}% (straight-line doses: {i(1100,lin1,lin1+d2,a,b):.0f}%)")
B=100*Q['2B','50']; print(f"2B at 830: {96.1+(B-96.1)*(830-443)/(tot-443):.0f}% (linear) against 1B {100*R1['1B'][1]:.0f}%; back loss / front loss: stack 1 {(1-R1['1B'][1])/(1-R1['1A'][1]):.2f}, stack 2 {(100-B)/(100-b):.2f}")
print('old sample 8 curve',[f'{100*kept(d):.0f}' for d in(443,830,tot)],'measured',['66','66','%.0f'%b])
