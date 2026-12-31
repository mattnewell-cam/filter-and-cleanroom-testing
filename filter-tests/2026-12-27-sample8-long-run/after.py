"""After the 22.6 h run: dose, equivalent hours at PAPR speeds, and QF kept by each piece at 100 Pa."""
import csv,statistics as st
from datetime import datetime as D
from math import log,sqrt
true=lambda c:c/(1-4.30e-7*c); s=lambda t:sum(float(x)*m for x,m in zip(t.split(':'),(3600,60,1)))
STACK=450; LAYERS=3; v=(STACK/LAYERS/2.68)**(1/1.24); AREA=43e-4
t0,t1=D(2026,12,27,3,42),D(2026,12,28,2,20)
raw=[l.split(',') for l in open('temtop_141.csv',encoding='utf-8')][1:]
log141=[(D.fromisoformat(r[0]+' '+r[1]),float(r[2]),float(r[5])) for r in raw]
run=[x for x in log141 if t0<=x[0]<=t1]
cum=0;marks=[]
for a,b in zip(run,run[1:]):
    h=(b[0]-a[0]).total_seconds()/3600; cum+=h*(a[1]+b[1])/2; marks.append(((b[0]-t0).total_seconds()/3600,cum))
H=(t1-t0).total_seconds()/3600; mean=cum/marks[-1][0]
print(f"{len(run)} min logged of {H*60:.0f}; largest gap {max((b[0]-a[0]).total_seconds() for a,b in zip(run,run[1:])):.0f} s")
dose=mean*H*v*36/1000
print(f"{H:.1f} h at {v:.1f} cm/s; mean PM2.5 {mean:.2f} ug/m3, median {st.median(x[1] for x in run):.1f}, mean count {st.mean(x[2] for x in run):.0f}/L; dose {dose:.0f} mg/m2 = {dose*1000*AREA:.0f} ug on 43 cm2")
for h in(2,4,6,8): print(f"  first {h} h: {100*next(c for t,c in marks if t>=h)/cum:.0f}% of dose")
print("hours for the same dose, same air:",[f"{u} cm/s {H*v/u:.0f}" for u in(1,1.1,1.5,2)]," at 10 ug/m3:",[f"{u} cm/s {dose/(10*u*.036):.0f}" for u in(1,1.1,1.5,2)])
o=[l.split(',') for l in open('temtop_142.csv',encoding='utf-8')][1:]
o=[float(r[5]) for r in o if D(2026,12,27,3,42,30)<=D.fromisoformat(r[0]+' '+r[1])<=t1]
print(f"outlet of stack: {len(o)} min logged, nonzero {sum(x>0 for x in o)}")
def load(f,pf):
    pr=[(s(r['time'][11:19]),float(r['pressure_pa'])) for r in csv.DictReader(open(pf))]; out={}
    for r in csv.DictReader(open(f)):
        N=st.mean(true(.947*float(r[k])) for k in('inlet_before','inlet_after')); x=[float(q) for q in r['outlet_03_per_L'].split()]; y=[true(q) for q in x]; m=st.mean(y)
        e=max(st.stdev(y)/sqrt(len(y))/m,1/sqrt(sum(x)/30))
        out[r['piece']]=(st.mean(q for t,q in pr if s(r['start'])+5<=t<=s(r['end'])-10),N,m,e,log(N/m))
    return out
f,a=load('fresh.csv','pressure_fresh.csv'),load('after.csv','pressure_after.csv')
for k in('1','2','3','control'):
    F,A=f[k],a[k]; q=A[4]/F[4]*(A[0]/F[0])**.245
    print(f"{k}: {A[0]:.1f} Pa, inlet {A[1]:.0f}, outlet {A[2]:.0f} +-{100*A[3]:.0f}%; through {100*F[2]/F[1]:.3f} -> {100*A[2]/A[1]:.3f}%, logs {F[4]/log(10):.2f} -> {A[4]/log(10):.2f}, QF {1000*F[4]/F[0]:.0f} -> {1000*A[4]/A[0]:.0f}, kept {100*q:.0f}% +-{100*q*sqrt((F[3]/F[4])**2+(A[3]/A[4])**2):.0f}")
