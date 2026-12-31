"""Every reading with the hole covered, log scale: as plot.py plus 16:41-16:46, when the covered counter was over 1 million/L."""
import numpy as np
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from fit import A,B,arr
R0,T=22.8,.43; real=lambda R:R0*arr(R,'covered03')/(1-T*arr(R,'covered03'))
B=[r for r in B if r['time_bare']<'16:51']; H=[r for r in B if float(r['covered03'])>1e6]; B=[r for r in B if r not in H]
for r,n in zip(H,real(H)): print(r['time_bare'],'covered %.2fM, x22.8 with no correction %.0fM, corrected %.0fM, bare %.2fM'%(float(r['covered03'])/1e6,22.8*float(r['covered03'])/1e6,n,float(r['bare03'])/1e6))
plt.rcParams['font.family']='Segoe UI'; fig,ax=plt.subplots(figsize=(8,5),dpi=160); fig.set_facecolor('#fcfcfb'); ax.set_facecolor('#fcfcfb')
u=np.linspace(.2,1.87,400); k=dict(s=70,edgecolor='#fcfcfb',lw=1.5,zorder=3)
ax.scatter(arr(A,'bare03'),real(A),color='#257de0',label='First run',**k)
ax.scatter(arr(B,'bare03'),real(B),color='#1baf7a',marker='s',label='Second run',**k)
ax.scatter(arr(H,'bare03'),real(H),color='#4a3aa7',marker='D',label='Second run, covered counter over 1 million',**k)
ax.plot(u,u/(1-T*u),color='#f47230',lw=2,label='Fitted correction',zorder=2); ax.plot(u,u,color='#8a8984',lw=1.5,ls=(0,(4,3)),label='If the counter read correctly',zorder=1)
ax.set_yscale('log'); ax.set(xlim=(0,2.05),ylim=(.2,1500),xlabel='Displayed by the uncovered counter (million particles per litre)',ylabel='Real count (million particles per litre, log scale)')
ax.set_yticks([1,10,100]); ax.set_yticklabels(['1','10','100']); ax.minorticks_off()
ax.set_title('Real against displayed count, 0.3 µm, all readings',loc='left',color='#0b0b0b')
ax.grid(axis='y',color='#e6e5e1',lw=.8); ax.set_axisbelow(True); [ax.spines[s].set_visible(False) for s in('top','right','left')]
ax.tick_params(length=0,colors='#52514e'); ax.legend(frameon=False,loc='upper left'); fig.tight_layout(); fig.savefig('real_vs_displayed_all.png')
