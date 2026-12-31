"""QF kept against smoke dose: sample 8 at 6 V next to BFE99 at 5 V. Rerun after each burst."""
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): exec(open('loading.py',encoding='utf8').read())
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
plt.rcParams['font.family']='Segoe UI'; xm=max(B[-1][0],D)*1.04
fig,ax=plt.subplots(figsize=(8,5),dpi=160); fig.set_facecolor('#fcfcfb'); ax.set_facecolor('#fcfcfb')
for S,c,mk,n in((B,'#f47230','s','BFE99 25 g/m², 5 V'),(PTS,'#257de0','o','TEDA P3 30 g/m² (sample 8), 6 V')):
    ax.plot([d for d,_ in S],[100*q for _,q in S],color=c,lw=2,marker=mk,ms=8,mec='#fcfcfb',mew=1.5,label=n)
ax.set(xlim=(-.017*xm,xm),ylim=(0,105),xlabel='Smoke reaching the filter (mg of PM2.5 per m²)',ylabel='Quality factor, % of starting value')
ax.set_title('Quality factor at 0.3 µm against smoke dose',loc='left',color='#0b0b0b')
ax.grid(axis='y',color='#e6e5e1',lw=.8); ax.set_yticks(range(0,101,20)); ax.set_axisbelow(True); [ax.spines[k].set_visible(False) for k in('top','right','left')]
ax.tick_params(length=0,colors='#52514e'); ax.legend(frameon=False,loc='lower left'); fig.tight_layout(); fig.savefig('qf_vs_dose.png')
