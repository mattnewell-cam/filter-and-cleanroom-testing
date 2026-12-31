"""All five fills with one leak law fitted to the three steady ends, and the pressure-speed power."""
from fills import *
import numpy as np
Y=load('pressure_10V_3p5V.csv'); P=load('pressure.csv')
# one leak law for all fills, leak = K*bagpressure^n (Pa of filter flow), fitted to the three steady ends
b=np.array([28.4-19.6,68.6-34.7,185.4-91.4]); L=np.array([19.6,34.7,91.4]); n,k=np.polyfit(np.log(b),np.log(L),1); K=np.exp(k); print('leak power %.2f K %.1f'%(n,K), K*b**n)
r=[]
for nm,D,a,e,free,dr in(('28.4',Y,'13:13:08','13:28:30',28.4,'13:21:30'),('68.6',P,'12:40:05','12:44:20',68.6,'12:41:30'),('185',X,'12:59:03','13:01:14',185.4,'12:59:45'),('284',Y,'13:10:36','13:11:33',283.8,'13:11:16'),('388',X,'13:03:39','13:04:24',387.5,'13:04:14')):
    q=[(t,p) for t,p in D if h(a)<=t<=h(e) and p>3]; tot=0;cum=[]
    for x,y in zip(q,q[1:]):
        m=(x[1]+y[1])/2; tot+=(y[0]-x[0]).total_seconds()*(m-(K*max(0,free-m)**n if x[0]>h(dr) else 0))
    R=A*tot/V/1000; r.append((free/R,free)); print(nm,'R %.1f  v %.2f'%(R,free/R))
v,p=np.array(r).T
for s in(slice(None),slice(1,None)): m,c=np.polyfit(np.log(v[s]),np.log(p[s]),1); print('power %.3f'%m, np.round(np.exp(c)*v**m,1))
