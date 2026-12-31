"""Does the 0.3 um count reaching a layer explain its damage?
Every layer follows one curve, QF kept = f(dose received). f is fitted to the single piece (sample 4, 24 Dec, 5 V).
Layer 1's dose is set so f gives its measured QF; deeper layers get that dose times the measured-type penetration
P0^(QF kept) of each layer in front, updated as they degrade. Doses are in sample 4's units (only ratios matter)."""
import numpy as np
from scipy.optimize import curve_fit,brentq
import after as a
d=np.array([0,35,95,149,225,451,542,667,1072,1193,1471.])
p=np.array([2.0,2.4,2.7,3.3,4.0,7.9,9.6,10.1,18.0,15.2,17.5])/100
k=np.log(p)/np.log(p[0])
exp_=lambda x,c,s:c+(1-c)*np.exp(-x/s); hyp=lambda x,s,n:1/(1+(x/s)**n)
P0=list(a.pen('pretest_2.csv',1)[f'new {i}'] for i in range(1,6)); M={}
for f_,t in(('after_1.csv',9),('after_2.csv',27)):
    q=a.pen(f_,1); M[t]=[np.log(q[f'new {i}'])/np.log(P0[i-1]) for i in range(1,6)]
def run(f,D,n=4000,extra=None):
    x=np.zeros(5); h=D/n
    for _ in range(n):
        y=h
        for i in range(5):
            x[i]+=y; y*=P0[i]**f(x[i])
    return f(x),x
def predict(f):
    top=lambda t:brentq(lambda x:f(x)-M[t][0],1,1e5)
    return {t:(top(t),)+run(f,top(t)) for t in(9,27)}
if __name__=='__main__':
    for n,g,s in(('exponential',exp_,(.4,500)),('hyperbola',hyp,(1000,1))):
        c,_=curve_fit(g,d,k,s); f=lambda x:g(x,*c)
        print(n,c,'rms %.3f'%np.sqrt(np.mean((f(d)-k)**2)))
        try: r=predict(f)
        except ValueError as e: print('  no dose gives layer 1:',e); continue
        for t,(D,q,x) in r.items():
            need=[brentq(lambda z:f(z)-m,1e-6,1e5) if m<1 else 0 for m in M[t]]
            print(' ',t,'min dose %.0f'%D,'model',np.round(100*q,1),'measured',np.round(100*np.array(M[t]),1))
            print('     share of dose reaching layer: model %',np.round(100*x/D,2),' needed %',np.round(100*np.array(need)/D,1))
            for dr in(1.036,): print('     needed by layer 2, 3 if drift-corrected %',[round(100*brentq(lambda z:f(z)-M[t][i]/dr,1e-6,1e5)/D,1) for i in(1,2)])
        D3=3*r[9][0]; q,x=run(f,D3); print('  27 min as 3x the 9 min dose:',np.round(100*q,1))
