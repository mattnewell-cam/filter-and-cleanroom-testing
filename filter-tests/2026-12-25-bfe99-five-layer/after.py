"""QF kept by each layer at 5 V, = ln P(after)/ln P(before). Inlet from 141's log x 0.947."""
import csv
from math import log
import pretest as q
T=lambda c5,c3,i:c3/(1-4.30e-7*c3) if i==1 else c5*2.718281828**(.306*c3/1e6)   # counter undercount, calibrated 26 Dec (../2026-12-26-undercount)
def pen(f,i):
    g={}
    for r in csv.DictReader(open(q.H/f)):
        t=q.s(r['time']); g.setdefault(r['piece'],[]).append(T(float(r['n05']),float(r['n03']),i)/T(q.inl(t,2),q.inl(t,1),i))
    return {k:sum(v)/len(v) for k,v in g.items()}
if __name__=='__main__':
    print()
    for i,d in ((1,'0.3'),(2,'0.5')):
        a=pen('pretest_2.csv',i)
        for f in ('after_1.csv','after_2.csv','after_3.csv'):
            b=pen(f,i); print(f,d,'um')
            for k in b: print(f'  {k}: {100*a[k]:.2f}% -> {100*b[k]:.2f}%  QF kept {100*log(b[k])/log(a[k]):.1f}%')
