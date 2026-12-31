"""Penetration at 1.0 um from the same readings. Side-by-side 142/141 at 1 um: 0.788 (23 Dec), 0.875 (24 Dec 11:47)."""
import csv
s=lambda t:sum(int(x)*y for x,y in zip(t.split(':'),(3600,60,1)))
I=[(s(r[1]),float(r[7])) for r in list(csv.reader(open('inlet_temtop_142.csv',encoding='utf8')))[1:]]
def inlet(t):
    for a,b in zip(I,I[1:]):
        if a[0]<=t<=b[0]:
            if b[0]-a[0]>360: return min((a,b),key=lambda r:abs(r[0]-t))[1]
            return a[1]+(b[1]-a[1])*(t-a[0])/(b[0]-a[0])
    return I[-1][1]
R=[r for r in csv.DictReader(open('outlet_readings.csv')) if r['extra_baffle']=='0']
for ae in('room','incense','discharged'):
    for v in('3','5','10'):
        P=[]
        for sm in '123':
            g=[r for r in R if (r['aerosol'],r['sample'],r['volts'])==(ae,sm,v)]
            o=sum(float(r['c10']) for r in g)/len(g); i=sum(inlet(s(r['time'])) for r in g)/len(g); P.append(o/i)
            print(ae,v,'V sample',sm,'n',len(g),'out %.0f in %.0f pen %.2f%% (0.788) %.2f%% (0.875)'%(o,i,78.8*o/i,87.5*o/i))
        a=sum(P)/3; print('   mean %.2f%% PF %s | %.2f%% with 0.875'%(78.8*a,'%.1f'%(1/.788/a) if a else 'none',87.5*a))
