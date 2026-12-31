"""Sample 8: QF kept at 6 V against smoke dose (mg/m2 of PM2.5), one row per burst, next to BFE99 at 5 V. Add burstN.csv + after_N.csv.
Dose as in ../2026-12-24-bfe99-direct-incense/exposure.py: outlet count / penetration x speed, ln(P) linear in dose within a burst."""
import csv
from math import log,sqrt
from pathlib import Path
H=Path(__file__).parent; s=lambda t:sum(int(x)*m for x,m in zip(t.split(':'),(3600,60,1)))
L=[[s(r[1]),float(r[5]),float(r[6]),float(r[2])] for r in list(csv.reader(open(H/'temtop_141.csv',encoding='utf8')))[1:]]
def inl(t,i):
    if t<=L[0][0]: return .947*L[0][i]
    a,b=next(((a,b) for a,b in zip(L,L[1:]) if a[0]<=t<=b[0]),L[-2:])       # after the last minute: carry its trend on
    return .947*(a[i]+(b[i]-a[i])*(t-a[0])/(b[0]-a[0]))
true=lambda c:c/(1-4.30e-7*c)                         # counter loses overlapping particles: calibrated 26 Dec up to 1.85M/L displayed (../2026-12-26-undercount)
tr=lambda c5,c3,i:true(c3) if i==1 else c5*2.718281828**(.306*c3/1e6)   # 0.5 um from the same test
def pen(f,col,i):                                      # same correction as the BFE99 curve's
    p=[tr(float(r[col]),float(r['n03']),i)/tr(inl(t,i),inl(t,1),i) for r in csv.DictReader(open(H/f)) if r['volts']=='6' for t in(s(r['time']),)]; m=sum(p)/len(p)
    return m,sqrt(sum((q-m)**2 for q in p)/(len(p)-1)/len(p))
K=(lambda M:sum(r[3] for r in M)/sum(true(.947*r[1]) for r in M)*1e6)([b for a,b in zip(L,L[1:]) if b[1]<=5e5 and b[0]<s('01:20:00') and abs(b[1]/a[1]-1)<.1])   # room PM2.5 per million/L, settled minutes, outlet counter's scale
v=.060                                                 # m/s at 6 V: 26 Pa (old fan, warm sweep of 24 Dec) and the resistance measured at 29 Pa (../2026-12-26-sample8-resistance); was .035 assumed
# BFE99 sample 4 at 5 V, inlet from counts at or below 500,000/L (count_vs_pm25.py), same pressure basis
B=[(float(r['dose_with_sweeps_mg_per_m2']),float(r['qf_kept_5V'])) for r in csv.DictReader(open(H.parent/'2026-12-24-bfe99-direct-incense'/'curve_counts.csv'))]
def bfe(d):
    for a,b in zip(B,B[1:]):
        if a[0]<=d<=b[0]: return a[1]+(b[1]-a[1])*(d-a[0])/(b[0]-a[0])
def need(q): return next(a[0]+(b[0]-a[0])*(a[1]-q)/(a[1]-b[1]) for a,b in zip(B,B[1:]) if a[1]>=q>=b[1])   # only called while BFE99 has fallen that far
def room(x,y):                                         # mg/m2 of room smoke taken in while measuring (the tester, 26 Dec): 141's PM2.5 x speed, fan on from burst end to sweep end
    pm=lambda t:next(a[3]+(b[3]-a[3])*(t-a[0])/(b[0]-a[0]) for a,b in zip(L,L[1:]) if a[0]<=t<=b[0]) if L[0][0]<=t<=L[-1][0] else (L[0] if t<L[0][0] else L[-1])[3]
    return sum(pm(t) for t in range(x,y))*v/1e3
p0,e0=pen('readings.csv','n03',1); h0,_=pen('readings.csv','n05',2); PTS=[(0,1)]
print(f'PM2.5 {K:.0f} ug/m3 per million/L'); print(f'before {100*p0:.3f}% (0.5 um {100*h0:.3f}%)'); prev=p0; D=0; n=1
while (H/f'burst{n}.csv').exists():
    c=[(s(r['time']),true(float(r['n03']))) for r in csv.DictReader(open(H/f'burst{n}.csv'))]
    A=sum((b[0]-a[0])*(a[1]+b[1])/2 for a,b in zip(c,c[1:]))+c[0][1]*5/2      # 5 s rise before the first photo
    p,e=pen(f'after_{n}.csv','n03',1); h,_=pen(f'after_{n}.csv','n05',2); pm=(p-prev)/log(p/prev); d=A/pm*1e3*v*K*1e-12; w=room(c[-1][0],max(s(r['time']) for r in csv.DictReader(open(H/f'after_{n}.csv')))); D+=d+w
    q=log(p)/log(p0)
    print(f'burst {n}: {c[-1][0]-c[0][0]} s, peak inlet about {max(x[1] for x in c)/p/1e6:.0f}M/L; dose {d:.0f} + {w:.0f} while measuring, total {D:.0f} mg/m2')
    print(f'  P {100*p:.3f}% +-{100*e:.3f} PF {1/p:.0f}, QF kept {100*q:.0f}% (0.5 um: {100*h:.3f}%, {100*log(h)/log(h0):.0f}%); QF {-log(p)/25.9*1000:.0f} from {-log(p0)/25.9*1000:.0f} /kPa')
    print(('  BFE99 was not loaded this far; ' if D>B[-1][0] else f'  BFE99 at this dose keeps {100*bfe(D):.0f}%; ')+(f'it needed {need(q):.0f} mg/m2 to fall to {100*q:.0f}%' if q>=B[-1][1] else f'it had only fallen to {100*B[-1][1]:.0f}% by {B[-1][0]:.0f} mg/m2'))
    PTS.append((D,q)); prev=p; n+=1
