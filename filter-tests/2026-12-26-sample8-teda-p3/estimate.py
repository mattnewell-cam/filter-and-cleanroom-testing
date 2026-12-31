"""Speed and QF for sample 8 from ASSUMED pressure and resistance (see README). Replace DP and R once measured."""
from math import log
DP={6:25.9,9:56.9,12:95.5}      # Pa. ASSUMED: old fan (GDSTIME 7530), warm sweep of 24 Dec, filter then in holder not recorded
COLD={6:21.1,9:51.5,12:94.0}    # Pa, same sweep before the fan warmed up
P={6:.000657,9:.00211,12:.00429}  # measured, analyse.py
R25=6.1; R=R25*30/25            # Pa per cm/s. ASSUMED: resistance in proportion to g/m2
# BFE99, incense, mean of three pieces (2026-12-24-bfe99-small-holder), same fan and same pressure sweep
B=[(17.64/R25,-log(.0225)),(69.07/R25,-log(.0833))]
k=log(B[1][1]/B[0][1])/log(B[1][0]/B[0][0])
def bfe(v): return B[0][1]*(v/B[0][0])**k/(R25*v/1000)
print(f'R {R:.1f}; BFE99 -lnP ~ v^{k:.2f} between {B[0][0]:.1f} and {B[1][0]:.1f} cm/s')
for V in DP:
    q=-log(P[V])/DP[V]*1000; v=DP[V]/R
    print(f'{V:>2} V {DP[V]:.0f} Pa {v:.1f} cm/s QF {q:.0f} (cold fan {-log(P[V])/COLD[V]*1000:.0f}) /kPa; BFE99 same speed {bfe(v):.0f}, ratio {q/bfe(v):.2f}',
          '| ratio if R is 8.6: %.2f'%(q/bfe(DP[V]/8.6)))
