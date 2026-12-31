"""log PF = k x pressure^-n (or speed^-n): n for each piece, then pooled with a separate k per piece."""
import csv,numpy as np
import warnings; warnings.filterwarnings("ignore")
R=list(csv.DictReader(open('sweeps.csv',encoding='utf-8'))); G={}
for r in R: G.setdefault((r['material'],r['state'],r['piece']),[]).append((float(r['pressure_pa']),float(r['speed_cm_s']),float(r['log_pf'])))
def pool(gs,c,lo=0,hi=1e9):
    X=[];Y=[]
    for g in gs:
        q=[(np.log(a[c]),np.log(a[2])) for a in g if lo<=a[0]<=hi]
        if len(q)>1: x,y=np.array(q).T; X+=list(x-x.mean()); Y+=list(y-y.mean())
    X,Y=np.array(X),np.array(Y); n=-(X@Y)/(X@X); return n,np.std(Y+n*X),len(X)
for k,g in G.items(): print('%-6s %-16s %-20s n(P) %.3f  n(v) %.3f  '%(*k,pool([g],0)[0],pool([g],1)[0]),' '.join('%.0f Pa %.1f cm/s: %.2f;'%a for a in g))
print()
for mat in('BFE99','TEDA'):
    fr=[g for k,g in G.items() if k[0]==mat and k[1]=='fresh']
    for lo,hi in((0,1e9),(0,18),(17,1e9)):
        try: a,b=pool(fr,0,lo,hi),pool(fr,1,lo,hi); print(mat,'fresh, smoke, %g-%g Pa: %d pieces, log PF ~ P^-%.3f, v^-%.3f; scatter %.1f%% of log PF (%d points)'%(lo,hi,len(fr),a[0],b[0],100*a[1],a[2]))
        except Exception as e: pass
allf=[g for k,g in G.items() if k[1]=='fresh']; print('both, v, above 17 Pa: %.3f scatter %.3f'%pool(allf,1,17)[:2]); print('both, P, above 17 Pa: %.3f scatter %.3f'%pool(allf,0,17)[:2])
print('discharged BFE99: n(v) %.3f'%pool([g for k,g in G.items() if k[1]=='discharged'],1)[0])
