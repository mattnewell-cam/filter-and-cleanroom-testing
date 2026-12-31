"""QF kept by each layer against ESTIMATED smoke dose at the front layer (mg/m2 of PM2.5), in place of minutes.
Nothing measured the smoke at the fan inlet during these burns, so the dose is the mean of two estimates:
 a) minutes x the average dose rate of the single-piece bursts (sample 4, 24 Dec; sample 8, 26 Dec), same 60 mm holder, incense at the fan inlet
 b) the dose at which the single BFE99 piece had lost as much QF as layer 1 did"""
import csv,io,contextlib
from math import log
import after as a
T=a.q.H.parent; s=a.q.s
rows=lambda f:list(csv.DictReader(open(f,encoding='utf8')))
B=[(float(r['dose_mg_per_m2']),float(r['qf_kept_5V'])) for r in rows(T/'2026-12-24-bfe99-direct-incense'/'curve_counts.csv')]
def secs(d,n,f=None):
    t=[s(r['time']) for r in (rows(T/d/f'burst{n}.csv') if f is None else f)]; return t[-1]-t[0]
b1=[r for r in rows(T/'2026-12-24-bfe99-direct-incense'/'readings.csv') if r['where']=='burn']
s4=[secs('',1,b1)]+[secs('2026-12-24-bfe99-direct-incense',n) for n in range(2,11)]; d4=[y[0]-x[0] for x,y in zip(B,B[1:])]
s8=[secs('2026-12-26-sample8-teda-p3',n) for n in range(1,8)]; s8[6]-=240                                     # 02:21:17-02:25:17, incense out
d8=[69,115,142,111,261,248,668]                                                                               # loading.py
rate=60*(sum(d4)+sum(d8))/(sum(s4)+sum(s8))
P0=a.pen('pretest_2.csv',1); K={m:[log(a.pen(f,1)[f'new {i}'])/log(P0[f'new {i}']) for i in range(1,6)] for f,m in(('after_1.csv',9),('after_2.csv',27))}
need=lambda q:next(x[0]+(y[0]-x[0])*(x[1]-q)/(x[1]-y[1]) for x,y in zip(B,B[1:]) if x[1]>=q>=y[1])
E={m:(m*rate,need(K[m][0])) for m in K}; D={m:sum(e)/2 for m,e in E.items()}
if __name__=='__main__':
    print('mg/m2 a minute: sample 4 %.0f, sample 8 %.0f, together %.0f'%(60*sum(d4)/sum(s4),60*sum(d8)/sum(s8),rate))
    print('per burst',[round(60*x/y) for x,y in zip(d4+d8,s4+s8)])
    for m in E: print(m,'min: by burn rate %.0f, by layer 1 loss %.0f, used %.0f'%(*E[m],D[m]),[round(100*k,1) for k in K[m]])
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    plt.rcParams['font.family']='Segoe UI'; fig,ax=plt.subplots(figsize=(8,5),dpi=160); fig.set_facecolor('#fcfcfb'); ax.set_facecolor('#fcfcfb'); xm=1908*1.04
    for i,(c,k) in enumerate(zip(('#2a78d6','#eb6834','#1baf7a','#4a3aa7','#e87ba4'),'osD^v')):
        ax.plot([0,D[9],D[27]],[100,100*K[9][i],100*K[27][i]],color=c,lw=2,marker=k,ms=8,mec='#fcfcfb',mew=1.5,label=f'Layer {i+1}'+{0:' (front)',4:' (back)'}.get(i,''))
    ax.set(xlim=(-.017*xm,xm),ylim=(0,112),xlabel='Estimated smoke reaching the front layer (mg of PM2.5 per m²)',ylabel='Quality factor, % of starting value')
    ax.set_title('Quality factor of each layer at 0.3 µm against smoke dose (BFE99 25 g/m², 5 V)',loc='left',color='#0b0b0b')
    ax.grid(axis='y',color='#e6e5e1',lw=.8); ax.set_yticks(range(0,101,20)); ax.set_axisbelow(True); [ax.spines[k].set_visible(False) for k in('top','right','left')]
    ax.tick_params(length=0,colors='#52514e'); ax.legend(frameon=False,loc='lower left'); fig.tight_layout(); fig.savefig('qf_vs_dose.png')
