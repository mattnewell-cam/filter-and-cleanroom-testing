"""How much of piece 1's dose was leftover incense smoke, and what that alone should cost, from the earlier incense tests on sample 8."""
import io,contextlib,statistics as st
with contextlib.redirect_stdout(io.StringIO()): from after import run,t0,v
from math import exp,log
t=[(x[0]-t0).total_seconds()/3600 for x in run]; pm=[x[1] for x in run]; H=22.63
k=v*36/1000 # mg/m2 per ug/m3 per hour
tot=st.mean(pm)*H*k
for b in(2,3,4,5):
    s=st.mean(max(p-b,0) if h<8 else 0 for h,p in zip(t,pm))*H*k
    print(f'background {b} ug/m3: smoke {s:.0f} of {tot:.0f} mg/m2 ({100*s/tot:.0f}%)')
for lo,hi in((8,12),(12,20),(20,23)): print(f'median PM2.5 {lo}-{hi} h: {st.median(p for h,p in zip(t,pm) if lo<=h<hi):.1f}')
# QF kept = 1/(1+(D/d0)^m); m and d0 fitted to the first piece's table, then d0 refitted to each other test's single point
tab=[(122,.77),(327,.68),(577,.61),(780,.55),(1232,.47),(1660,.42)]
kept=lambda D,d0,m:1/(1+(D/d0)**m)
m,d0=min(((m/100,d) for m in range(30,120) for d in range(300,4000,10)),key=lambda p:sum((kept(D,p[1],p[0])-q)**2 for D,q in tab))
print(f'fit m {m}, d0 {d0}:',[f'{D}: {100*q:.0f} v {100*kept(D,d0,m):.0f}' for D,q in tab])
src={'first piece':d0}
for n,D,q in(('1A, 10 cm/s, 830',830,.66),('2A, 31 cm/s, 443',443,.69)): src[n]=D/((1/q-1)**(1/m))
for n,d in src.items(): print(f'{n}: QF lost at',{D:f'{100-100*kept(D,d,m):.0f}%' for D in(50,60,70,80,131)})
