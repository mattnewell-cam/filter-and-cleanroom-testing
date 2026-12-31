"""How far the BFE99 speed exponent depends on which of its four bag fills are used (../2026-12-24-bfe99-resistance)."""
import numpy as np
F=[(18,6.2,'small bag'),(61.3,6.04,'small bag'),(79.9,7.84,'big bag'),(73.0,10.0,'big bag')]   # loose pressure, Pa per cm/s
n=.311; n0=.410   # log PF against pressure above and below 18 Pa (fit.py)
def w(q): P=np.log([a[0] for a in q]); v=P-np.log([a[1] for a in q]); return np.polyfit(v,P,1)[0]
for t,q in(('small bag only',F[:2]),('without the last',F[:3]),('all four',F)): x=w(q); print(f'{t}: pressure ~ speed^{x:.2f}; log PF ~ speed^-{n*x:.2f} above 18 Pa, ^-{n0*x:.2f} below')
print('same rise as TEDA, 1.24: %.2f, %.2f'%(n*1.24,n0*1.24)); print('TEDA curve scaled to 6.2 at 18 Pa gives at 61, 73, 80 Pa:',[round(6.2*(p/18)**(.24/1.24),1) for p in(61.3,73,79.9)])
