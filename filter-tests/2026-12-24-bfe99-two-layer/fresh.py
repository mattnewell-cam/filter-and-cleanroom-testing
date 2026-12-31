"""Fresh pieces A and B, 0.3 um. Inlet: counter 141's own 1 min log (USB), scaled to counter 142 by the side-by-side ratio."""
import csv
s=lambda t:sum(int(x)*y for x,y in zip(t.split(':'),(3600,60,1)))
L=[(s(r[1]),float(r[5])) for r in list(csv.reader(open('temtop_141_24dec.csv',encoding='utf-8-sig')))[1:] if s(r[1])>s('18:18:00')]
def inlet(t):
    for a,b in zip(L,L[1:]):
        if a[0]<=t<=b[0]: return a[1]+(b[1]-a[1])*(t-a[0])/(b[0]-a[0])
    return L[-1][1]
R=list(csv.DictReader(open('fresh.csv')))
for k in(.947,.926,.898):
    P={(p,v):(lambda g:sum(g)/len(g))([float(r['c03'])/(k*inlet(s(r['time']))) for r in R if r['piece']==p and r['volts']==v]) for p in'AB' for v in('3','5','10')}
    print('142/141 =',k,{a+b:'%.3g%%'%(100*x) for (a,b),x in P.items()},'A x B',{v:'%.2g%%'%(100*P['A',v]*P['B',v]) for v in('3','5','10')})
