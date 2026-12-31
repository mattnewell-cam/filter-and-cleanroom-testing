"""10 V fill with the joint between the two cones taped, against the untaped 10 V fill, same sums."""
from fills import *
def go(nm,f,a,b,w,dr):
    q=[(t,p) for t,p in load(f) if h(a)<=t<=h(b) and p>12]; fr=st.mean(p for t,p in q if h(w[0])<=t<=h(w[1]))
    S=lambda g:sum((y[0]-x[0]).total_seconds()*((x[1]+y[1])/2-(g(max(0,fr-(x[1]+y[1])/2)) if x[0]>h(dr) else 0)) for x,y in zip(q,q[1:]))
    T=(q[-1][0]-q[0][0]).total_seconds(); raw=S(lambda d:0); net=S(lambda d:4.5*d**.64)
    print(nm,'%.0f s, loose %.1f Pa, Pa s raw %.0f net %.0f, R %.1f raw %.1f net, speed %.1f'%(T,fr,raw,net,A*raw/V/1000,A*net/V/1000,fr/(A*net/V/1000)))
if __name__=='__main__':
    go('untaped','pressure_10V_3p5V.csv','13:10:36','13:11:33',('13:10:45','13:11:10'),'13:11:16')
    go('taped to 13:50:48','pressure_10V_taped.csv','13:49:44','13:50:48',('13:49:56','13:50:33'),'13:50:36')
    go('taped to end','pressure_10V_taped.csv','13:49:44','13:50:54',('13:49:56','13:50:33'),'13:50:36')
    # same stopping point for both: first time the reading is a given amount below the loose-bag value for good
    for nm,f,a,b,fr in(('untaped','pressure_10V_3p5V.csv','13:10:36','13:11:40',283.8),('taped','pressure_10V_taped.csv','13:49:44','13:50:54',255.5)):
        q=[(t,p) for t,p in load(f) if h(a)<=t<=h(b) and p>3]; o=[]
        for d in(10,20,40):
            i=max(i for i,(t,p) in enumerate(q) if p>fr-d); s=sum((y[0]-x[0]).total_seconds()*(x[1]+y[1])/2 for x,y in zip(q[:i+1],q[1:i+1])); o.append((d,str(q[i][0].time())[:8],round(A*s/V/1000,1)))
        print(nm,o)
