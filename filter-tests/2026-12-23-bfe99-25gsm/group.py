"""Rebuild readings.csv and summary.csv. Usage: python group.py (reads raw/t1.csv to t3.csv, or the files named)."""
import csv,sys,math,statistics as st
from datetime import datetime
rows=[r for f in (sys.argv[1:] or ['raw/t1.csv','raw/t2.csv','raw/t3.csv']) for r in csv.DictReader(open(f))]
FIX={'009':{'temp':'19.7'},'019':{'volts':'10.0','amps':'0.27'},'039':{'volts':'3.0','amps':'0.09'}}
# first photo, last photo, test, position, volts, voltage source
G=[(124,126,'1 ambient','inlet',10,'stated'),(118,123,'1 ambient','outlet',10,'stated'),
(114,117,'2 counter comparison','side by side','',''),
(112,113,'3 incense','inlet',10,'stated'),(109,111,'3 incense','outlet',10,'stated'),(107,108,'3 incense','inlet',10,'stated'),
(105,106,'4 charged sweep','inlet','',''),(96,103,'4 charged sweep','outlet',3,'photo'),(85,94,'4 charged sweep','outlet',4,'photo'),
(83,84,'4 charged sweep','inlet','',''),(69,80,'4 charged sweep','outlet',5,'photo'),(67,68,'4 charged sweep','inlet','',''),
(59,66,'4 charged sweep','outlet',6,'sequence'),(57,58,'4 charged sweep','inlet','',''),(53,56,'4 charged sweep','outlet',8,'sequence'),
(49,52,'4 charged sweep','outlet',10,'sequence'),(44,47,'4 charged sweep','outlet',12,'photo'),(42,43,'4 charged sweep','inlet','',''),
(40,41,'5 discharged sweep','inlet','',''),(36,38,'5 discharged sweep','outlet',3,'photo'),(33,35,'5 discharged sweep','outlet',4,'sequence'),
(30,32,'5 discharged sweep','outlet',5,'sequence'),(24,28,'5 discharged sweep','outlet',6,'photo'),(20,22,'5 discharged sweep','outlet',8,'photo'),
(13,18,'5 discharged sweep','outlet',10,'photo'),(11,12,'5 discharged sweep','inlet','',''),(1,9,'5 discharged sweep','outlet',12,'photo')]
psu={10:'5 discharged sweep',19:'5 discharged sweep',23:'5 discharged sweep',29:'5 discharged sweep',39:'5 discharged sweep',48:'4 charged sweep',82:'4 charged sweep',95:'4 charged sweep',104:'4 charged sweep'}
out=[]
for r in rows:
    r.update(FIX.get(r['photo'],{})); n=int(r['photo'][:3]); r['note']=''
    r['test']=r['position']=r['set_volts']=r['volts_from']=''
    for a,b,t,p,v,s in G:
        if a<=n<=b: r.update(test=t,position=p,set_volts=v,volts_from=s)
    if n in psu: r.update(test=psu[n],position='power supply')
    if n==100: r['note']='display caught changing between two readings; left out of averages'
    if n==81: r['note']='accidental blurred shot'
    if r['type']=='counter': r['dt']=datetime.fromisoformat(r['date']+' '+r['time'])
    out.append(r)
out.sort(key=lambda r:(-int(r['photo'][:3]),r['photo'][3:]))
F=['photo','test','position','set_volts','volts_from','date','time','temp','rh','pm25','pm10','tsp','c03','c05','c10','volts','amps','note']
w=csv.DictWriter(open('readings.csv','w',newline=''),F,extrasaction='ignore'); w.writeheader(); w.writerows(out)
C=['c03','c05','c10']; m=lambda rs,c:st.mean(float(r[c]) for r in rs)
ts=lambda rs:st.mean(r['dt'].timestamp() for r in rs)
sm=[]
for t in ('1 ambient','3 incense','4 charged sweep','5 discharged sweep'):
    g=[[r for r in out if a<=int(r['photo'][:3])<=b and not r['note']] for a,b,tt,p,v,s in G if tt==t]
    inl=[x for x in g if x[0]['position']=='inlet']
    for x in g:
        if x[0]['position']!='outlet': continue
        T=ts(x); pre=[i for i in inl if ts(i)<T][-1]; post=next((i for i in inl if ts(i)>T),None)
        d=dict(test=t,volts=x[0]['set_volts'],volts_from=x[0]['volts_from'],n=len(x),start=x[0]['time'],end=x[-1]['time'])
        for c in C:
            i=m(pre,c)
            if post: i+=(m(post,c)-i)*(T-ts(pre))/(ts(post)-ts(pre))
            o=m(x,c); d[c+'_in']=round(i); d[c+'_out']=round(o); d[c+'_pen_pct']=round(100*o/i,3); d[c+'_logPF']=round(-math.log10(o/i),2) if o else ''
        d['first_c03'],d['last_c03']=x[0]['c03'],x[-1]['c03']; sm.append(d)
w=csv.DictWriter(open('summary.csv','w',newline=''),list(sm[0])); w.writeheader(); w.writerows(sm)
for d in sm: print(*d.values(),sep='\t')
print(len(out),'rows; unassigned:',[r['photo'] for r in out if not r['test']])
for c in C+['pm25']:
    print(c,'right/left',round(m([r for r in out if r['photo'].endswith('R')],c)/m([r for r in out if r['photo'].endswith('L')],c),3))
