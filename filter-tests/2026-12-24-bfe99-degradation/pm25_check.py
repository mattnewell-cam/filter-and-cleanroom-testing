"""Is inlet PM2.5 right when smoke is thick? Uses only the outlet counter (never saturated) as the reference, not inlet 0.3 um."""
import pandas as pd
def L(n):
    d=pd.read_csv(f'raw/temtop_{n}.csv',skipinitialspace=True,index_col=False)
    d.columns=['date','time','pm25','pm10','tsp','c03','c05','c10','st','T','u','rh']+list(d.columns[12:])
    d.index=pd.to_datetime(d.date+' '+d.time); return d['2026-12-23 21:40':][['pm25','c03','c05','c10']]
I,O=L(142),L(141)
for a,b in(('23 21:52','23 22:37'),('23 22:50','23 23:03'),('24 00:09','24 00:16'),('24 00:43','24 00:55'),('24 01:30','24 01:40'),('24 02:10','24 02:26'),('24 03:30','24 03:40'),('24 05:00','24 05:10'),('24 07:00','24 07:10'),('24 08:00','24 08:10'),('24 09:00','24 09:10'),('24 10:00','24 10:10'),('24 10:30','24 10:40'),('24 10:56','24 11:06'),('24 11:30','24 11:40')):
    i,o=I['2026-12-'+a:'2026-12-'+b].median(),O['2026-12-'+a:'2026-12-'+b].median()
    print(a[3:],'in pm2.5 %.0f out %.1f through %.1f%% | 0.3 in %.0f out %.0f through %.1f%% | 1um in %.0f out %.0f'%(i.pm25,o.pm25,100*o.pm25/i.pm25,i.c03,o.c03,100*o.c03/i.c03,i.c10,o.c10))
