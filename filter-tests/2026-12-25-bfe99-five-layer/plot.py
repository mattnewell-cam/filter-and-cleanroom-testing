import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from scipy.optimize import curve_fit,brentq
import model as m
V={9:[],27:[]}
for g,s in((m.exp_,(.4,500)),(m.hyp,(1000,1))):
    c,_=curve_fit(g,m.d,m.k,s); f=lambda x:g(x,*c); r=m.predict(f)
    for t in V: V[t].append(100*r[t][1])
    V[27].append(100*m.run(f,3*r[9][0])[0])
    # two-layer test, 24 Dec, 5 V: A 2.6 -> 11.8 %, B 2.2 -> 4.4 %
    A,B=.026,.022; D=brentq(lambda x:f(x)-np.log(.118)/np.log(A),1,1e5); x=y=0
    for _ in range(4000): h=D/4000; y+=h*A**f(x); x+=h
    print(g.__name__,'two-layer test, B: model %.0f%%, measured %.0f%%'%(100*f(y),100*np.log(.044)/np.log(B)))
for t in V: print(t,'min model range',np.round(np.min(V[t],0),1),np.round(np.max(V[t],0),1))
plt.rcParams.update({'font.family':'Segoe UI','font.size':11})
F,x=plt.subplots(figsize=(8,5),dpi=160); L=range(1,6)
for t,c in((9,'#2a78d6'),(27,'#eb6834')):
    x.fill_between(L,np.min(V[t],0),np.max(V[t],0),color=c,alpha=.22,lw=0)
    x.plot(L,np.mean(V[t],0),'--',color=c,lw=1.6,label=f'Predicted from 0.3 µm count, {t} min')
    x.plot(L,100*np.array(m.M[t]),'-o',color=c,lw=2,ms=8,mec='white',mew=1.5,label=f'Measured, {t} min')
x.set_xticks(L); x.set_xlabel('Layer (1 = front)'); x.set_ylabel('QF kept at 5 V, 0.3 µm (%)'); x.set_ylim(0,115); x.set_yticks(range(0,101,20))
x.grid(axis='y',color='#e6e6e6',lw=.8); x.set_axisbelow(True)
for s in('top','right'): x.spines[s].set_visible(False)
x.set_title('QF kept by each layer after 9 and 27 minutes of smoke',loc='left',fontsize=13,fontweight='bold')
x.legend(frameon=False,loc='lower right'); F.tight_layout(); F.savefig('qf_kept_by_layer.png')
