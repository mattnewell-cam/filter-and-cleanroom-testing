"""How much do the long bursts change if the counter loses overlapping particles? Doses and QF kept for several corrections, and by outlet PM2.5. Not used in loading.py yet."""
import csv,io,contextlib,numpy as np
from math import log,exp
src=open('loading.py',encoding='utf8').read().replace('Path(__file__).parent','Path(".")').replace("H.parent/","Path('..')/")
b=io.StringIO()
with contextlib.redirect_stdout(b): exec(src)
rows=lambda n:list(csv.DictReader(open(f'burst{n}.csv')))
print('share of large particles at the outlet by displayed count (bursts 7-9), 0.5/0.3 and 1.0/0.3:')
Q=[(float(r['n03']),float(r['n05'])/float(r['n03']),float(r['n1'])/float(r['n03'])) for n in(7,8,9) for r in rows(n) if r['source']=='log']
for lo,hi in((3e5,6e5),(8e5,1e6),(1e6,1.2e6),(1.2e6,1.4e6),(1.4e6,1.7e6)):
    z=[q for q in Q if lo<=q[0]<hi]; print('  %.1f-%.1fM n=%d'%(lo/1e6,hi/1e6,len(z)),' %.2f %.4f'%tuple(np.mean(z,0)[1:]) if z else '')
print('largest counts displayed:',sorted((round(q[0]/1e6,3) for q in Q),reverse=True)[:8])
par=lambda t:(lambda m:brent(m,t)); 
def brent(m,t):
    n=m
    for _ in range(200):
        n2=m*exp(t*1e-6*n)
        if n2>1/(t*1e-6): return 1/(t*1e-6)
        if abs(n2-n)<1: break
        n=n2
    return n
M={'displayed':lambda m:m,'+20% ramp (in use)':true,'overlap A (.22)':par(.22),'overlap B (.27)':lambda m:m/(1-.27e-6*m),'overlap B (.35)':lambda m:m/(1-.35e-6*m)}
for lab,g in M.items():
    def P(f):
        p=[g(float(r['n03']))/g(inl(s(r['time']),1)) for r in csv.DictReader(open(f)) if r['volts']=='6']; return sum(p)/len(p)
    Mm=[b_ for a_,b_ in zip(L,L[1:]) if b_[1]<=5e5 and b_[0]<s('01:20:00') and abs(b_[1]/a_[1]-1)<.1]; K=sum(r[3] for r in Mm)/sum(g(.947*r[1]) for r in Mm)*1e6; print('K %.0f'%K,end=' ')
    pz=P('readings.csv'); prev=pz; T=0; out=[]
    for n in range(1,10):
        c=[(s(r['time']),g(float(r['n03']))) for r in rows(n)]; A=sum((y[0]-x[0])*(x[1]+y[1])/2 for x,y in zip(c,c[1:]))+c[0][1]*2.5
        p=P(f'after_{n}.csv'); pm=(p-prev)/log(p/prev) if abs(p/prev-1)>1e-3 else p; d=A/pm*1e3*v*K*1e-12; T+=d; out.append('%.0f(%.0f%%)'%(d,100*log(p)/log(pz))); prev=p
    print(f'{lab:20s} 1.33M->{g(1.33e6)/1e6:.2f}M  burst doses (QF kept):',' '.join(out),'total %.0f'%T)
# by PM2.5 at the outlet
pmA=[(x[0],x[3]) for x in L]; Bm=[(s(r[1]),float(r[2])) for r in list(csv.reader(open('../2026-12-26-counts-vs-pm25/temtop_142.csv',encoding='utf8')))[1:] if r[0]=='2026-12-26']
av=lambda S,a,b_:np.mean([y for t,y in S if s(a)<=t<=s(b_)])
pp={6:5.9/187,7:av(Bm,'02:47:50','03:03:50')/av(pmA,'02:47:17','03:03:59'),8:av(Bm,'13:14:50','13:39:59')/av(pmA,'13:14:50','13:39:59'),9:av(Bm,'14:35:00','14:43:59')/av(pmA,'14:35:00','14:43:59')}
for n in(7,8,9):
    r=[(s(x['time']),float(x['pm25'])) for x in rows(n) if x['pm25']]; A=sum((y[0]-x[0])*(x[1]+y[1])/2 for x,y in zip(r,r[1:])); a,c=pp[n-1],pp[n]; lm=(c-a)/log(c/a); print(f'burst {n} by PM2.5: outlet mean {A/(r[-1][0]-r[0][0]):.0f} ug/m3, PM through {100*a:.1f}->{100*c:.1f}%, dose {A/lm*v/1e3:.0f}')
