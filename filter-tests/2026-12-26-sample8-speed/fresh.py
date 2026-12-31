"""Sample 8, four fresh pieces one at a time at about 50 Pa. Outlet: counter 142 (1A from its log, the rest read out by the tester); inlet: 141's log x 0.947, undercount corrected."""
import csv,statistics as st
from math import log,exp,sqrt
s=lambda t:sum(int(x)*m for x,m in zip(t.split(':'),(3600,60,1)))
rd=lambda f:[(s(r[1]),float(r[5]),float(r[6]),float(r[2]),float(r[7])) for r in list(csv.reader(open(f,encoding='utf8')))[1:]]
I,O=rd('temtop_141.csv'),rd('temtop_142.csv'); true=lambda c:c/(1-4.30e-7*c); pr=[(s(r['time'][11:19]),float(r['pressure_pa'])) for r in csv.DictReader(open('pressure.csv')) if r['time'][:4]=='2026']
def inl(t,i=1):
    a,b=next(((a,b) for a,b in zip(I,I[1:]) if a[0]<=t<=b[0]),I[-2:]); return .947*(a[i]+(b[i]-a[i])*(t-a[0])/(b[0]-a[0]))
P={}
def show(n,a,b,x):
    p=[y for t,y in pr if a+20<=t<=b-10]; N=st.mean(true(inl(t)) for t in range(a,b,10)); m=st.mean(x); q=m/N; k=sum(x)/30
    dose=sum(inl(t,3)/.947 for t in range(a,b))*.103/1e3; P[n]=q
    print(f'{n}: {st.mean(p):.1f} Pa, inlet {N:.0f}/L real, outlet {m:.0f}/L (n={len(x)}, about {k:.0f} particles, sd/sqrt(n) {100*st.stdev(x)/sqrt(len(x))/m:.0f}%, counting {100/sqrt(k):.0f}%), through {100*q:.3f}%, PF {1/q:.0f}, -lnP {-log(q):.2f}; smoke taken in {dose:.1f} mg/m2')
A=[r for r in O if s('22:03:30')<=r[0]<=s('22:10:00')]; show('1A',s('22:03:48'),s('22:09:48'),[r[1] for r in A])
print('  1A by minute, % through:',[round(100*r[1]/true(inl(r[0])),3) for r in A],'| before this it had run since 21:57:15')
for r in csv.DictReader(open('fresh.csv')):
    x=[float(v) for v in r['outlet_03_per_L'].split()]; show(r['piece'],s(r['start']),s(r['end']),x)
    print('  142 log in the same window:',[(o[1]) for o in O if s(r['start'])<=o[0]<=s(r['end'])])
print('stack 1A x 1B %.2e, 2A x 2B %.2e'%(P['1A']*P['1B'],P['2A']*P['2B']))
# what the first pieces' sweeps on the old fan give at 50 Pa: ln(-lnP) linear in ln(pressure)
for n,a,b in(('00:18 piece',(25.9,-log(.00058)),(56.9,6.16)),('IPA piece',(25.9,-log(.00115)),(56.9,-log(.00406)))):
    L=exp(log(a[1])+(log(b[1])-log(a[1]))*log(50/a[0])/log(b[0]/a[0])); print(n,'at 50 Pa: -lnP %.2f, %.3f%%'%(L,100*exp(-L)))
