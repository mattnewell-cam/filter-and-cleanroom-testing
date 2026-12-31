"""How low does the 0.3 um count read above 600,000/L? Let the inlet in the four high sweeps (before, after bursts 1-3; 606,000-858,000/L) be
wrong by one common factor, trust counts in the later sweeps (390,000-539,000/L), and find the factor that gives the smoothest QF curve."""
import numpy as np, count_vs_pm25 as c
from scipy.optimize import curve_fit,minimize_scalar
x,Y,F=c.run(1e9)                      # displayed counts throughout
def cost(k,m=11,lin=False,vs=('3','5','10')):
    s=0
    for v in vs:
        y=Y[v].copy(); y[:4]+=np.log(k); y,X=y[:m],x[:m]
        if lin: r=y-np.polyval(np.polyfit(X,y,1),X)
        else:
            try: p,_=curve_fit(c.curve,X,y,p0=(y[0],.4,60),maxfev=50000); r=y-c.curve(X,*p)
            except RuntimeError: return 9
        s+=((r/y[0])**2).sum()
    return s
for name,kw in(('all 11 sweeps, levelling curve',{}),('first 6 sweeps, straight line',dict(m=6,lin=True)),*((f'{v} V only, levelling curve',dict(vs=(v,))) for v in('3','5','10'))):
    b=minimize_scalar(lambda k:cost(k,**kw),bounds=(.7,2),method='bounded'); n=(33 if not kw else 18 if 'm' in kw else 11); q=(10 if not kw else 7 if 'm' in kw else 4)
    lim=b.fun*(1+4/(n-q)); K=np.linspace(.7,2,261); g=[k for k in K if cost(k,**kw)<=lim]
    print(f'{name}: true/displayed {b.x:.2f} (about {min(g):.2f}-{max(g):.2f})')
print('10 V through, displayed counts, sweeps 0-5:',[round(100*np.exp(-q),1) for q in Y['10'][:6]])
print('PTFE-covered counter: 606k 22.7, 752k 23.9, against 482k 26.7, 432k 26.6, 401k 25.4, 480k 28.7, 478k 27.1 -> true/displayed %.2f and %.2f'%(np.mean([26.7,26.6,25.4,28.7,27.1])/22.7,np.mean([26.7,26.6,25.4,28.7,27.1])/23.9))
print('PM2.5/555 against displayed: ',{int(a):round(b/555e-6/a,2) for a,b in((605726,332.6),(607146,337.7),(714615,453.7),(634434,382.4),(749475,503.9),(721693,470.),(857854,598.2),(827167,565.7))})
