"""Second pretests, 5 V: inlet from 141's log x 0.947."""
import csv
from math import log
from pathlib import Path
import pretest as q
g={}
for r in csv.DictReader(open(q.H/'pretest_2.csv')):
    t=q.s(r['time']); g.setdefault(r['piece'],[]).append((float(r['n03'])/q.inl(t,1),float(r['n05'])/q.inl(t,2)))
print()
for p,x in g.items():
    a,b=(sum(c)/len(x) for c in zip(*x))
    print(f'{p}: 0.3um {100*a:.2f}%  0.5um {100*b:.2f}%  -ln P {-log(a):.2f}', [round(100*i,2) for i,_ in x])
