"""Penetration at 0.3 um after the burn; inlet from counter 141's log x 0.947, interpolated."""
import csv
from datetime import datetime as T
from math import log
from pathlib import Path
H=Path(__file__).parent; p=lambda s:T.fromisoformat(s).timestamp()
log141=[(p(r[0]+' '+r[1]),float(r[5])) for r in list(csv.reader(open(H/'temtop_141_25dec.csv',encoding='utf8')))[1:]]
def inlet(t):
    if t>=log141[-1][0]: return .947*log141[-1][1]
    for (a,x),(b,y) in zip(log141,log141[1:]):
        if a<=t<=b: return .947*(x+(y-x)*(t-a)/(b-a))
FRESH={3:[.156,.16,.17],5:[2.04,2.6,2.2],10:[8.99,9.2,8.5]}   # three earlier fresh pieces, %
g={}
for r in csv.DictReader(open(H/'after.csv')): g.setdefault((r['piece'],int(r['volts'])),[]).append(float(r['n03'])/inlet(p(r['time'])))
for (w,v),x in g.items():
    P=sum(x)/len(x); k=[log(P)/log(f/100) for f in FRESH[v]]
    print(f'{w:5} {v:2} V  {100*P:.3f}%  QF kept against fresh pieces {100*min(k):.0f}-{100*max(k):.0f}%, mean {100*sum(k)/3:.0f}%')
