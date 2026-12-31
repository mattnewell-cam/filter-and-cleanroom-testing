"""Penetration at 0.3 um after each burst, and PM2.5 reaching the filter per m2.
Inlet 0.3 um count = PM2.5/555 throughout (the tester's preferred method).
Dose: outlet 0.3 um (PTFE counter x factor) / penetration x face velocity, with ln(penetration) rising linearly with dose
within a burst between the sweeps before and after. 60 mm holder."""
import csv,math
s=lambda t:sum(int(x)*y for x,y in zip(t.split(':'),(3600,60,1)))
R=list(csv.DictReader(open('readings.csv'))); V={'5':.030,'10':.115}; K=555
K9=671   # new stick from burst 9: 669, 673, 696 ug/m3 per M/L at 478,000-491,000/L
def C(r): return float(r['pm25'])/(K9 if s(r['time'])>s('17:34:00') else K)*1e6
I=sorted((s(r['time']),C(r)) for r in R if r['where']=='inlet' or (r['where'] in('side by side 4','side by side 5','side by side 6','side by side 8') and r['counter']=='bare'))   # side-by-sides stand in for the inlet before the sweeps after bursts 6 to 8
def interp(D,t):
    for a,b in zip(D,D[1:]):
        if a[0]<=t<=b[0]: return a[1]+(b[1]-a[1])*(t-a[0])/(b[0]-a[0])
    return D[-1][1]
def inlet(t):
    return interp(I,t)
def pen(b,v):
    g=[float(r['c03'])/inlet(s(r['time'])) for r in R if r['where']=='outlet' and r['burn_s_so_far']==b and r['volts']==v]; return sum(g)/len(g)
F=[]
for n in('side by side','side by side 2','side by side 3','side by side 4','side by side 5','side by side 6','side by side 7','side by side 8'):
    b=[r for r in R if r['where']==n and r['counter']=='bare']; p=[r for r in R if r['where']==n and r['counter']=='ptfe']
    F.append((s(b[0]['time']),sum(map(C,b))/sum(float(r['c03']) for r in p)))
print('PTFE factor',[round(f,1) for _,f in F])
L=lambda f:[(s(r['time']),float(r['c03'])) for r in csv.DictReader(open(f))]
bs=[[(s(r['time']),float(r['c03'])) for r in R if r['where']=='burn']]+[L('burst%d.csv'%i) for i in range(2,11)]
tz=lambda D:sum((b[0]-a[0])*(a[1]+b[1])/2 for a,b in zip(D,D[1:]))
end=lambda D:D[-1][1]*(D[-1][0]-D[-2][0])/math.log(D[-2][1]/D[-1][1])
fall=[d for d in bs[2] if d[0]>=s('15:02:44')]
X=[(tz(fall)+end(fall))*bs[0][-1][1]/fall[0][1]]+[end(b) for b in bs[1:]]   # burst 1's tail copies burst 3's sharp fall
def table():
    M=0; D=[]
    for i,(b,x,v) in enumerate(zip(bs,X,('5','10')+('5',)*8)):
        p0,p1=pen(str(30*i),v),pen(str(30*i+30),v); f=interp(F,b[len(b)//2][0])
        # d(dose)=c/p, ln p linear in dose  ->  integral of c = P(D)  -> mean p = (p1-p0)/ln(p1/p0)
        m=(p1-p0)/math.log(p1/p0); d=(tz(b)+x)*f*1e3/m*V[v]*(K9 if i>=8 else K)*1e-12; M+=d; D.append(M)
        print('burst',i+1,v,'V F %.1f, %d s, %.0f mg/m2, total %.0f'%(f,b[-1][0]-b[0][0],d,M))
    for v in('3','5','10'):
        P=[pen(str(30*i),v) for i in range(11)]; print(v,'V',' '.join('%.3g%%'%(100*p) for p in P),'| ln ratio per 100 mg, cumulative',['%.2f'%(100*math.log(p/P[0])/m) for p,m in zip(P[1:],D)],'| last burst alone %.2f'%(100*math.log(P[10]/P[9])/(D[9]-D[8])))
table()
