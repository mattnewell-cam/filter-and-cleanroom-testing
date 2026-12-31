"""Second part of stack 2's burn, 200 Pa per layer: rough dose until the layers are swept again. Carries on from 443 mg/m2 with the curve's doses scaled so 2A was at 69.4% there."""
import csv
from burn_estimate import run
r=next(csv.DictReader(open('burn2b.csv'))); x=[float(q)/(1-4.3e-7*float(q)) for q in r['outlet_03_per_L'].split()]; T=114.; sc=443/291
print(len(x),'readings, mean %.0f/L, one per %.1f s'%(sum(x)/len(x),T/(len(x)-1)))
for nm,s in(('same scale as part 1',sc),('curve flatter by 30%',sc*1.3)):
    a=run(x,T,5.045,5.062,.31,443. if s==sc else 443*1.3,14*s,s); d0=443. if s==sc else 443*1.3
    print(f'{nm}: {a[0]-d0:.0f} more on 2A; expect 2A {100*a[2]:.1f}% and 2B {100*a[3]:.2f}% at 200 Pa (2B by count only); peak inlet {a[4]:.0f}M/L')
