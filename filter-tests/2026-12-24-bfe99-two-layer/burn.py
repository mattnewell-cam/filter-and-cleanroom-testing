"""Stack before/after the burn (0.3 um) and smoke dose on the front layer. Inlet: counter 141's log x 0.947.
Dose as in ../2026-12-24-bfe99-direct-incense/exposure.py: outlet / penetration x velocity, ln(penetration) linear in dose."""
import csv,math
s=lambda t:sum(int(x)*y for x,y in zip(t.split(':'),(3600,60,1)))
L=[(s(r[1]),float(r[5]),float(r[2])) for r in list(csv.reader(open('temtop_141_24dec.csv',encoding='utf-8-sig')))[1:]]
def inlet(t,k=1):
    for a,b in zip(L,L[1:]):
        if a[0]<=t<=b[0]: return a[k]+(b[k]-a[k])*(t-a[0])/(b[0]-a[0])
S=list(csv.DictReader(open('stack.csv'))); mean=lambda g:sum(g)/len(g)
p0=mean([float(r['c03']) for r in S if r['stage']=='fresh' and r['where']=='outlet'])/396089/.947
A=[r for r in S if r['stage']=='after burn']
p1=mean([float(r['c03'])/inlet(s(r['time']))/.947 for r in A]); n=sum(float(r['c03']) for r in A)/30
print('fresh %.3f%%, after %.3f%% (+-%.0f%% counting), x%.1f'%(100*p0,100*p1,100/math.sqrt(n),p1/p0))
print('after, inlet from PM2.5/671: %.3f%%'%(100*mean([float(r['c03'])/(inlet(s(r['time']),2)/671*1e6) for r in A])))
B=[(s(r['time']),float(r['c03'])) for r in csv.DictReader(open('burn.csv'))]
c=sum((b[0]-a[0])*(a[1]+b[1])/2 for a,b in zip(B,B[1:])); m=(p1-p0)/math.log(p1/p0)
print('%d s, mean outlet %.0f/L, mean pen %.3f%%'%(B[-1][0]-B[0][0],c/(B[-1][0]-B[0][0]),100*m))
for K in(520,555,671): print('ug/m3 per M/L',K,'dose %.0f mg/m2'%(c*1e3/m*.030*K*1e-12))
