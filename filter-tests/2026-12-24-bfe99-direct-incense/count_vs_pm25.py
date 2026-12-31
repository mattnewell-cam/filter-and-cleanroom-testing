"""Inlet from PM2.5 throughout (as exposure.py), or from the 0.3 um count where it is at or below 500,000/L (the tester), PM2.5 above.
Which gives a smoother QF-against-dose curve? The curve in use (curve_counts.csv) takes every sweep inlet from counts, no PM2.5 (the tester, 26 Dec), corrected with the
calibration of 26 Dec (../2026-12-26-undercount), also used for sample 8. curve_counts.csv gives the dose in mg/m2 of PM2.5 (the tester's unit for loading) and in 0.3 um particles."""
import io,contextlib,math
import numpy as np
from scipy.optimize import curve_fit
src=open('exposure.py',encoding='utf8').read().rsplit('table()',1)[0]
LIM={'PM2.5 throughout':0,'count to 500k, PM2.5 above':5e5,'count throughout':1e9,'count, corrected above 600k':'ramp','count, calibrated':'calibrated'}
T=lambda n:n/(1-4.30e-7*n)          # calibrated undercount, ../2026-12-26-undercount
def run(lim):
    g={'T':T if lim=='calibrated' else (lambda n:n)}
    s2=src.replace("def C(r): return","def C(r):\n    n=float(r['c03'])\n    if LIMIT=='calibrated': return T(n)\n    if LIMIT=='ramp': return n*(1+.2*min(max((n-6e5)/2e5,0),1))\n    if n<=LIMIT: return n\n    return")
    for a in("[float(r['c03'])/inlet(","[(s(r['time']),float(r['c03'])) for r in csv","[[(s(r['time']),float(r['c03'])) for r in R","sum(float(r['c03']) for r in p)"):
        assert s2.count(a)==1,a; s2=s2.replace(a,a.replace("float(r['c03'])","T(float(r['c03']))"))
    g['LIMIT']=lim
    with contextlib.redirect_stdout(io.StringIO()): exec(s2,g)
    N=[0.]
    for i,(b,x,v) in enumerate(zip(g['bs'],g['X'],('5','10')+('5',)*8)):
        p0,p1=g['pen'](str(30*i),v),g['pen'](str(30*i+30),v); f=g['interp'](g['F'],b[len(b)//2][0])
        # speed on the pressure basis used for sample 8: 17.64 Pa / 6.1 at 5 V, 69.07 / 6.1 at 10 V
        N.append(N[-1]+(g['tz'](b)+x)*f*1e3/((p1-p0)/math.log(p1/p0) if p1!=p0 else p0)*{'5':.0289,'10':.113}[v])
    Y={v:np.array([-math.log(g['pen'](str(30*i),v)) for i in range(11)]) for v in('3','5','10')}
    return np.array(N)/1e10,Y,[f for _,f in g['F']]
def sweeps():
    """mg/m2 of room smoke taken in during each sweep (first to last outlet photo, each at its own speed), cumulative after the first, 'before' sweep."""
    import csv
    s=lambda t:sum(int(x)*y for x,y in zip(t.split(':'),(3600,60,1))); R=list(csv.DictReader(open('readings.csv'))); S={'3':.011,'5':.0289,'10':.113}
    I=sorted((s(r['time']),float(r['pm25'])) for r in R if r['counter']=='bare' and (r['where']=='inlet' or r['where'].startswith('side by side')) and r['pm25'] and float(r['pm25'])>100); t,p=zip(*I); o=[]
    for n in range(11):
        w=sorted((s(r['time']),r['volts']) for r in R if r['where']=='outlet' and r['burn_s_so_far']==str(30*n)); o.append(sum(np.interp((a[0]+b[0])/2,t,p)*(b[0]-a[0])*S[b[1]] for a,b in zip(w,w[1:]))/1e3)
    return np.concatenate([[0],np.cumsum(o[1:])])
curve=lambda x,a,c,d:a*(c+(1-c)*np.exp(-x/d))
if __name__=='__main__':
    for n,l in LIM.items():
        x,Y,F=run(l); print(n); print('  dose, 1e10/m2',[round(q,1) for q in x]); print('  PTFE ratio',[round(f,1) for f in F],'spread %.1f%%'%(100*np.std(F,ddof=1)/np.mean(F)))
        for v,y in Y.items():
            k,_=curve_fit(curve,x,y,p0=(y[0],.4,60),maxfev=20000); r=100*(y-curve(x,*k))/y[0]
            print(f'  {v:>2} V P%',[float('%.3g'%(100*math.exp(-q))) for q in y],'| QF kept %',[round(100*q/y[0]) for q in y],'| scatter about smooth curve %.1f points, rises %d'%(math.sqrt((r**2).sum()/(len(r)-3)),sum(np.diff(y)>0)))
    x,Y,_=run('calibrated'); mg=np.concatenate([[0],np.cumsum(np.diff(x)*np.array([5.55*.54e6/T(.54e6)]*8+[6.71*.486e6/T(.486e6)]*2))])      # 555 and 671 ug/m3 per M/L displayed (exposure.py), read at about 540,000 and 486,000/L, put on the true count
    sw=sweeps(); print('room smoke taken in during the sweeps, mg/m2, cumulative',np.round(sw,1))
    with open('curve_counts.csv','w',newline='') as f:
        f.write('dose_mg_per_m2,dose_1e10_per_m2,qf_kept_3V,qf_kept_5V,qf_kept_10V,dose_with_sweeps_mg_per_m2\n')
        for i,d in enumerate(x): f.write(f"{mg[i]:.0f},{d:.2f},"+','.join(f'{Y[v][i]/Y[v][0]:.4f}' for v in('3','5','10'))+f',{mg[i]+sw[i]:.0f}\n')
