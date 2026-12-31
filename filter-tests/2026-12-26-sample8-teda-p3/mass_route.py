"""Dose from outlet PM2.5 / PM2.5 penetration, next to the count route in loading.py."""
import csv,io,contextlib,numpy as np
from math import log
b=io.StringIO()
with contextlib.redirect_stdout(b): exec(open('loading.py',encoding='utf8').read().replace('Path(__file__).parent','Path(".")').replace("H.parent/","Path('..')/"))
B2=[(s(r[1]),float(r[2]),float(r[5])) for r in list(csv.reader(open('../2026-12-26-counts-vs-pm25/temtop_142.csv',encoding='utf8')))[1:] if r[0]=='2026-12-26']
av=lambda S,i,a,z:np.mean([x[i] for x in S if s(a)<=x[0]<=s(z)])
W={7:('02:47:50','03:04:00'),8:('13:14:50','13:40:00'),9:('14:35:00','14:44:00')}
PP={n:av(B2,1,*w)/av(L,3,*w) for n,w in W.items()}; PP[6]=5.9/np.mean([x[3] for x in L if s('02:06:20')<=x[0]<=s('02:09:30')])
PC={n:pen(f'after_{n}.csv','n03',1)[0] for n in range(1,10)}; PC[0]=pen('readings.csv','n03',1)[0]
print('PM2.5 through / 0.3 um count through:',{n:round(PP[n]/PC[n],2) for n in sorted(PP)})
rat=np.mean([PP[n]/PC[n] for n in PP])
lm=lambda a,c:(c-a)/log(c/a)
for n in range(1,10):
    r=[x for x in csv.DictReader(open(f'burst{n}.csv'))]; t=np.array([s(x['time']) for x in r],float); n3=np.array([float(x['n03']) for x in r]); tt=true(n3)
    pmv=np.array([float(x['pm25']) if x['pm25'] else np.nan for x in r]); ok=~np.isnan(pmv); T=t[-1]-t[0]
    Ic=np.trapezoid(tt,t); Ip=np.trapezoid(pmv[ok],t[ok])
    a=PP.get(n-1,PC[n-1]*rat); c=PP.get(n,PC[n]*rat)
    dc=Ic/lm(PC[n-1],PC[n])*1e3*v*K*1e-12; dm=Ip/lm(a,c)*v/1e3
    print(n,'%4d s'%T,'count route %.0f'%dc,'mass route %.0f'%dm,'ratio %.2f'%(dm/dc),'| outlet PM per true M/L %.0f'%(Ip/Ic*1e6),'| share of true count above 1.36M displayed %.0f%%'%(100*np.sum(np.where(n3>1.36e6,tt,0))/tt.sum()),'mean displayed %.2fM true %.2fM'%(n3.mean()/1e6,Ic/T/1e6))
print('room smoke PM2.5 per true M/L (141):',{n:round(av(L,3,*w)/av([(x[0],true(.947*x[1])) for x in L],1,*w)*1e6) for n,w in W.items()},'K used %.0f'%K)
P=list(csv.DictReader(open('../2026-12-26-undercount/pairs.csv'))); f=lambda k:np.array([float(r[k]) for r in P])
print('calibration run, whole rise and fall: bare PM2.5 per true M/L %.0f, steady start at 675k %.0f'%(1e6*f('bare_pm25').sum()/(22.3*f('covered03')).sum(),382/true(.675e6)*1e6), '| covered PM %.0f'%(1e6*f('covered_pm25').sum()/f('covered03').sum()*.947))
