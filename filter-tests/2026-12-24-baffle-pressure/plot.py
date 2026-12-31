"""Pressure against fan voltage (2-15 V, 1 V steps), double baffle on then off. Steps picked by hand from the 10 Hz log."""
import csv,statistics as st
from datetime import datetime
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
R=list(csv.DictReader(open('pressure_2026-12-24_200439.csv'))); T0=datetime.fromisoformat(R[0]['time'])
D=[((datetime.fromisoformat(r['time'])-T0).total_seconds(),-float(r['pressure_pa'])) for r in R]
ON=[(56,72),(78,84),(88,97),(102,107),(114,120),(125,129),(134,139),(144,149),(154,159),(164,170),(175,180),(185,190),(194,200),(203,209)]
OFF=[(220,242),(248,258),(262,265.5),(269.5,272),(275,278.5),(281.5,284.5),(287.5,290.3),(293,297),(300,304.5),(307,311),(313.5,317),(319.5,323),(325.5,329),(332,338)]
def lev(W): return [(st.mean(v),st.stdev(v),len(v)) for v in ([p for t,p in D if a<=t<=b] for a,b in W)]
A,B=lev(ON),lev(OFF); V=list(range(2,16))
with open('steps.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['volts','baffle_on_pa','sd','baffle_off_pa','sd'])
    for v,a,b in zip(V,A,B): w.writerow([v]+['%.2f'%x for x in(a[0],a[1],b[0],b[1])]); print(v,'%.2f %.2f  off/on %.2f  P/V2 %.3f %.3f'%(a[0],b[0],b[0]/a[0],a[0]/v/v,b[0]/v/v))
plt.rcParams.update({'font.family':'Segoe UI','font.size':12,'axes.spines.top':False,'axes.spines.right':False,'axes.edgecolor':'#999','text.color':'#222','axes.labelcolor':'#444','xtick.color':'#444','ytick.color':'#444'})
fig,(x,y)=plt.subplots(2,1,figsize=(9,9.5),height_ratios=[3,2],sharex=True,layout='constrained',facecolor='white')
x.plot(V,[a[0] for a in A],'-o',color='#2a78d6',lw=2,ms=8,mec='white',mew=1.5,label='Double baffle on'); x.plot(V,[b[0] for b in B],'-o',color='#eb6834',lw=2,ms=8,mec='white',mew=1.5,label='Baffle off')
x.set_ylabel('Pressure (Pa)'); x.set_ylim(0); x.legend(frameon=False,loc='upper left'); x.set_title('Pressure at each fan voltage',loc='left',weight='bold')
y.axhline(0,color='#999',lw=1); y.plot(V,[b[0]-a[0] for a,b in zip(A,B)],'-o',color='#555',lw=2,ms=8,mec='white',mew=1.5)
y.set_ylabel('Change in pressure (Pa)'); y.set_title('What taking the baffle off changes',loc='left',weight='bold'); y.set_xlabel('Fan voltage (V)'); y.set_xticks(V)
for a in(x,y): a.grid(axis='y',color='#e6e6e6',lw=.8); a.set_axisbelow(True)
fig.savefig('baffle_pressure.png',dpi=130)
