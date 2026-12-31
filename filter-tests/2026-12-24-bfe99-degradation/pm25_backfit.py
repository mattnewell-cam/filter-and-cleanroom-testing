"""Exponential fits to thin-smoke PM2.5 (inlet) and outlet, extrapolated back."""
import numpy as np,pandas as pd,contextlib,io
with contextlib.redirect_stdout(io.StringIO()):
    from pm25_check import I,O
ts=pd.Timestamp; H=lambda x:(x-ts('2026-12-24 11:00')).total_seconds()/3600
def fit(D,c,a,b):
    s=D[c][ts('2026-12-'+a):ts('2026-12-'+b)]; k,q=np.polyfit(H(s.index),np.log(s),1); return -k,np.exp(q)
T=['24 00:45','24 03:00','24 05:00','24 07:00','24 09:00']
print('displayed inlet PM2.5',[round(I.pm25[ts('2026-12-'+t):ts('2026-12-'+t)+pd.Timedelta('10min')].median()) for t in T])
for n,D,c in(('inlet pm25',I,'pm25'),('inlet 0.3',I,'c03'),('outlet pm25',O,'pm25'),('outlet 0.3',O,'c03')):
    for a,b in(('24 10:30','24 11:05'),('24 10:00','24 11:05'),('24 09:00','24 10:00'),('24 08:00','24 09:00'),('24 07:00','24 08:00'),('24 05:00','24 07:00')):
        k,q=fit(D,c,a,b); print(f'{n:12}',a[3:],b[3:],'k %.3f/h'%k,[round(q*np.exp(-k*H(ts('2026-12-'+t)))) for t in T])
for n,D,c in(('inlet pm25',I,'pm25'),('inlet 0.3',I,'c03'),('outlet 0.3',O,'c03')):
    print(n,'evening 21:55-22:35 k %.2f/h'%fit(D,c,'23 21:55','23 22:35')[0],'| 22:47-23:03 k %.2f/h'%fit(D,c,'23 22:47','23 23:03')[0])
