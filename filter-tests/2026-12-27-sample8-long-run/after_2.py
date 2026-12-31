"""30 Dec: pieces 1, 2, 3 alone at 100 Pa again, against fresh (27 Dec) and after the first 22.6 h (28 Dec)."""
import io,contextlib
from math import log,sqrt
with contextlib.redirect_stdout(io.StringIO()): from after import load,f,a
b=load('after_2.csv','pressure_after_2.csv')
def kept(A,F): q=A[4]/F[4]*(A[0]/F[0])**.245; return 100*q,100*q*sqrt((F[3]/F[4])**2+(A[3]/A[4])**2)
for k in('1','2','3','control'):
    F,A,B=f[k],a[k],b[k]
    print(f"{k}: {B[0]:.1f} Pa, inlet {B[1]:.0f}, outlet {B[2]:.0f} +-{100*B[3]:.0f}%; through {100*F[2]/F[1]:.3f} -> {100*A[2]/A[1]:.3f} -> {100*B[2]/B[1]:.3f}%, logs {F[4]/log(10):.2f} -> {A[4]/log(10):.2f} -> {B[4]/log(10):.2f}")
    print('   QF kept, 28 Dec %.1f +-%.1f; 30 Dec %.1f +-%.1f; 30 against 28 Dec %.1f +-%.1f'%(*kept(A,F),*kept(B,F),*kept(B,A)))
# dose of the second leg, 28 Dec 03:08 to 30 Dec 02:07, taking 450 Pa over the stack throughout as in the first
from datetime import datetime as D
from after import v,AREA
import statistics as st
raw=[l.split(',') for l in open('temtop_141_leg2.csv',encoding='utf-8')][1:]; L=[(D.fromisoformat(r[0]+' '+r[1]),float(r[2]),float(r[5]),float(r[9]),float(r[11])) for r in raw]; t0,t1=D(2026,12,28,3,8),D(2026,12,30,2,7); L=[x for x in L if t0<=x[0]<=t1]
def integ(lo,hi): return sum((b[0]-a[0]).total_seconds()/3600*(a[1]+b[1])/2 for a,b in zip(L,L[1:]) if lo<=a[0]<hi)
H=(t1-t0).total_seconds()/3600; k=v*36/1000; I=integ(t0,t1); sp=(D(2026,12,29,18,40),D(2026,12,29,23,0)); S=integ(*sp)
print(f"leg 2: {len(L)} min logged of {H*60:.0f}, largest gap {max((b[0]-a[0]).total_seconds() for a,b in zip(L,L[1:])):.0f} s; {H:.1f} h, mean PM2.5 {I/H:.1f}, median {st.median(x[1] for x in L):.1f} ug/m3, T {st.mean(x[3] for x in L):.1f} C, RH {st.mean(x[4] for x in L):.0f}%")
print(f"dose {I*k:.0f} mg/m2 = {I*k*1000*AREA:.0f} ug on 43 cm2; {S*k:.0f} ({100*S/I:.0f}%) of it 18:40-23:00 on 29 Dec; total with leg 1 {131+I*k:.0f} mg/m2, {22.6+H:.1f} h; without the spike and leg 1's first 8 h smoke: {(I-S)*k:.0f} in this leg")
D1=131.1; T=D1+I*k
print('hours at PAPR speed for the total, same air: 1 cm/s %.0f, 2 cm/s %.0f; at 10 ug/m3: %.0f, %.0f'%((22.63+H)*v,(22.63+H)*v/2,T/.36,T/.72))
# against the control swept the same night, which cancels anything that moved every sweep alike
Q={k:(kept(a[k],f[k])[0],kept(b[k],f[k])[0]) for k in b}; C=Q['control']
REL={k:(100*x/C[0],100*y/C[1]) for k,(x,y) in Q.items() if k!='control'}; print('QF kept relative to the control:',{k:'%.0f then %.0f'%p for k,p in REL.items()})
DOSES=(D1,T)
