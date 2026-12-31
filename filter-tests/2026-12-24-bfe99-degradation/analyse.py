"""Overnight run, 23-24 Dec 2026. Counter 142 = inlet (room), 141 = outlet. Writes merged.csv and penetration.png.
Counters read differently side by side (142/141 = 0.926 at 0.3 um, 0.914 at 0.5 um), so ratios are scaled by that."""
import pandas as pd,numpy as np
def L(n):
    d=pd.read_csv(f'raw/temtop_{n}.csv',skipinitialspace=True,index_col=False)
    d.columns=['date','time','pm25','pm10','tsp','c03','c05','c10','st','T','u','rh']+list(d.columns[12:])
    d.index=pd.to_datetime(d.date+' '+d.time); return d['2026-12-23 21:51':][['pm25','pm10','tsp','c03','c05','c10','T','rh']]
G=lambda d:d.resample('1min').mean().interpolate(limit=1)
I,O=G(L(142)),G(L(141)); S=.926; ts=pd.Timestamp
h=lambda i:(i-ts('2026-12-24 05:00')).total_seconds()/3600
def fit(a,b,c='c03'):
    s=I[c][a:b].dropna(); k,q=np.polyfit(h(s.index),np.log(s),1); return -k,np.exp(q)
print('decay fits (window, k per h, inlet extrapolated to 05:00, 02:20, 00:45, penetration at 00:45)')
F={}
for a,b in(('05:00','07:00'),('06:00','08:00'),('07:00','09:00'),('09:30','11:05')):
    k,q=fit('2026-12-24 '+a,'2026-12-24 '+b); n=lambda H:q*np.exp(-k*H); F[a]=(k,q)
    print(a,b,round(k,3),*[f'{n(H)/1e6:.2f}M' for H in(0,-2.667,-4.25)],f"{100*S*O.c03['2026-12-24 00:43':'2026-12-24 00:47'].mean()/n(-4.25):.1f}%")
moved=(O.index>='2026-12-24 02:27')&(O.index<'2026-12-24 02:50')
M=pd.concat([I.add_prefix('in_'),O.add_prefix('out_')],axis=1); M.loc[M.index.isin(O.index[moved]),['out_c03','out_c05']]=np.nan
away=(M.index>='2026-12-23 23:04')&(M.index<'2026-12-23 23:41')|(M.index>='2026-12-23 23:52')&(M.index<'2026-12-24 00:08')
M.loc[away,'in_c03']=np.nan
M['pen_raw']=100*S*M.out_c03/M.in_c03
sat=(M.index>='2026-12-24 00:17')&(M.index<'2026-12-24 05:00')
for n,w in(('lo','07:00'),('hi','05:00')):
    k,q=F[w]; e=pd.Series(q*np.exp(-k*h(M.index)),M.index); M['pen_'+n]=np.where(sat&(M.index>='2026-12-24 00:45'),100*S*M.out_c03/e,np.nan)
M['pen_raw_ok']=M.pen_raw.where(~sat)
M.round(3).to_csv('merged.csv')
W=lambda a,b,c:M[c][a:b].median()
D='2026-12-24 ';E='2026-12-23 '
for a,b in((E+'21:52',E+'22:37'),(E+'22:50',E+'23:03'),(E+'23:42',E+'23:51'),(D+'00:09',D+'00:16'),(D+'00:45',D+'00:55'),(D+'02:15',D+'02:26'),(D+'02:50',D+'03:00'),(D+'03:30',D+'03:40'),(D+'05:00',D+'06:00'),(D+'07:00',D+'08:00'),(D+'09:00',D+'10:00'),(D+'10:50',D+'11:06'),(D+'11:30',D+'11:40')):
    print(a[5:],b[11:],'in',W(a,b,'in_c03'),'out',W(a,b,'out_c03'),'raw %.1f lo %s hi %s'%(W(a,b,'pen_raw'),round(W(a,b,'pen_lo'),1),round(W(a,b,'pen_hi'),1)),'| 0.5um %.1f'%(100*.914*W(a,b,'out_c05')/W(a,b,'in_c05')),'| pm2.5 %.1f'%(100*.882*W(a,b,'out_pm25')/W(a,b,'in_pm25')))
b,c=O.c03['2026-12-24 02:20':'2026-12-24 02:26'].mean(),O.c03['2026-12-24 02:48':'2026-12-24 02:52'].mean(); print('move factor',c/b)
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt,matplotlib.dates as md
plt.rcParams.update({'font.size':11,'font.family':'Segoe UI'})
f,ax=plt.subplots(figsize=(10,5.2),facecolor='#fcfcfb'); ax.set_facecolor('#fcfcfb')
mv=pd.Timestamp(D+'02:27')
for sel,col,l in((M.index<mv,'#257de0','Counter position 1'),(M.index>=mv,'#f47230','Counter position 2')):
    m=M[sel]; ax.plot(m.index,m.pen_raw_ok,'.',c=col,ms=5,label=l+', inlet measured')
    ax.fill_between(m.index,m.pen_lo,m.pen_hi,color=col,alpha=.3,lw=0,label=l+', inlet back-calculated')
ax.set_ylim(0,32); ax.set_ylabel('Penetration at 0.3 µm (%)',color='#52514e'); ax.xaxis.set_major_formatter(md.DateFormatter('%H:%M')); ax.xaxis.set_major_locator(md.HourLocator(interval=2))
ax.grid(axis='y',color='#e1e0d9',lw=.8); [ax.spines[s].set_visible(False) for s in('top','right','left')]; ax.tick_params(colors='#52514e',length=0)
ax.set_title('BFE99 25 gsm, one layer: penetration through the night, 23–24 Dec',loc='left',color='#0b0b0b'); ax.legend(frameon=False,loc='lower right',fontsize=10)
plt.tight_layout(); plt.savefig('penetration.png',dpi=130)
