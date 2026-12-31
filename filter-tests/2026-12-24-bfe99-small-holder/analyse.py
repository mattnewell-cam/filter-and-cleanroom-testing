"""Penetration = outlet (141) x 142/141 side-by-side ratio / inlet (142), inlet interpolated in time.
Face velocity: blower curve against one layer (4.25 Pa per cm/s), 60 mm holder, 28.3 cm2; 74 mm for comparison."""
import csv,sys
sys.path.insert(0,'../2026-12-23-bfe99-25gsm')
import face_velocity as f
s=lambda t:sum(int(x)*y for x,y in zip(t.split(':'),(3600,60,1)))
I=[(s(r[1]),float(r[5]),float(r[6])) for r in list(csv.reader(open('inlet_temtop_142.csv',encoding='utf8')))[1:]]
def inlet(t,k):
    for a,b in zip(I,I[1:]):
        if a[0]<=t<=b[0] and b[0]-a[0]>360: return min((a,b),key=lambda r:abs(r[0]-t))[k]   # incense lit in the 12:24-12:30 gap
        if a[0]<=t<=b[0]: return a[k]+(b[k]-a[k])*(t-a[0])/(b[0]-a[0])
    return I[-1][k]
R=list(csv.DictReader(open('outlet_readings.csv')))
for ae in('room','incense','discharged'):
    P={}
    for sm in '123':
        for v,x in(('3','0'),('5','0'),('10','0'),('10','1')):
            g=[r for r in R if (r['aerosol'],r['sample'],r['volts'],r['extra_baffle'])==(ae,sm,v,x)]
            if not g: continue
            m=lambda k:sum(float(r[k]) for r in g)/len(g)
            n=[sum(inlet(s(r['time']),k) for r in g)/len(g) for k in(1,2)]
            p=.926*m('c03')/n[0]; p5=.914*m('c05')/n[1]
            if x=='0': P.setdefault(v,[]).append(p)
            print(f"{ae} sample {sm} {v} V baffle {x} n {len(g)} out {m('c03'):.0f} in {n[0]:.0f} pen {100*p:.3f}% PF {1/p:.0f} | 0.5um pen {100*p5:.2f}%")
    for v,p in P.items():
        a=sum(p)/3; print(ae,v,'V mean pen %.3f%% PF %.1f range %.3f-%.3f'%(100*a,1/a,100*min(p),100*max(p)))
for v in(3,5,10):
    for A in(28.3,43.0): f.A=A; q=f.solve(4.25,v); print(v,'V',A,'cm2 %.1f cm/s %.1f L/min'%(q*1000/A,q*60))
