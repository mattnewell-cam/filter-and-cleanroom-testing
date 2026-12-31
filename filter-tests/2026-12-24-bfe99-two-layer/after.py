"""A and B alone, fresh and after the burn, 0.3 um. Inlet: counter 141's log x 0.947. QF kept = ln(P after)/ln(P fresh)."""
import csv,math
s=lambda t:sum(int(x)*y for x,y in zip(t.split(':'),(3600,60,1)))
L=[(s(r[1]),float(r[5])) for r in list(csv.reader(open('temtop_141_24dec.csv',encoding='utf-8-sig')))[1:]]
def inlet(t):
    for a,b in zip(L,L[1:]):
        if a[0]<=t<=b[0]: return a[1]+(b[1]-a[1])*(t-a[0])/(b[0]-a[0])
    return L[-1][1]
def P(f):
    R=list(csv.DictReader(open(f))); o={}
    for r in R: o.setdefault((r['piece'],r['volts']),[]).append(float(r['c03'])/inlet(s(r['time']))/.947)
    return {k:sum(g)/len(g) for k,g in o.items()}
F,N=P('fresh.csv'),P('after.csv')
for p in'AB':
    for v in('3','5','10'): print(p,v,'V  fresh %.3g%%  after %.3g%%  x%.1f  QF kept %.0f%%'%(100*F[p,v],100*N[p,v],N[p,v]/F[p,v],100*math.log(N[p,v])/math.log(F[p,v])))
for v in('3','5','10'): print('A x B',v,'V  %.3g%%'%(100*N['A',v]*N['B',v]))
