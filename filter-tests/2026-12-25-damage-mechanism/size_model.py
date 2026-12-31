"""Which property of the smoke sets electret damage? Damage per particle taken as d^m: 0 count, 1 diameter, 2 area, 3 volume.
Smoke: lognormal by count. Penetration by size: -ln P = f*[E(d)+D(d)]; E+D is pinned to each layer's measured 0.3 and 0.5 um
channel penetrations; below 0.3 um it is extrapolated (E ~ d^p) plus a diffusion term. f = QF kept.
Layer 1's dose is set from its measured loss, then deeper layers are predicted."""
import numpy as np, itertools
from scipy.optimize import curve_fit,brentq
D=np.array([0,35,95,149,225,451,542,667,1072,1193,1471.]); P=np.array([2.0,2.4,2.7,3.3,4.0,7.9,9.6,10.1,18.0,15.2,17.5])/100
K=np.log(P)/np.log(P[0]); g=lambda x,c,s:c+(1-c)*np.exp(-x/s); C,_=curve_fit(g,D,K,(.4,500)); F=lambda x:g(x,*C)
d=np.logspace(np.log10(.01),np.log10(2),160)               # um
Cc=lambda x:1+.066/x*(2.34+1.05*np.exp(-.39*x/.066))        # mean free path 0.066 um
Df=(Cc(d)/d)**(2/3); Df/=np.interp(.1,d,Df)
def layer(p3,p,k):                                          # k = diffusion share of capture at 0.38 um (0.3 channel)
    L=-np.log(p3); i=np.interp(.38,d,Df); return L*((1-k)*(d/.38)**p+k*Df/i)
SETS={'five, 9 min':([3.70,2.97,3.10,4.48,2.45],[68.4,91.2,98.6,99.9,102.9]),'five, 27 min':([3.70,2.97,3.10,4.48,2.45],[41.5,76.3,95.7,101.5,105.7]),'two layers':([2.6,2.2],[58.6,81.8])}
def run(P0,k1,m,cmd,gsd,p,k,n=300):
    w=np.exp(-.5*(np.log(d/cmd)/np.log(gsd))**2)*d**m; w/=w.sum()
    L=[layer(x/100,p,k) for x in P0]; top=brentq(lambda x:F(x)-k1,1,1e5); x=np.zeros(len(P0)); h=top/n
    for _ in range(n):
        s=w.copy()
        for i in range(len(P0)): x[i]+=h*s.sum(); s=s*np.exp(-F(x[i])*L[i])
    return 100*F(x),100*x/top
if __name__=='__main__':
    L3,L5=-np.log(.037),-np.log(.022); print('capture exponent between channels (0.38, 0.65 um): %.2f'%(np.log(L5/L3)/np.log(.65/.38)))
    for name,(P0,meas) in SETS.items():
        need=[100*brentq(lambda z:F(z)-min(q,99.99)/100,1e-9,1e5)/brentq(lambda z:F(z)-meas[0]/100,1,1e5) for q in meas]
        print('\n',name,'measured QF kept',meas[:3],' dose share needed %',np.round(need[:3],1))
        for m in(0,1,2,3):
            R=[run(P0,meas[0]/100,m,c,s,p,k) for c,s,p,k in itertools.product((.10,.13,.16),(1.6,1.8),(.27,.5),(.03,.1))]
            q=np.array([r[0][1:3] for r in R]); x=np.array([r[1][1:3] for r in R])
            print('  d^%d'%m,'layer 2 QF %.0f-%.0f%%, dose share %.0f-%.0f%% (median %.0f)'%(q[:,0].min(),q[:,0].max(),x[:,0].min(),x[:,0].max(),np.median(x[:,0])),('| layer 3 QF %.1f-%.1f%%, share %.1f-%.1f%%'%(q[:,1].min(),q[:,1].max(),x[:,1].min(),x[:,1].max()) if len(P0)>2 else ''))
    print('\ncoverage and charge numbers')
    Sf=4*25/(.91e6*3e-6)                                    # m2 fibre per m2 media, 25 g/m2, 3 um assumed
    for q in(5,25,50): print(' %d uC/m2: %.1e charges/m2 fibre, spacing %.0f nm'%(q,q*1e-6/1.602e-19,1e9*(q*1e-6/1.602e-19)**-.5))
    N3=79.6e6*1e4/Sf; print(' fibre area %.0f m2/m2; counted (>=0.3 um) particles per m2 fibre at two-layer front dose: %.1e'%(Sf,N3))
    for c,s in((.10,1.8),(.13,1.6),(.16,1.6),(.16,1.8)):
        n=np.exp(-.5*(np.log(d/c)/np.log(s))**2); n/=n.sum(); a=n[d>=.3].sum(); N=N3/a
        print('  CMD %.2f GSD %.1f: %.0f%% of count above 0.3 um; all particles %.1e/m2; projected area %.1f%% of fibre; as a film %.0f nm; charges per particle at 25 uC/m2 %.0f'%(c,s,100*a,N,100*N*(n*np.pi/4*(d*1e-6)**2).sum(),1e9*N*(n*np.pi/6*(d*1e-6)**3).sum(),1.56e14/N))
