"""1 Jan 2027, 02:37-02:47: pieces 1, 2, 3 (the tester) a fourth time, then the control at 02:58; and the dose since 30 Dec. No pressure log: the control was at 99.8 Pa on the live page, 1 to 3 taken as 100, and 450 Pa over the stack in between assumed."""
import csv,sys
from datetime import datetime as D
from math import sqrt
sys.path.insert(0,'..'); from calc import sweep,kept,speed
n=lambda s:[float(x) for x in s.split()]
def rd(f): return {r['piece']:sweep(n(r['inlet_before']+' '+r['inlet_after']),n(r['outlet_03_per_L'])) for r in csv.DictReader(open(f))}
F,N=rd('fresh.csv'),rd('after_3.csv'); FP={'1':98.8,'2':98.6,'3':99.6,'control':99.9}; PAS={'1':100,'2':100,'3':100,'control':99.8}; KEPT={}
for k,r in N.items():
    q=100*kept(r['logs'],F[k]['logs'],PAS[k],FP[k]); e=q*sqrt((F[k]['error']/(F[k]['logs']*2.3026))**2+(r['error']/(r['logs']*2.3026))**2); KEPT[k]=(q,e)
    print(f"{k}: inlet {r['inlet']:,.0f}, outlet {r['outlet']:,.0f} real; {100*r['through']:.3f}% +-{100*r['error']:.0f}%, {r['logs']:.2f} logs, QF kept {q:.1f} +-{e:.1f}%; at 90 Pa {100*kept(r['logs'],F[k]['logs'],90,FP[k]):.0f}, at 110 Pa {100*kept(r['logs'],F[k]['logs'],110,FP[k]):.0f}")
print(f"piece 1 against the mean of 2 and 3: {200*KEPT['1'][0]/(KEPT['2'][0]+KEPT['3'][0]):.0f}%")
v=speed('teda',150); X=[(D.fromisoformat(r[0]+' '+r[1]),float(r[2])) for r in (l.split(',') for l in open('temtop_141_leg3.csv',encoding='utf-8').readlines()[1:])]
def dose(a,b):
    q=[x for x in X if a<=x[0]<=b]; I=sum((y[0]-x[0]).total_seconds()/3600*(x[1]+y[1])/2 for x,y in zip(q,q[1:])); h=(q[-1][0]-q[0][0]).total_seconds()/3600; return h,I/h,I*v*.036
for name,a,b in(('leg 3, 30 Dec 02:57 to 1 Jan 02:17',D(2026,12,30,2,57),D(2027,1,1,2,18)),('31 Dec 01:40-07:00',D(2026,12,31,1,40),D(2026,12,31,7)),('31 Dec 23:15 to 1 Jan 02:17',D(2026,12,31,23,15),D(2027,1,1,2,18))): print('%s: %.1f h, mean PM2.5 %.1f, %.0f mg/m2'%(name,*dose(a,b)))
# 31 Dec 23:16 onwards is salt from a nebuliser run in the room, not room air: what it added over the air just before is taken off the dose
S0,S1=D(2026,12,31,23,16),D(2027,1,1,2,18); BASE=sum(x[1] for x in X if D(2026,12,31,22,45)<=x[0]<S0)/sum(1 for x in X if D(2026,12,31,22,45)<=x[0]<S0)
h,pm,d=dose(S0,S1); SALT=(pm-BASE)*h*v*.036; ALL=dose(D(2026,12,30,2,57),D(2027,1,1,2,18)); LEG3=ALL[2]-SALT
print(f"nebuliser: {SALT:.0f} mg/m2 above {BASE:.1f} ug/m3; leg 3 without it {LEG3:.0f} mg/m2, mean PM2.5 {LEG3/ALL[0]/v/.036:.1f}; all three legs {131.1+576.9+LEG3:.0f}")
C=KEPT['control'][0]; REL={k:100*q/C for k,(q,_) in KEPT.items() if k!='control'}; print('QF kept relative to the control:',{k:f'{x:.1f}' for k,x in REL.items()})
