"""Second fill: small bag, 47 x 49.7 cm flat. Same net-air sum as resistance.py: flow through the filter minus the bag's leak,
with the steady end counting as zero. Volume from the project's own flat-bag formula, V = W^2 L/pi - 0.112 W^3 (fitted to the Oct 2026 simulations; W the shorter side)."""
import csv,math,statistics as st
from datetime import datetime
D=[(datetime.fromisoformat(r['time']),float(r['pressure_pa'])) for r in csv.DictReader(open('bag_fill_small.csv'))]
h=lambda a:datetime(2026,12,24,*map(int,a.split(':')))
avg=lambda a,b:st.mean(p for t,p in D if h(a)<=t<=h(b))
def vol(w,l): w,l=min(w,l),max(w,l); return (w*w*l/math.pi-.112*w**3)/1000
if __name__=='__main__':
    print('sec by sec at the start',*('%s:%.1f'%(s,avg('21:19:%02d'%s,'21:19:%02d'%(s+1))) for s in range(8,32)))
    print('and at the end',*('%s:%.1f'%(s,avg('21:22:%02d'%s,'21:22:%02d'%(s+1))) for s in range(40,59)))
    print('zero before %.2f, after %.2f'%(avg('21:18:50','21:19:10'),avg('21:24:40','21:24:55')))
    V=vol(47,49.7); print('volume %.1f L'%V)
    end=avg('21:22:42','21:22:52')
    for name,a in(('19:18','21:19:18'),('19:22','21:19:22')):
        off='21:22:56'; q=[(t,p) for t,p in D if h(a)<=t<=h(off)]
        dt=[(y[0]-x[0]).total_seconds() for x,y in zip(q,q[1:])]; P=[(x[1]+y[1])/2 for x,y in zip(q,q[1:])]
        raw=sum(d*p for d,p in zip(dt,P)); drop=h('21:22:10'); free=avg('21:21:50','21:22:10')
        for n in(.5,1):
            net=sum(d*(p-(end*(max(0,free-p)/(free-end))**n if x[0]>drop else 0)) for d,p,x in zip(dt,P,q))
            print('start',name,'steady end %.1f'%end,'n',n,'raw %.0f net %.0f Pa s -> %.2f Pa per cm/s'%(raw,net,43.0*net/(V*1000)))
        print('to the drop only %.2f'%(43.0*sum(d*p for d,p,x in zip(dt,P,q) if x[0]<=drop)/(V*1000)))
    print('volume that would match the first fill (7.9): %.1f L'%(43.0*net/7.9/1000))
