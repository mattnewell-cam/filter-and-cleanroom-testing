"""5 V pretests: penetration at 0.3 and 0.5 um against 141's log x 0.947; compares with a leak and with faster air."""
import csv
from math import log,exp
from pathlib import Path
H=Path(__file__).parent; s=lambda t:sum(int(x)*m for x,m in zip(t.split(':'),(3600,60,1)))
L=[(s(r[1]),float(r[5]),float(r[6])) for r in list(csv.reader(open(H/'temtop_141.csv',encoding='utf8')))[1:]]
def inl(t,i):
    if t<=L[0][0]: return .947*L[0][i]
    if t>=L[-1][0]: return .947*L[-1][i]
    for a,b in zip(L,L[1:]):
        if a[0]<=t<=b[0]: return .947*(a[i]+(b[i]-a[i])*(t-a[0])/(b[0]-a[0]))
g={}
for r in csv.DictReader(open(H/'pretest.csv')):
    t=s(r['time']); g.setdefault(r['piece'],[]).append((float(r['n03'])/inl(t,1),float(r['n05'])/inl(t,2)))
A=(2.034,1.12); B=(8.556,5.0)   # 24-25 Dec back layer: 5 V and 10 V, % at 0.3 and 0.5 um
for k,x in g.items():
    p,q=(100*sum(c)/len(x) for c in zip(*x))
    f=log(p/A[0])/log(B[0]/A[0])
    print(k,f'0.3um {p:.2f}%  0.5um {q:.2f}%  | 0.5um expected: faster air {A[1]*exp(f*log(B[1]/A[1])):.2f}%, leak {A[1]+p-A[0]:.2f}%', [round(100*a,2) for a,_ in x])
