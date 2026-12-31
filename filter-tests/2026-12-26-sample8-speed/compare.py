"""(1) How far could stack 1's dose be off? (2) How much 0.3 um smoke reached each back layer? (3) Would spreading the smoke deeper into one layer explain more front damage at 31 cm/s?"""
import io,contextlib
from math import log,exp
with contextlib.redirect_stdout(io.StringIO()):
    from after2b import Q,P,tot,kept,inv,need,F,R1
a50,b50=65.6,100*Q['2A','50']; front2=lambda d:a50+(b50-a50)*log(d/443)/log(tot/443)
Pend=R1['1A'][0]*R1['1B'][0]; print('stack 1 dose floor (penetration at its final value throughout): %.0f'%(need/Pend))
for d in(580,700,830,1100): print(f'  if stack 1 dose was {d}: 1A 66%, 2A there {front2(d):.0f}%')
# 0.3 um reaching the back layer, front at the burn speed, layers follow the curve's shape between measured ends
def through(L,k0,k1,D,n=4000):
    d0,d1=inv(k0) if k0<1 else 0,inv(k1); return D*sum(exp(-L*kept(d0+(d1-d0)*(i+.5)/n)) for i in range(n))/n
s1=through(-log(F['1A']),1,R1['1A'][1],830); p1=through(5.045,1,.694,443); p2=through(5.045,.694,Q['2A','200'],tot-443)
at830=p1+through(5.045,.694,.694+(Q['2A','200']-.694)*log(830/443)/log(tot/443),830-443)
print(f'0.3 um count reaching the back layer, as mg/m2: stack 1 {s1:.1f}; stack 2 {p1:.0f} at 443, {at830:.0f} at 830, {p1+p2:.0f} at {tot:.0f}')
B2=100*Q['2B','50']; print(f'back layer QF lost: stack 1 {100-100*R1["1B"][1]:.1f}; stack 2 3.9 at 443, {100-(96.1+(B2-96.1)*(830-443)/(tot-443)):.1f} at 830, {100-B2:.1f} at {tot:.0f}')
# one layer as 40 slices; each slice's QF kept = 1/(1+(local dose/d0)^m); smoke caught slice by slice at the burn speed; result judged at 50 Pa
def layer(L,D,d0,m,N=40,steps=400):
    q=[0.]*N
    for _ in range(steps):
        c=D/steps
        for i in range(N):
            k=1/(1+(q[i]/d0)**m); e=1-exp(-L/N*k); q[i]+=c*e; c-=c*e
    return sum(1/(1+(x/d0)**m) for x in q)/N
for m in(.5,.75,1.):
    lo,hi=1e-3,1e5
    for _ in range(40):
        mid=(lo*hi)**.5
        if layer(7.04,830,mid,m)<.66: lo=mid
        else: hi=mid
    print(f'slice model, m={m}: fitted to 1A (66% at 830); at 31 cm/s it gives',[f'{100*layer(5.045,d,mid,m):.0f}%' for d in(443,830,tot)],'measured 66, 59, 53')
