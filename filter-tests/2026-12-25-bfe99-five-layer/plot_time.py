import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
import model as m
plt.rcParams.update({'font.family':'Segoe UI','font.size':11})
F,x=plt.subplots(figsize=(8,5),dpi=160)
for i,(c,k) in enumerate(zip(('#2a78d6','#eb6834','#1baf7a','#4a3aa7','#e87ba4'),'osD^v')):
    y=[100,100*m.M[9][i],100*m.M[27][i]]; print(i+1,[round(v,1) for v in y])
    x.plot([0,9,27],y,'-',marker=k,color=c,lw=2,ms=8,mec='white',mew=1.2,label=f'Layer {i+1}'+{0:' (front)',4:' (back)'}.get(i,''),clip_on=False,zorder=3)
x.set_xlim(0,28); x.set_xticks([0,3,6,9,12,15,18,21,24,27]); x.set_ylim(0,112); x.set_yticks(range(0,101,20))
x.set_xlabel('Minutes of smoke'); x.set_ylabel('Percentage of starting QF (0.3 µm, 5 V)')
x.grid(axis='y',color='#e6e6e6',lw=.8); x.set_axisbelow(True)
for s in('top','right'): x.spines[s].set_visible(False)
x.set_title('QF of each layer over time in smoke',loc='left',fontsize=13,fontweight='bold')
x.legend(frameon=False,loc='lower left'); F.tight_layout(); F.savefig('qf_vs_time.png')
