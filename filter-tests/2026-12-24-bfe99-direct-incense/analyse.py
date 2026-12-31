"""SUPERSEDED by count_vs_pm25.py, which corrects for undercounting; this uses the counts as displayed.
Bare counter at both inlet and outlet, so no counter-to-counter correction. Inlet interpolated in time."""
import csv,math
s=lambda t:sum(int(x)*y for x,y in zip(t.split(':'),(3600,60,1)))
R=list(csv.DictReader(open('readings.csv'))); I=[(s(r['time']),float(r['c03'])) for r in R if r['where']=='inlet']
def inlet(t):
    for a,b in zip(I,I[1:]):
        if a[0]<=t<=b[0]: return a[1]+(b[1]-a[1])*(t-a[0])/(b[0]-a[0])
    return I[-1][1]
sb={c:sum(float(r['c03']) for r in R if r['where']=='side by side' and r['counter']==c)/2 for c in('bare','ptfe')}
f=sb['bare']/sb['ptfe']; print('PTFE dilution %.1f'%f)
print('burn outlet, true M/L',[round(float(r['c03'])*f/1e6,2) for r in R if r['where']=='burn'])
end={'3':.33617,'5':.39838,'10':.38041}   # discharged with isopropyl alcohol, small-holder run
P={}
for b in sorted({r['burn_s_so_far'] for r in R if r['where']=='outlet'},key=int):
    for v in('3','5','10'):
        g=[r for r in R if r['where']=='outlet' and r['burn_s_so_far']==b and r['volts']==v]
        p=[float(r['c03'])/inlet(s(r['time'])) for r in g]; m=sum(p)/len(p); P[b,v]=m
        fr='' if b=='0' else ' x%.2f, %.0f%% of the way (log scale) to discharged'%(m/P['0',v],100*math.log(m/P['0',v])/math.log(end[v]/P['0',v]))
        print(b,'s',v,'V %.3f%% PF %.1f spread %.0f%%'%(100*m,1/m,100*(max(p)-min(p))/m)+fr)
