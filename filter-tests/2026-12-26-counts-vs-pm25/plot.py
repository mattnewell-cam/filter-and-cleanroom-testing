"""PM2.5 against 0.3 um count, counter 141, fresh incense before the filter, from 24 Dec 18:00 (earlier it was after the filter): minutes above 100,000/L where count and PM2.5 both moved under 10% from the minute before
(or to the next, for the first minute of a run). PM2.5 lags the count, so unsettled minutes are left out."""
import csv,numpy as np
from datetime import datetime
from pathlib import Path
H=Path(__file__).parent
P=[(datetime.fromisoformat(r['date']+' '+r['time']),float(r['n03']),float(r['n05']),float(r['pm25'])) for r in csv.DictReader(open(H/'temtop_141.csv',encoding='utf8')) if r['date']+' '+r['time']>='2026-12-24 18:00']
near=lambda a,b:abs((a[0]-b[0]).total_seconds())<90
ok=lambda a,b:bool(b[1] and b[3]) and abs(a[1]/b[1]-1)<.1 and abs(a[3]/b[3]-1)<.1
S=[p for i,p in enumerate(P) if p[1]>=1e5 and (ok(p,P[i-1]) if i and near(p,P[i-1]) else i+1<len(P) and near(p,P[i+1]) and ok(p,P[i+1]))]
n,c,m=(np.array(x) for x in zip(*[(p[1]/1e3,100*p[2]/p[1],p[3]) for p in S])); T=np.array([p[0]>=datetime(2026,12,26) for p in S]); q=m/n*1e3
# does coarseness explain PM2.5 per count? fit below 500,000/L on smokes with 0.5 um above 30% of 0.3 um, not tonight; test on the rest
f=(n<=500)&(c>30)&~T; b,a=np.polyfit(np.log(c[f]),np.log(q[f]),1)
print(len(S),'minutes; PM2.5 per count ~ coarseness^%.2f, scatter %.1f%%'%(b,100*np.std(np.log(q[f])-a-b*np.log(c[f]))))
D=np.array([p[0].day for p in S])
for l,w in(('tonight <=500k',T&(n<=500)),('tonight >500k',T&(n>500)),('25 Dec >500k',(D==25)&(n>500))):
    e=np.exp(a+b*np.log(c[w])); print(f'{l}: {w.sum()} min, 0.5/0.3 {c[w].mean():.1f}%, measured {q[w].mean():.0f}, expected {e.mean():.0f} ug/m3 per million/L, {100*(q[w]/e).mean()-100:+.0f}%')
k=m[T&(n<=500)].sum()/n[T&(n<=500)].sum()*1e3
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from matplotlib.colors import LinearSegmentedColormap
plt.rcParams.update({'font.family':'Segoe UI','font.size':10.5}); cm=LinearSegmentedColormap.from_list('b',['#84b9f3','#519ced','#257de0','#1b64be','#0f4a96','#0e3d7e'])
fig,ax=plt.subplots(figsize=(8.6,5.4),dpi=160); kw=dict(cmap=cm,vmin=c.min(),vmax=c.max())
ax.plot([0,680],[0,.68*k],color='#666666',lw=1.5,ls='--',zorder=1,label=f'{k:.0f} µg/m³ per million/L (tonight, below 500,000/L)')
s=ax.scatter(n[~T],m[~T],c=c[~T],s=34,ec='white',lw=.6,label='24-25 December',**kw); ax.scatter(n[T],m[T],c=c[T],s=95,marker='D',ec='#f47230',lw=2,zorder=3,label='Tonight',**kw)
ax.set(xlim=(0,680),ylim=(0,500),xlabel='0.3 µm count (thousand per litre)',ylabel='PM2.5 (µg/m³)'); ax.set_title('PM2.5 against 0.3 µm count, one point per minute',loc='left',color='#191919')
ax.grid(color='#e7e7e7',lw=.8); ax.set_axisbelow(True); [ax.spines[x].set_visible(False) for x in('top','right')]; [ax.spines[x].set_color('#c2c2c2') for x in('left','bottom')]; ax.tick_params(length=0,colors='#666666')
cb=fig.colorbar(s,ax=ax,pad=.02); cb.outline.set_visible(False); cb.ax.tick_params(length=0,colors='#666666'); cb.set_label('Smoke coarseness: 0.5 µm count as % of 0.3 µm count'); ax.legend(frameon=False,loc='upper left')
fig.tight_layout(); fig.savefig(H/'pm25_vs_count.png')
