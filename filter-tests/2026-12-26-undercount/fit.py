"""Bare counter 142 next to counter 141 behind PTFE with a small hole, incense raised and lowered (the tester, 26 Dec).
pairs.csv 16:15-16:28, pairs2.csv 16:36-16:51 (much heavier smoke; tape off by 16:51:24).
Models: displayed = n/(1+tau n) or n exp(-tau n), n = real count = ratio x covered count (covered corrected with the same tau)."""
import csv,numpy as np
SKIP={'16:37:24','16:47:24'}            # first minute after the smoke fell by more than 10x: off by +35% and -19%, opposite ways
def load(f): return list(csv.DictReader(open(f)))
A=load('pairs.csv'); B=load('pairs2.csv'); USE=[r for r in A+B if float(r['covered03'])<5e5 and r['time_bare'] not in SKIP]
arr=lambda R,k:np.array([float(r[k]) for r in R])/1e6
non=lambda c,r,t:np.log((lambda n:n/(1+t*n))(r*c/(1-t*c)))
if __name__=='__main__':
    from scipy.optimize import curve_fit,brentq
    inv=lambda m,t:brentq(lambda n:n*np.exp(-t*n)-m,0,1/t) if m<1/(np.e*t) else 1/t
    par=lambda c,r,t:np.log((lambda n:n*np.exp(-t*n))(r*np.array([inv(x,t) for x in c])))
    for lab,R in(('first run',A),('both runs',USE)):
        m,c=arr(R,'bare03'),arr(R,'covered03')
        for l2,f,p in(('n/(1+tn)',non,(22,.4)),('n exp(-tn)',par,(20,.2))):
            k,cv=curve_fit(f,c,np.log(m),p); e=np.log(m)-f(c,*k); print(lab,l2,'ratio %.1f+-%.1f tau %.3f+-%.3f per M/L, scatter %.1f%%, n=%d'%(k[0],cv[0,0]**.5,k[1],cv[1,1]**.5,100*np.std(e,ddof=2),len(m)))
            if l2=='n/(1+tn)': print('   residual %',dict(zip([r['time_bare'][:5] for r in R],np.round(100*e).astype(int).tolist())))
    t=.43; print('real/displayed:',{d:round(1/(1-t*d),2) for d in(.2,.5,.8,1,1.2,1.36,1.6,1.85)})
    R=[r for r in USE if float(r['bare03'])<1.7e6]; k,cv=np.polyfit(arr(R,'bare03'),np.log(arr(R,'bare05')/arr(R,'covered05')),1,cov=True); print('0.5 um: ln ratio slope %.3f+-%.3f per M/L displayed 0.3 um'%(k[0],cv[0,0]**.5))
    print('beyond the peak: covered (real ~M/L by the fit), bare displayed, bare 1.0/0.3')
    for r in B:
        c=float(r['covered03'])/1e6
        if c>.5 and r['time_bare']<'16:51': print('  ',r['time_bare'],'%.2f (%.0f) %.2f %.2f'%(c,22.8*c/(1-t*c),float(r['bare03'])/1e6,float(r['bare1'])/float(r['bare03'])))
