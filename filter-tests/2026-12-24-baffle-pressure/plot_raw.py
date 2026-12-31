"""Every 10 Hz reading: baffle-on sweep, baffle-off sweep, then the warm-fan check."""
import csv
from datetime import datetime
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
ns={}; exec('\n'.join(l for l in open('plot.py',encoding='utf8').read().splitlines() if l.startswith(('ON=','OFF='))),ns)
def load(f):
    R=list(csv.DictReader(open(f))); T0=datetime.fromisoformat(R[0]['time'])
    return [((datetime.fromisoformat(r['time'])-T0).total_seconds(),-float(r['pressure_pa'])) for r in R]
S=load('pressure_2026-12-24_200439.csv'); W=load('pressure_2026-12-24_201506_warm-check.csv')
plt.rcParams.update({'font.family':'Segoe UI','font.size':12,'axes.spines.top':False,'axes.spines.right':False,'axes.edgecolor':'#999','text.color':'#222','axes.labelcolor':'#444','xtick.color':'#444','ytick.color':'#444'})
fig,ax=plt.subplots(3,1,figsize=(12,14),layout='constrained',facecolor='white')
V=range(2,16)
P=[('First sweep: baffle on',S,50,214,'#2a78d6',[(v,*w) for v,w in zip(V,ns['ON'])]),('Second sweep: baffle off',S,212,348,'#eb6834',[(v,*w) for v,w in zip(V,ns['OFF'])]),('Warm-fan check: baffle on',W,55,162,'#2a78d6',[(12,66,139),(5,144,162)])]
for a,(t,D,x0,x1,c,L) in zip(ax,P):
    q=[(x-x0,p) for x,p in D if x0<=x<=x1]; a.plot(*zip(*q),color=c,lw=1.1); a.set_title(t,loc='left',weight='bold')
    for v,s,e in L:
        top=max(p for x,p in D if s<=x<=e); a.text((s+e)/2-x0,top+4,f'{v} V',ha='center',fontsize=10.5,color='#444')
    a.set_xlim(0,x1-x0); a.set_ylim(-3,158); a.set_ylabel('Pressure (Pa)'); a.grid(axis='y',color='#e6e6e6',lw=.8); a.set_axisbelow(True)
ax[-1].set_xlabel('Time (s)'); ax[-1].set_ylim(-3,118)
fig.savefig('baffle_pressure_raw.png',dpi=120)
