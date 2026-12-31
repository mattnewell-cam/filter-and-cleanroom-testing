"""Resistance of sample 8 (30 g/m2, one layer) from seven small-bag fills: R = area x integral of pressure / bag volume.
Leak = K x bag pressure^n fitted to the five fills that had a steady end; bag pressure = loose reading - reading."""
import csv,statistics as st
from datetime import datetime
from math import exp,log
D=[(datetime.fromisoformat(r['time']),float(r['pressure_pa'])) for r in csv.DictReader(open('pressure.csv'))]
h=lambda a:datetime.fromisoformat('2026-12-26T'+a)
A=43.0; V=(47**2*49.7/3.14159265-.112*47**3)/1000
# name, start, end of sum, loose window, tightening starts, steady end window
F=[('48 Pa','21:38:41.500','21:39:50.500',('21:38:46','21:39:18'),'21:39:18',('21:39:43','21:39:50')),
   ('168 Pa','21:40:43.300','21:41:06.050',('21:40:46','21:40:59'),'21:40:59.700',('21:41:05.400','21:41:06')),
   ('302 Pa','21:42:05.300','21:42:19.300',('21:42:08','21:42:15.800'),'21:42:15.900',None),
   ('397 Pa','21:43:01.900','21:43:13.500',('21:43:04','21:43:10.900'),'21:43:11',None),
   ('75 Pa','21:47:35','21:48:19.800',('21:47:42','21:48:00'),'21:48:00',('21:48:17.800','21:48:19.800')),
   ('110 Pa','21:49:28.900','21:49:59.600',('21:49:32','21:49:48'),'21:49:48.500',('21:49:57.600','21:49:59.500')),
   ('29 Pa','21:52:57.900','21:54:31.500',('21:53:03','21:54:00'),'21:54:06',('21:54:28.500','21:54:31.200'))]  # start good to about 1.5 s: the bag was still being squeezed
sel=lambda a,b:[(t,p) for t,p in D if h(a)<=t<=h(b)]
m=lambda w:st.mean(p for _,p in sel(*w))
E=[(m(f[3])-m(f[5]),m(f[5])) for f in F if f[5]]
def fit(xy): # y = K x^n
    X=[log(x) for x,_ in xy]; Y=[log(y) for _,y in xy]; a,b=st.mean(X),st.mean(Y); n=sum((x-a)*(y-b) for x,y in zip(X,Y))/sum((x-a)**2 for x in X); return exp(b-n*a),n
K,n=fit(E); VP=[]
print('bag %.1f L; steady ends (bag Pa, filter Pa)'%V,[(round(a),round(b,1)) for a,b in E],'leak power %.2f'%n)
for f in F:
    q=sel(f[1],f[2]); free=m(f[3]); raw=net=0
    for x,y in zip(q,q[1:]):
        dt=(y[0]-x[0]).total_seconds(); p=(x[1]+y[1])/2; raw+=dt*p; net+=dt*(p-(K*max(0,free-p)**n if x[0]>h(f[4]) else 0))
    R=A*net/V/1000; print(f'{f[0]}: loose {free:.1f} Pa, raw {raw:.0f}, net {net:.0f} Pa s, R {R:.2f} (no leak {A*raw/V/1000:.2f}) Pa per cm/s, speed {free/R:.1f} cm/s'); VP.append((free/R,free))
k,w=fit(VP); print(f'pressure = {k:.2f} x speed^{w:.2f}',[round(k*v**w) for v,_ in VP]); print('speed at 26 Pa %.1f, 27 Pa %.1f cm/s; one layer at 30 cm/s %.0f Pa'%((26/k)**(1/w),(27/k)**(1/w),k*30**w))
# air pushed back out through the filter when the bag was emptied
for a,b in(('21:37:30','21:38:41'),('21:39:50.600','21:40:43'),('21:41:06.500','21:42:05'),('21:42:19.500','21:43:01.900'),('21:43:14','21:46:20'),('21:46:20','21:47:20'),('21:48:20','21:49:20'),('21:52:25','21:52:57.400')):
    q=sel(a,b); o=-sum((y[0]-x[0]).total_seconds()*min(0,(x[1]+y[1])/2) for x,y in zip(q,q[1:])); print('pushed back',a[:8],b[:8],round(o),'Pa s')
