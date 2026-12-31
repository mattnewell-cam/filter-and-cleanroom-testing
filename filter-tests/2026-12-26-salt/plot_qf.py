"""QF kept against dose, the standard graph: BFE99 (incense, 5 V), sample 8 (incense, 6 V) and this salt run. x = mg of PM2.5 per m2.
Salt dose: outlet / penetration, penetration following the measured windows (ln P linear in dose), see dose_curve.py."""
import os, sys, io, contextlib, math
from pathlib import Path
H=Path(__file__).resolve().parent; T=H.parent/'2026-12-26-sample8-teda-p3'
ns={'__file__':str(T/'loading.py'),'__name__':'loading'}; os.chdir(T)
with contextlib.redirect_stdout(io.StringIO()): exec(open(T/'loading.py',encoding='utf8').read(),ns)
os.chdir(H); sys.path.insert(0,str(H))
import dose_curve as DC
A=DC.A; B,PTS=ns['B'],ns['PTS']
PA,PB,PC=DC.PA,DC.PB,DC.PC; D=DC.D
import statistics as st
def scatter_se(name,a,b):                        # standard error of the mean of the per-reading penetrations in a window, as a fraction
    if name=='A': ia=st.mean([A.true(x["n03"]) for x in A.I if A.hms("17:57:00")<=x["t"]<=A.hms("17:58:30")]); v=[A.out_real(r)/ia for r in A.O if a<=r["t"]<=b]
    else: v=[A.P(r,20) for r in A.O if a<=r["t"]<=b and A.P(r,20)]
    return st.stdev(v)/math.sqrt(len(v))/st.mean(v)
SE=[scatter_se('A',A.hms("17:57:30"),A.hms("17:59:30")),scatter_se('B',A.hms("18:23:30"),A.hms("18:27:00")),scatter_se('C',A.hms("18:42:30"),A.hms("18:52:00"))]
print('scatter SE of the window penetrations: A %.1f%%  B %.1f%%  C %.1f%%'%tuple(100*x for x in SE))
def band(t):                                   # observed scatter of the per-reading penetrations in windows A, B, C, added in quadrature
    c=D(t); e=[abs(DC.make(PA*(1+x),PB*(1+y),PC*(1+z))(t)/c-1) for x,y,z in ((SE[0],0,0),(0,SE[1],0),(0,0,SE[2]))]
    return c*math.sqrt(sum(v*v for v in e))
lnA=math.log(PA)
rows=[(r['t'],A.P(r,20)) for r in A.O if not r.get('photo') and A.P(r,20)]
dots=[(D(t),100*math.log(p)/lnA) for t,p in rows]
def win(name,a,b):
    pts=[t for t,p in rows if a<=t<=b]; t=A.hms('17:58:30') if name=='A' else sum(pts)/len(pts)
    return D(t),D(t)-band(t),D(t)+band(t),100*math.log(A.res[name])/lnA
Wn=[win('A',0,0),win('B',A.hms('18:23:30'),A.hms('18:27:00')),win('C',A.hms('18:42:30'),A.hms('18:52:00'))]
for n,w in zip('ABC',Wn): print(n,f'dose {w[0]:.0f} ({w[1]:.0f}..{w[2]:.0f}) QF kept {w[3]:.0f}%')
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
plt.rcParams['font.family']='Segoe UI'
xm=max(Wn[-1][0],B[-1][0])*1.04
fig,ax=plt.subplots(figsize=(8,5),dpi=160); fig.set_facecolor('#fcfcfb'); ax.set_facecolor('#fcfcfb')
for S,c,mk,n in((B,'#f47230','s','BFE99 25 g/m², 5 V, incense'),(PTS,'#257de0','o','TEDA P3 30 g/m², 6 V, incense')):
    ax.plot([d for d,_ in S],[100*q for _,q in S],color=c,lw=2,marker=mk,ms=8,mec='#fcfcfb',mew=1.5,label=n)
sc='#7b4fb3'
ax.plot([w[0] for w in Wn],[w[3] for w in Wn],color=sc,lw=2,marker='o',ms=8,mec='#fcfcfb',mew=1.5,zorder=4,label='TEDA P3 30 g/m², 6 V, salt')
# salt sprayed straight into the blower inlet afterwards (../2026-12-26-salt-direct-spray), carried on from window C
import importlib.util as _iu
_s=_iu.spec_from_file_location('spray',str(H.parent/'2026-12-26-salt-direct-spray'/'analyse.py')); SP=_iu.module_from_spec(_s)
with contextlib.redirect_stdout(io.StringIO()): _s.loader.exec_module(SP)
sp=[(Wn[-1][0],Wn[-1][3]),(Wn[-1][0]+SP.DOSE,100*math.log(SP.PD)/lnA)]; print('direct spray',sp)
ax.plot([x for x,_ in sp],[y for _,y in sp],color='#2a9d6f',lw=2,marker='o',markevery=[1],ms=8,mec='#fcfcfb',mew=1.5,zorder=3,label='TEDA P3 30 g/m², 6 V, salt sprayed into the fan')
xm=max(xm,sp[-1][0]*1.04)
# 22.6 h of room air (over half the dose leftover incense), front of three stacked pieces (../2026-12-27-sample8-long-run)
L=H.parent/'2026-12-27-sample8-long-run'; os.chdir(L); sys.path.insert(0,str(L)); ln={'__name__':'after_2'}
with contextlib.redirect_stdout(io.StringIO()): exec(open('after_2.py',encoding='utf8').read(),ln)
os.chdir(H); LR=[(0,100)]+list(zip(ln['DOSES'],ln['REL']['1'])); print('long run, against the control',LR)
ax.plot([x for x,_ in LR],[y for _,y in LR],color='#d42f78',lw=2,marker='o',markevery=[1,2],ms=8,mec='#fcfcfb',mew=1.5,zorder=5,label='TEDA P3 30 g/m², long run, 70 h of room air')
print('BFE99',[(round(d),round(100*q,1)) for d,q in B]); print('TEDA',[(round(d),round(100*q,1)) for d,q in PTS]); print('salt',[(round(w[0]),round(w[3],1)) for w in Wn],'spray',[(round(x),round(y,1)) for x,y in sp])
lines=[(l.get_xdata(),l.get_ydata(),dict(color=l.get_color(),lw=2,marker=l.get_marker(),markevery=l.get_markevery(),ms=l.get_markersize(),mec='#fcfcfb',mew=1.5,zorder=l.get_zorder(),label=l.get_label())) for l in ax.get_lines()]
plt.close(fig); fig,(ax,az)=plt.subplots(1,2,figsize=(12.5,5.4),dpi=160,sharey=True,gridspec_kw=dict(width_ratios=(1.5,1))); fig.set_facecolor('#fcfcfb')
for a,x,ti in((ax,xm,'Quality factor at 0.3 µm against dose'),(az,1000,'First 1,000 mg/m²')):
    a.set_facecolor('#fcfcfb'); [a.plot(u,w,**k) for u,w,k in lines]
    a.set(xlim=(-.017*x,x),ylim=(0,105),xlabel='Aerosol reaching the filter (mg of PM2.5 per m²)'); a.set_title(ti,loc='left',color='#0b0b0b')
    a.grid(axis='y',color='#e6e5e1',lw=.8); a.set_yticks(range(0,101,20)); a.set_axisbelow(True); [a.spines[k].set_visible(False) for k in('top','right','left')]; a.tick_params(length=0,colors='#52514e')
ax.set_ylabel('Quality factor, % of starting value'); h,l=ax.get_legend_handles_labels(); fig.legend(h,l,frameon=False,loc='lower center',ncol=2); fig.tight_layout(rect=(0,.17,1,1)); fig.savefig('qf_vs_dose.png')
# same data, log dose axis; the 100% starting points at zero dose can't be shown on it
fig,ax=plt.subplots(figsize=(8,5.8),dpi=160); fig.set_facecolor('#fcfcfb'); ax.set_facecolor('#fcfcfb')
for u,w,k in lines:
    q=[(x,y) for x,y in zip(u,w) if x>2]; k=dict(k); k['markevery']=[len(q)-1] if k['markevery']==[1] else None
    ax.plot(*zip(*q),**k)
ax.set_xscale('log'); ax.set(xlim=(40,12000),ylim=(0,105),xlabel='Aerosol reaching the filter (mg of PM2.5 per m², log scale)',ylabel='Quality factor, % of starting value'); ax.set_title('Quality factor at 0.3 µm against dose',loc='left',color='#0b0b0b')
T=[50,100,200,500,1000,2000,5000,10000]; ax.set_xticks(T,[f'{x:,}' for x in T]); ax.minorticks_off(); ax.set_yticks(range(0,101,20))
ax.grid(axis='y',color='#e6e5e1',lw=.8); ax.set_axisbelow(True); [ax.spines[k].set_visible(False) for k in('top','right','left')]; ax.tick_params(length=0,colors='#52514e')
h,l=ax.get_legend_handles_labels(); fig.legend(h,l,frameon=False,loc='lower left',bbox_to_anchor=(.08,0)); fig.tight_layout(rect=(0,.24,1,1)); fig.savefig('qf_vs_dose_log.png')
