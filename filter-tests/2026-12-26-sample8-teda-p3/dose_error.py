"""How far can burst 1's dose be from the tabled value? Vary one input at a time."""
import io,contextlib
from math import log
with contextlib.redirect_stdout(io.StringIO()): exec(open('loading.py',encoding='utf8').read())
c=[(s(r['time']),float(r['n03'])) for r in csv.DictReader(open('burst1.csv'))]
A=sum((b[0]-a[0])*(a[1]+b[1])/2 for a,b in zip(c,c[1:]))+c[0][1]*5/2
p1,_=pen('after_1.csv','n03',1); T=c[-2][0]-c[0][0]+5
f=lambda N,v=.035:N*1e3*v*K*1e-12          # N: inlet count x seconds, per L
pm=(p1-p0)/log(p1/p0); base=f(A/pm); peak=max(x[1] for x in c)
flat=f(peak/p1*T)
print(f'outlet integral {A:.3g}; ln P linear in dose {base:.0f}; inlet flat at its final {peak/p1/1e6:.0f}M/L {flat:.0f} (all mg/m2)')
print(f'P linear in dose {f(A/((p0+p1)/2)):.1f}; limits: P at final value all burst {f(A/p1):.1f}, at starting value all burst {f(A/p0):.1f}')
for n,dp,R in(('cold fan',21.1,7.3),('R 8.6',25.9,8.6),('both',21.1,8.6)): print(n,'%.1f cm/s: ln-linear %.1f, flat inlet %.1f'%(dp/R,base*dp/R/3.5,flat*dp/R/3.5))
for x in(p0-2*e0,p0+2*e0): print('before-reading +-2 se: %.1f'%f(A/((p1-x)/log(p1/x))),end='; ')
print('| BFE99 kept at 40, 55, 70: ',[round(100*bfe(d)) for d in(40,55,70)])
