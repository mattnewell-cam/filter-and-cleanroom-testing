"""Sample 8 (TEDA TDKHP3): penetration at 0.3 and 0.5 um. Inlet = 141's log x 0.947 (counter match, 24 Dec side-by-side)."""
import csv
from math import log,sqrt
from pathlib import Path
H=Path(__file__).parent; s=lambda t:sum(int(x)*m for x,m in zip(t.split(':'),(3600,60,1)))
L=[(s(r[1]),float(r[5]),float(r[6])) for r in list(csv.reader(open(H/'temtop_141.csv',encoding='utf8')))[1:]]
def inl(t,i):
    if t<=L[0][0]: return .947*L[0][i]
    for a,b in zip(L,L[1:]):
        if a[0]<=t<=b[0]: return .947*(a[i]+(b[i]-a[i])*(t-a[0])/(b[0]-a[0]))
g={}
for r in csv.DictReader(open(H/'readings.csv')):
    t=s(r['time']); g.setdefault(int(r['volts']),[]).append((float(r['n03']),float(r['n05']),inl(t,1),inl(t,2)))
for v,x in g.items():
    n=len(x)
    for i,name in ((0,'0.3'),(1,'0.5')):
        P=[a[i]/a[i+2] for a in x]; p=sum(P)/n; sd=sqrt(sum((q-p)**2 for q in P)/(n-1)); se=sd/sqrt(n)
        cnt=sum(a[i] for a in x)*0.033   # particles seen: 33 mL per reading
        print(f'{v:>2} V {name} um  n={n} mean {sum(a[i] for a in x)/n:7.1f}/L  inlet {sum(a[i+2] for a in x)/n:8.0f}  P {100*p:.3f}% +-{100*se:.3f}  PF {1/p:6.0f}  -lnP {-log(p):.2f}  ~{cnt:.0f} particles')
