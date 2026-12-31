"""PM2.5 against 0.3 um count up to the counter's ceiling, incense before the filter. Logs: settled minutes only (both under 10% from the
neighbouring minute). Counter 141 from 24 Dec 18:00; bare counter photos, 24 Dec 14:24-18:06; counter 142, night of 23-24 Dec."""
import csv
from datetime import datetime as dt
from pathlib import Path
H=Path(__file__).parent; T=H.parent
near=lambda a,b:abs((a[0]-b[0]).total_seconds())<90
ok=lambda a,b:bool(b[1] and b[2]) and abs(a[1]/b[1]-1)<.1 and abs(a[2]/b[2]-1)<.1
def settled(P): return [p for i,p in enumerate(P) if p[1]>=1e5 and (ok(p,P[i-1]) if i and near(p,P[i-1]) else i+1<len(P) and near(p,P[i+1]) and ok(p,P[i+1]))]
A=settled([(dt.fromisoformat(r['date']+' '+r['time']),float(r['n03']),float(r['pm25'])) for r in csv.DictReader(open(H/'temtop_141.csv',encoding='utf8')) if r['date']+' '+r['time']>='2026-12-24 18:00'])
N=[]
for r in list(csv.reader(open(T/'2026-12-24-bfe99-degradation/raw/temtop_142.csv',encoding='utf8',errors='replace')))[1:]:
    try: t=dt.fromisoformat(r[0]+' '+r[1]); v=(t,float(r[5]),float(r[2]))
    except Exception: continue
    k=t.strftime('%d %H:%M')
    if '23 21:49'<=k<='24 11:05' and not('23 23:04'<=k<='23 23:41' or '23 23:52'<=k<='24 00:10'): N.append(v)   # away from the inlet in those gaps
N=settled(N)
F=[(None,float(r['c03']),float(r['pm25'])) for r in csv.DictReader(open(T/'2026-12-24-bfe99-direct-incense/readings.csv')) if r['counter']=='bare' and (r['where']=='inlet' or r['where'].startswith('side'))]
tn=[p for p in A if p[0]>=dt(2026,12,26)]; fr=[p for p in A if p[0]<dt(2026,12,26)]+F
for l,S in(('fresh 24-25 Dec',fr),('tonight',tn),('night',N)): print(l,len(S),'above 600k:',sum(p[1]>6e5 for p in S),'max %.0f'%max(p[1] for p in S))
if __name__=='__main__':
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    plt.rcParams.update({'font.family':'Segoe UI','font.size':10.5}); fig,ax=plt.subplots(1,2,figsize=(12,5.4),dpi=150)
    for a,x,y,t in((ax[0],2.05,3500,'Full range'),(ax[1],1,800,'Below 1 million/L')):
        a.plot([0,x],[0,682*x],color='#666666',lw=1.5,ls='--',zorder=1,label='682 µg/m³ per million/L (tonight, below 500,000/L)')
        for S,c,m,s,z,l in((N,'#00b894','s',22,2,'Night of 23-24 December, room smoke'),(fr,'#257de0','o',34,3,'24-25 December, fresh incense'),(tn,'#f47230','D',50,4,'Tonight, fresh incense')):
            a.scatter([p[1]/1e6 for p in S],[p[2] for p in S],color=c,marker=m,s=s,ec='white',lw=.6,zorder=z,label=l)
        a.set(xlim=(0,x),ylim=(0,y),xlabel='0.3 µm count (million per litre)'); a.set_title(t,loc='left',color='#191919',fontsize=11.5)
        a.grid(color='#e7e7e7',lw=.8); a.set_axisbelow(True); [a.spines[k].set_visible(False) for k in('top','right')]; [a.spines[k].set_color('#c2c2c2') for k in('left','bottom')]; a.tick_params(length=0,colors='#666666')
    ax[0].set_ylabel('PM2.5 (µg/m³)'); h,l=ax[0].get_legend_handles_labels(); fig.legend(h,l,loc='lower center',ncol=2,frameon=False)
    fig.suptitle('PM2.5 against 0.3 µm count, incense before the filter',x=.01,ha='left',color='#191919',fontsize=13); fig.tight_layout(rect=(0,.1,1,.98)); fig.savefig(H/'pm25_vs_count_full.png')
