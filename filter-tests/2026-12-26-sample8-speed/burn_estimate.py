"""Rough dose for a two-layer burn from the outlet counts alone, until the layers are swept again.
Outlet / (P front x P back) = inlet. Each layer's -lnP is its own fresh value x QF kept at the dose it has received (single-layer sample 8 curve, loading.py);
back layer's dose = front's penetration x front's dose. Readings evenly spaced between the stated times."""
import csv,sys,io,contextlib,os
from math import exp,log
from pathlib import Path
H=Path(__file__).resolve().parent; T=H.parent/'2026-12-26-sample8-teda-p3'
ns={'__file__':str(T/'loading.py')}; os.chdir(T)
with contextlib.redirect_stdout(io.StringIO()): exec(open(T/'loading.py',encoding='utf8').read(),ns)
os.chdir(H); PTS=ns['PTS']; K=ns['K']                     # QF kept against mg/m2; ug/m3 per million/L
def kept(d):
    for a,b in zip(PTS,PTS[1:]):
        if d<=b[0]: return a[1]+(b[1]-a[1])*(d-a[0])/(b[0]-a[0])
    return PTS[-1][1]
def run(x,T0,LA,LB,v,da0=0.,db0=0.,scale=1.):               # scale: multiply the curve's doses (if the earlier speed was wrong)
    dt=T0/(len(x)-1); da,db=da0,db0; Cs=[]
    for i,o in enumerate(x):
        w=dt*(.5 if i in(0,len(x)-1) else 1); need=o*w*v*K*1e-9     # mg/m2 x stack penetration
        got=0; d0=da
        while got<need:
            pa=exp(-LA*kept(da/scale)); pb=exp(-LB*kept(db/scale)); step=min(1.,(need-got)/(pa*pb)); got+=step*pa*pb; da+=step; db+=step*pa
        Cs.append((da-d0)/w/v/K*1e3)
    return da,db,exp(-LA*kept(da/scale)),exp(-LB*kept(db/scale)),max(Cs)
if __name__=='__main__':
    r=next(csv.DictReader(open('burn1.csv'))); x=[float(q) for q in r['outlet_03_per_L'].split()]
    print(len(x),'readings, mean %.0f/L, about %.0f particles'%(sum(x)/len(x),sum(x)/30))
    for n,sc,LA in(('as the curve stands',1,7.04),('1A smoked by 21 mg/m2 first',1,7.04)):
        a=run(x,360.,LA if 'first' not in n else 7.04/kept(21),7.71,.103,21. if 'first' in n else 0.,0.,sc)
        print(f'{n}: front {a[0]:.0f}, back {a[1]:.0f} mg/m2; expect 1A {100*a[2]:.2f}% and 1B {100*a[3]:.3f}% through at 50 Pa, stack {a[2]*a[3]:.1e}; peak inlet {a[4]:.0f}M/L')
