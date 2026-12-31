"""Rough dose for the 200 Pa-per-layer burn (31 cm/s) from the outlet alone, until 2A and 2B are swept again. Method as burn_estimate.py; layers' starting -lnP measured at 200 Pa."""
import csv
from math import exp
from burn_estimate import run
r=next(csv.DictReader(open('burn2.csv'))); x=[float(q) for q in r['outlet_03_per_L'].split()]; T=162.
print(len(x),'readings, mean %.0f/L, one per %.1f s'%(sum(x)/len(x),T/(len(x)-1)))
for n,sc in(('curve as it stands',1),('curve doses x1.6',1.6)):
    a=run(x,T,5.045,5.062,.31,scale=sc); print(f'{n}: front {a[0]:.0f}, back {a[1]:.0f} mg/m2 by count; expect 2A {100*a[2]:.1f}% and 2B {100*a[3]:.2f}% at 200 Pa; peak inlet {a[4]:.0f}M/L')
