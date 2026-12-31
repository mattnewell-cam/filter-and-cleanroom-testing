import numpy as np
from math import erfc,log,sqrt
import size_model as s
up=lambda x,c,g:.5*erfc(log(x/c)/log(g)/sqrt(2))
print('counter log, 0.5/0.3 um count: 0.32')
for c,g in((.13,1.6),(.16,1.8),(.20,1.8),(.25,1.6),(.25,1.8)):
    n=np.exp(-.5*(np.log(s.d/c)/log(g))**2); n/=n.sum(); a=n[s.d>=.3].sum(); N=79.6e10/36.6/a
    print('CMD %.2f GSD %.1f: ratio %.2f, film %.1f nm, projected area %.1f%%, charges/particle at 5-50 uC/m2 %.0f-%.0f'%(c,g,up(.5,c,g)/up(.3,c,g),1e9*N*(n*np.pi/6*(s.d*1e-6)**3).sum(),100*N*(n*np.pi/4*(s.d*1e-6)**2).sum(),3.1e13/N,3.1e14/N))
    for name,(P0,q) in s.SETS.items():
        print('   ',name,'measured %.0f%%; layer 2 QF for d^0..3:'%q[1],[' %.0f'%s.run(P0,q[0]/100,m,c,g,.27,.05)[0][1] for m in(0,1,2,3)])
print('film if mass is taken from the counter PM2.5: %.0f nm'%(670*4.25/6.1*1e-3/36.6/1.0e6*1e9))
b=[np.log(32/16)/7,np.log(30/16)/8,np.log(25/16)/18]; x=[.61,1.03,1.40]
print('Walsh stearic acid, damage per g',np.round(b,3),'-> per particle ~ d^%.1f'%(3+np.polyfit(np.log(x),np.log(b),1)[0]))
