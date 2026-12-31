"""QF kept at 50 Pa against dose on the front layer, both stacks. Doses 0, 830 (10 cm/s) and 0, 443, total (31 cm/s)."""
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): from after2b import Q,R1,tot
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
plt.rcParams['font.family']='Segoe UI'; fig,ax=plt.subplots(figsize=(8,5),dpi=160); fig.set_facecolor('#fcfcfb'); ax.set_facecolor('#fcfcfb')
S=[('Front layer, 31 cm/s','#f47230','o','-',[0,443,tot],[100,65.6,100*Q['2A','50']]),('Front layer, 10 cm/s','#257de0','s','-',[0,830],[100,100*R1['1A'][1]]),
   ('Back layer, 31 cm/s','#f47230','o','--',[0,443,tot],[100,96.1,100*Q['2B','50']]),('Back layer, 10 cm/s','#257de0','s','--',[0,830],[100,100*R1['1B'][1]])]
for n,c,m,l,x,y in S: ax.plot(x,y,color=c,ls=l,lw=2,marker=m,ms=8,mec=c if l=='-' else c,mfc=c if l=='-' else '#fcfcfb',mew=1.5,label=n)
ax.set(xlim=(-25,1500),ylim=(0,105),xlabel='Incense reaching the front layer (mg of PM2.5 per m²)',ylabel='Quality factor at 50 Pa, % of starting value'); ax.set_title('Sample 8, two layers: quality factor against dose at two air speeds',loc='left',color='#0b0b0b')
ax.grid(axis='y',color='#e6e5e1',lw=.8); ax.set_axisbelow(True); [ax.spines[k].set_visible(False) for k in('top','right','left')]; ax.tick_params(length=0,colors='#52514e'); ax.legend(frameon=False,loc='lower left'); fig.tight_layout(); fig.savefig('qf_vs_dose.png')
