"""Real count (covered counter 141 x 22.8, itself corrected) against what the uncovered counter 142 displayed. Fit: fit.py."""
import numpy as np
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from fit import A,B,SKIP,arr
R0,T=22.8,.43; real=lambda R:R0*arr(R,'covered03')/(1-T*arr(R,'covered03'))
B1=[r for r in B if float(r['covered03'])<5e5 and r['time_bare'] not in SKIP]; S=[r for r in B if r['time_bare'] in SKIP]
plt.rcParams['font.family']='Segoe UI'; fig,ax=plt.subplots(figsize=(8,5),dpi=160); fig.set_facecolor('#fcfcfb'); ax.set_facecolor('#fcfcfb')
u=np.linspace(0,1.88,300); k=dict(s=70,edgecolor='#fcfcfb',lw=1.5,zorder=3)
ax.scatter(arr(A,'bare03'),real(A),color='#257de0',label='First run',**k)
ax.scatter(arr(B1,'bare03'),real(B1),color='#1baf7a',marker='s',label='Second run',**k)
ax.scatter(arr(S,'bare03'),real(S),s=60,facecolor='none',edgecolor='#1baf7a',marker='s',lw=1.6,zorder=3,label='Second run, first minute after a big drop (not fitted)')
ax.plot(u,u/(1-T*u),color='#f47230',lw=2,label='Fitted correction',zorder=2); ax.plot(u,u,color='#8a8984',lw=1.5,ls=(0,(4,3)),label='If the counter read correctly',zorder=1)
ax.set(xlim=(0,2),ylim=(0,10.5),xlabel='Displayed by the uncovered counter (million particles per litre)',ylabel='Real count (million particles per litre)')
ax.set_title('Real against displayed count, 0.3 µm',loc='left',color='#0b0b0b')
ax.grid(axis='y',color='#e6e5e1',lw=.8); ax.set_axisbelow(True); [ax.spines[k].set_visible(False) for k in('top','right','left')]
ax.tick_params(length=0,colors='#52514e'); ax.legend(frameon=False,loc='upper left'); fig.tight_layout(); fig.savefig('real_vs_displayed.png')
