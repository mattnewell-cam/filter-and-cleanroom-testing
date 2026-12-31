"""Stack 2 part-way through its burn: layers alone at 200 Pa, QF kept against their own fresh 200 Pa readings, and the dose with 2A forced to its measured end point."""
import csv,sys,statistics as st
from math import exp,log
from after import kept,inv,K
true=lambda c:c/(1-4.30e-7*c); F={'2A':.00644,'2B':.00633}; R={}; f=sys.argv[1] if len(sys.argv)>1 else 'after2a.csv'
print('----')
for r in csv.DictReader(open(f)):
    N=st.mean(true(.947*float(q)) for q in r['inlet_141_displayed'].split()); x=[true(float(q)) for q in r['outlet_142_displayed'].split()]; p=st.mean(x)/N; R[r['piece']]=log(p)/log(F[r['piece']])
    print(f"{r['piece']}: inlet {N:.0f} outlet {st.mean(x):.0f}, {100*F[r['piece']]:.2f}% -> {100*p:.2f}%, logs {-log(F[r['piece']])/log(10):.2f} -> {-log(p)/log(10):.2f}, QF kept {100*R[r['piece']]:.0f}%; the curve gets there at {inv(R[r['piece']]):.0f} mg/m2")
kA=R['2A']; b=next(csv.DictReader(open('burn2.csv'))); x=[float(q) for q in b['outlet_03_per_L'].split()]; dt=162/(len(x)-1); O=dt*(sum(x)-(x[0]+x[-1])/2); DA=inv(kA); n=4000
for kB in ((R['2B'],) if '2B' in R else (.99,.93)):
    LA,LB=-log(F['2A']),-log(F['2B']); pa=[exp(-LA*kept(DA*(i+.5)/n)) for i in range(n)]; c=m=0
    for q in pa: c+=q; m+=q*exp(-LB*(1-(1-kB)*c/sum(pa)))
    D=O*.31*K*1e-9/(m/n); print(f'if 2B keeps {100*kB:.0f}%: dose on 2A {D:.0f} mg/m2; the curve keeps {100*kept(D):.0f}% there')
