"""log PF against speed and against pressure, single layers, 0.3 um. Symbol = material, colour = condition. Lines: power laws, pieces pooled, above 17 Pa for fresh."""
import csv,json,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
R=[(r['material'],r['state'],r['piece'],float(r['pressure_pa']),float(r['speed_cm_s']),float(r['log_pf'])) for r in csv.DictReader(open('sweeps.csv',encoding='utf-8'))]
C=[('BFE99, fresh','s','#257de0',lambda r:r[0]=='BFE99' and r[1]=='fresh'),('BFE99, 1,908 mg/m² of incense','s','#f47230',lambda r:r[1]=='burst 10'),('BFE99, discharged with alcohol','s','#8a8984',lambda r:r[0]=='BFE99' and r[1]=='discharged'),
   ('TEDA P3, fresh','o','#257de0',lambda r:r[0]=='TEDA' and r[1]=='fresh'),('TEDA P3, 1,428 mg/m² of incense','o','#f47230',lambda r:r[1]=='1,428 mg/m2' and r[2]=='2A')]
def fit(q,c,lo):
    g={}; [g.setdefault(r[2],[]).append((np.log(r[c]),np.log(r[5]))) for r in q if r[3]>=lo]; X=[];Y=[];K=[]
    for v in g.values(): x,y=np.array(v).T; X+=list(x-x.mean()); Y+=list(y-y.mean()); K.append((x.mean(),y.mean()))
    n=-(np.array(X)@np.array(Y))/(np.array(X)@np.array(X)); k=np.exp(np.mean([y+n*x for x,y in K])); xs=[np.exp(a) for v in g.values() for a,_ in v]; return n,k,min(xs),max(xs)
plt.rcParams['font.family']='Segoe UI'; fig,ax=plt.subplots(1,2,figsize=(12.5,5.6),dpi=160,sharey=True); fig.set_facecolor('#fcfcfb'); J={}
for a,c,xl,xt in((ax[0],4,'Air speed (cm/s)',[1,2,5,10,20,30]),(ax[1],3,'Pressure across the layer (Pa)',[5,10,20,50,100,200])):
    a.set_facecolor('#fcfcfb'); a.set_xscale('log'); a.set_yscale('log')
    for l,m,col,f in C:
        q=[r for r in R if f(r)]; a.scatter([r[c] for r in q],[r[5] for r in q],marker=m,s=48,color=col,ec='#fcfcfb',lw=1,zorder=3,label=l); J.setdefault(l,[[r[4],r[3],r[5]] for r in q])
        if 'discharged' not in l: n,k,x0,x1=fit(q,c,17 if 'fresh' in l else 0); a.plot([x0,x1],[k*x0**-n,k*x1**-n],color=col,lw=2,zorder=2); print(xl,l,'n %.3f k %.2f, %.1f-%.1f'%(n,k,x0,x1))
    a.set_xticks(xt,map(str,xt)); a.set_yticks([.3,.5,1,2,3],['0.3','0.5','1','2','3']); a.minorticks_off(); a.set_ylim(.25,4); a.set_xlabel(xl+', log scale'); a.grid(axis='y',color='#e6e5e1',lw=.8); a.set_axisbelow(True); [a.spines[k].set_visible(False) for k in('top','right','left')]; a.tick_params(length=0,colors='#52514e')
ax[0].set_ylabel('Log PF at 0.3 µm, log scale'); ax[0].set_title('Against speed',loc='left'); ax[1].set_title('Against pressure',loc='left'); h,l=ax[0].get_legend_handles_labels(); fig.legend(h,l,frameon=False,loc='lower center',ncol=3); fig.tight_layout(rect=(0,.12,1,1)); fig.savefig('logpf_vs_speed_and_pressure.png'); print(json.dumps(J,ensure_ascii=False))
