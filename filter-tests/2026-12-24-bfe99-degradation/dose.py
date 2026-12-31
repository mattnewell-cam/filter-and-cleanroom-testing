import pandas as pd,numpy as np
d=pd.read_csv('raw/temtop_142.csv',skipinitialspace=True,index_col=False)
d.columns=['date','time','pm25','pm10','tsp','c03','c05','c10','st','T','u','rh']+list(d.columns[12:])
d.index=pd.to_datetime(d.date+' '+d.time); d=d['2026-12-23 21:51':'2026-12-24 11:07']
ts=pd.Timestamp
away=((d.index>=ts('2026-12-23 23:04'))&(d.index<ts('2026-12-23 23:41')))|((d.index>=ts('2026-12-23 23:52'))&(d.index<ts('2026-12-24 00:08')))
def series(k,q):
    s=d.c03.astype(float).copy(); s[away]=np.nan
    s=s.resample('1min').mean().interpolate()
    h=(s.index-ts('2026-12-24 05:00')).total_seconds()/3600
    m=(s.index>=ts('2026-12-24 00:45'))&(s.index<ts('2026-12-24 05:00')); s[m]=q*np.exp(-k*h[m]); return s/1e6
for a,b in(('05:00','07:00'),('07:00','09:00')):
    x=d.c03['2026-12-24 '+a:'2026-12-24 '+b]; hh=(x.index-ts('2026-12-24 05:00')).total_seconds()/3600
    p=np.polyfit(hh,np.log(x),1); s=series(-p[0],np.exp(p[1])); I=s.sum()/60
    print(a,'hours',len(s)/60,'dose M/L.h',round(I,2),'before 00:18',round(s[:'2026-12-24 00:18'].sum()/60,2))
    for r in(380,430): print('  ug per M/L',r,'mg.h/m3',round(I*r/1000,2),'g/m2 at 11 cm/s',round(I*r/1000*.11*3600/1000,2),'mg on 43 cm2',round(I*r/1000*.11*3600/1000*4.3,1))
e=d.pm25.astype(float).copy(); e[away]=np.nan; print('displayed PM2.5 mg.h/m3',e.resample('1min').mean().interpolate().sum()/6e4)
