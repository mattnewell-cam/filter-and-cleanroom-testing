"""Every single-layer sweep at two or more speeds, 0.3 um, counts undercount-corrected on both sides, into sweeps.csv.
Pressure: measured for the 26 Dec speed test; otherwise the old fan's warm sweep of 24 Dec by voltage (../2026-12-24-baffle-pressure/steps.csv, baffle off), not measured in the run.
Speed: BFE99 pressure / 6.1 (measured 18-60 Pa); TEDA (pressure / 2.68)^(1/1.24) (measured 29-397 Pa)."""
import csv,math
from pathlib import Path
T=Path(__file__).resolve().parent.parent; true=lambda c:c/(1-4.30e-7*c); s=lambda t:sum(int(x)*y for x,y in zip(t.split(':'),(3600,60,1))); m=lambda x:sum(x)/len(x)
W={r['volts']:float(r['baffle_off_pa']) for r in csv.DictReader(open(T/'2026-12-24-baffle-pressure/steps.csv'))}
out=[]; add=lambda mat,piece,state,v,pa,P:out.append((mat,piece,state,v,pa,P))
def log(f,k): return [(s(r[1]),k*float(r[5])) for r in list(csv.reader(open(f,encoding='utf-8-sig')))[1:]]
def at(L,t):
    for a,b in zip(L,L[1:]):
        if a[0]<=t<=b[0]: return a[1]+(b[1]-a[1])*(t-a[0])/(b[0]-a[0])
    return L[-1][1]
# 23 Dec sweep (74 mm holder), averages per voltage; outlet already scaled to the inlet counter in summary.csv
for r in csv.DictReader(open(T/'2026-12-23-bfe99-25gsm/summary.csv')):
    st={'4':'fresh','5':'discharged'}.get(r['test'][0])
    if st: add('BFE99','23 Dec',st,r['volts'],W[r['volts']],true(float(r['c03_out']))/true(float(r['c03_in'])))
# three pieces, 60 mm holder: room air, incense, then discharged
D=T/'2026-12-24-bfe99-small-holder'; I=log(D/'inlet_temtop_142.csv',1)
def inl(t):
    for a,b in zip(I,I[1:]):
        if a[0]<=t<=b[0]: return min((a,b),key=lambda r:abs(r[0]-t))[1] if b[0]-a[0]>360 else a[1]+(b[1]-a[1])*(t-a[0])/(b[0]-a[0])
    return I[-1][1]
R=[r for r in csv.DictReader(open(D/'outlet_readings.csv')) if r['extra_baffle']=='0']
for ae,st in(('room','fresh, room air'),('incense','fresh'),('discharged','discharged')):
    for p in '123':
        for v in('3','5','10'):
            g=[r for r in R if (r['aerosol'],r['sample'],r['volts'])==(ae,p,v)]; add('BFE99','small holder '+p,st,v,W[v],m([true(.926*float(r['c03'])) for r in g])/m([true(inl(s(r['time']))) for r in g]))
# piece 4, before and after ten bursts (values printed by ../2026-12-24-bfe99-direct-incense/count_vs_pm25.py, 'count, calibrated')
B={'3':[.114,.166,.177,.263,.343,1.29,1.58,1.99,3.63,4.16,5.86],'5':[1.51,1.93,2.2,2.64,3.28,7.04,8.31,8.93,14.4,14.1,16.5],'10':[6.8,7.49,8.53,9.21,10.4,16.7,17.8,19.8,22.8,21.8,23.7]}
for v,x in B.items():
    for i,p in enumerate(x): add('BFE99','piece 4','fresh' if i==0 else f'burst {i:02d}',v,W[v],p/100)
# two-layer test: A and B, and the PTFE-between test's front and back
D=T/'2026-12-24-bfe99-two-layer'; L=log(D/'temtop_141_24dec.csv',.947)
for f,st in(('fresh.csv','fresh'),('after.csv','loaded')):
    g={}
    for r in csv.DictReader(open(D/f)): g.setdefault((r['piece'],r['volts']),[]).append(true(float(r['c03']))/true(at([x for x in L if f!='fresh.csv' or x[0]>s('18:18:00')],s(r['time']))))
    for (p,v),x in g.items(): add('BFE99','two-layer '+p,st,v,W[v],m(x))
D=T/'2026-12-25-bfe99-ptfe-between'; from datetime import datetime as DT
q=lambda x:DT.fromisoformat(x).timestamp(); L=[(q(r[0]+' '+r[1]),.947*float(r[5])) for r in list(csv.reader(open(D/'temtop_141_25dec.csv',encoding='utf-8-sig')))[1:]]; g={}
for r in csv.DictReader(open(D/'after.csv')): g.setdefault((r['piece'],r['volts']),[]).append(true(float(r['n03']))/true(at(L,q(r['time']))))
for (p,v),x in g.items(): add('BFE99','PTFE between, '+p,'loaded' if p=='front' else 'fresh',v,W[v],m(x))
# TEDA P3 (sample 8), old fan
D=T/'2026-12-26-sample8-teda-p3'; L=log(D/'temtop_141.csv',.947); g={}
for r in csv.DictReader(open(D/'readings.csv')): t=s(r['time']); g.setdefault(r['volts'],[]).append(true(float(r['n03']))/true(at(L,t) if t>=L[0][0] else L[0][1]))
for v,x in g.items(): add('TEDA','loading piece','fresh',v,W[v],m(x))
R=list(csv.DictReader(open(T/'2026-12-26-sample8-ipa/before.csv'))); N=m([true(float(r['n03_inlet_disp'])) for r in R if r['n03_inlet_disp']])
for v in('6','9','12'): add('TEDA','IPA piece','fresh',v,W[v],m([.947*float(r['n03_outlet_raw']) for r in R if r['volts']==v])/N)
# TEDA, new fan, pressure measured (../2026-12-26-sample8-speed: fresh.py, fresh200.py, after2.py, after2_50.py, after2b.py)
for p,st,a,b in(('2A','fresh',.0845,.644),('2B','fresh',.0774,.633),('2A','443 mg/m2',.962,3.01),('2B','443 mg/m2',.102,.724),('2A','1,428 mg/m2',2.327,4.920),('2B','1,428 mg/m2',.181,.977)):
    add('TEDA',p,st,'',50,a/100); add('TEDA',p,st,'',200,b/100)
with open('sweeps.csv','w',newline='',encoding='utf-8') as f:
    w=csv.writer(f); w.writerow('material,piece,state,volts,pressure_pa,speed_cm_s,through_pct,log_pf'.split(','))
    for mat,p,st,v,pa,P in out: w.writerow([mat,p,st,v,round(pa,2),round(pa/6.1 if mat=='BFE99' else (pa/2.68)**(1/1.24),2),'%.4g'%(100*P),round(-math.log10(P),3)])
print(len(out),'points')
