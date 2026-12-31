"""QF = -ln(penetration)/dp against PM2.5 dose. dp = 4.25 Pa per cm/s (Liu 2020, 25 g/m2 meltblown, not this sample), taken as constant."""
import contextlib,io,math
with contextlib.redirect_stdout(io.StringIO()): import exposure as E
import sys
U={'3':1.1,'5':3.0,'10':11.5}; END={'3':.33617,'5':.39838,'10':.38041}
def dose():
    b=io.StringIO()
    with contextlib.redirect_stdout(b): E.table()
    return [0]+[float(l.split('total ')[1]) for l in b.getvalue().splitlines() if l.startswith('burst')]
def series(): return dose(),{v:[-math.log(E.pen(str(30*i),v)) for i in range(11)] for v in U}
out={}; I0=list(E.I); N={E.s(r['time']):float(r['c03']) for r in E.R if r['where'] in('inlet','side by side 4','side by side 5','side by side 6','side by side 8') and r['counter']=='bare'}
for n,I in(('inlet from PM2.5',I0),('inlet count where below 0.62M/L',[(t,N[t] if N[t]<6.2e5 else c) for t,c in I0])):
    E.I[:]=I; m,Y=series(); out[n]=(m,Y); print(n,[round(x) for x in m],{v:'%.2f%%'%(100*E.pen('300',v)) for v in U})
    for v,y in Y.items():
        f=lambda a,b:100*100*(y[a]-y[b])/y[0]/(m[b]-m[a])
        print('  ',v,'V QF %s /kPa'%[round(q/(U[v]*4.25/1000)) for q in y],'%% of start %s'%[round(100*q/y[0]) for q in y],'| %% of start lost per 100 mg: bursts 1-4 %.1f, burst 5 %.1f, burst 6 %.1f, burst 7 %.1f, 6+7 %.1f, burst 8 %.1f, burst 9 %.1f, burst 10 %.1f, 9+10 %.1f'%(f(0,4),f(4,5),f(5,6),f(6,7),f(5,7),f(7,8),f(8,9),f(9,10),f(8,10)),'| discharged %.0f%%'%(100*-math.log(END[v])/y[0]))
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
m,Y=out['inlet from PM2.5']; plt.rcParams['font.family']='Segoe UI'
fig,ax=plt.subplots(figsize=(8,5),dpi=160); fig.set_facecolor('#fcfcfb'); ax.set_facecolor('#fcfcfb')
for (v,y),c,mk in zip(Y.items(),('#257de0','#f47230','#00b894'),'os^'):
    ax.plot(m,[100*q/y[0] for q in y],color=c,lw=2,marker=mk,ms=8,mec='#fcfcfb',mew=1.5,label=f'{v} V ({U[v]} cm/s)')
    ax.axhline(100*-math.log(END[v])/y[0],color=c,lw=2,ls=':')
ax.set(ylim=(0,112),xlim=(-8,m[-1]*1.04),xlabel='Smoke reaching the filter (mg/m² PM2.5)',ylabel='Quality factor, % of starting value'); ax.set_title('Quality factor at 0.3 µm against smoke exposure',loc='left',color='#0b0b0b')
ax.grid(axis='y',color='#e6e5e1',lw=.8); ax.set_yticks(range(0,101,20)); ax.set_axisbelow(True); [ax.spines[k].set_visible(False) for k in('top','right','left')]; ax.tick_params(length=0,colors='#52514e'); ax.plot([],[],color='#52514e',lw=2,ls=':',label='Discharged with isopropyl alcohol'); ax.axhspan(64.8,71.8,color='#00b894',alpha=.18,lw=0,zorder=0,label='Overnight incense plateau, 10 V')   # from ../2026-12-24-bfe99-degradation, two counter positions
ax.legend(frameon=False,loc='upper right'); fig.tight_layout(); fig.savefig('qf_vs_exposure.png')
