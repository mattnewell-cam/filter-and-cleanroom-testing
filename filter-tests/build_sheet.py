"""Every filter test from 23 Dec 2026 in one workbook, with the data for charts in blocks on the Chart data tab.
Run: uv run --no-project --with openpyxl --with numpy --with scipy python build_sheet.py OUT.xlsx
Through, PF, logs, QF, QF kept, speed and running doses are formulas; counts, pressures and per-burn doses are values from each test's own files and scripts."""
import csv,io,contextlib,importlib.util,math,os,statistics as st,sys
from datetime import datetime as D, timedelta as TD
from pathlib import Path
from openpyxl import Workbook
from openpyxl.comments import Comment
from openpyxl.styles import Alignment,Font,PatternFill
from openpyxl.utils import get_column_letter as CL
T=Path(__file__).resolve().parent; true=lambda c:c/(1-4.30e-7*c); m=lambda x:sum(x)/len(x); s=lambda t:sum(float(x)*y for x,y in zip(t.split(':'),(3600,60,1)))
rows=lambda f:list(csv.DictReader(open(T/f,encoding='utf-8-sig')))
def script(f,name='mod'):                                  # run one of the tests' own scripts quietly and hand back its variables
    p=T/f; old=os.getcwd(),list(sys.path); os.chdir(p.parent); sys.path.insert(0,str(p.parent)); g={'__file__':str(p),'__name__':name}
    for k in('after','analyse','pretest','dose_curve'): sys.modules.pop(k,None)
    try:
        with contextlib.redirect_stdout(io.StringIO()): exec(compile(open(p,encoding='utf8').read(),str(p),'exec'),g)
    finally: os.chdir(old[0]); sys.path[:]=old[1]
    return g
def dt(day,t): return D.fromisoformat(f'2026-12-01 {t.strip()}')+TD(days=day-1)                    # day 32 is 1 Jan 2027
def log(f):
    o=[]
    for r in csv.reader(open(T/f,encoding='utf-8-sig')):
        try: o.append((D.fromisoformat(r[0].strip()+' '+r[1].strip()),*[float(r[i]) for i in(2,3,4,5,6,7,9,11)]))   # pm25 pm10 tsp c03 c05 c10 temp rh
        except (ValueError,IndexError): pass
    return o
def at(L,t,k=4):
    if t<=L[0][0]: return L[0][k]
    for a,b in zip(L,L[1:]):
        if a[0]<=t<=b[0]: return a[k]+(b[k]-a[k])*((t-a[0])/(b[0]-a[0]))
    return L[-1][k]
W={r['volts']:float(r['baffle_off_pa']) for r in rows('2026-12-24-baffle-pressure/steps.csv')}
SW=[]; RD=[]; BN=[]                                        # sweeps, readings, burns
BF,TE='BFE99','TEDA P3'; FAN,MEAS='24 Dec fan sweep','measured'
N={'v':'Voltage sweeps, then IPA','o':'Overnight incense at 10 V','3':'Three pieces: room air, incense, IPA','4':'Incense in ten bursts','2':'Two layers','p':'Two layers with PTFE between','5':'Five layers',
   't':'Incense in nine bursts','i':'IPA','s':'Salt in a box, then sprayed into the fan','sp':'Does air speed change the damage?','abc':'Loading at about 1 cm/s','l':'Long run, 117 h of room air','w':'Paper towel','u':'Counter undercount','f':'Fulio PTFE'}
def sw(day,test,med,piece,state,v,pa,basis,inlet,outlet,dose=None,fresh=None,layers=1,air='incense smoke',note=''):
    SW.append(dict(day=D(2026,12,1)+TD(days=day-1),test=N[test],med=med,piece=piece,state=state,v=v,pa=pa,basis=basis,inlet=inlet,outlet=outlet,dose=dose,fresh=fresh,layers=layers,air=air,note=note,key=(test,med,piece,state,str(v if v else round(pa) if pa else '')))); return SW[-1]['key']
def rd(t,test,piece,stage,pos,v,pa,c3,c5=None,c1=None,pm=None,n=None):
    f=lambda x:None if x in('',None) else float(x)
    RD.append([t,N[test],piece,stage,pos,f(v),f(pa),n,f(c3),f(c5),f(c1),f(pm)])
def bn(key,test,med,piece,burn,air,a,b,v,pa,dose,room=None,after=None,note=''): BN.append(dict(key=key,test=N[test],med=med,piece=piece,burn=burn,air=air,a=a,b=b,v=v,pa=pa,dose=dose,room=room,after=after,note=note))

# 23 Dec, 74 mm holder. summary.csv has the outlet already scaled to the inlet counter
for r in rows('2026-12-23-bfe99-25gsm/summary.csv'):
    k=r['test'][0]; state,air={'1':('Fresh','room air'),'3':('Fresh, thick smoke','incense smoke'),'4':('Fresh','incense smoke'),'5':('After IPA','incense smoke')}[k]
    sw(23,'v',BF,'0' if k in'45' else '0, first look',state,int(r['volts']),W[r['volts']],FAN,true(float(r['c03_in'])),true(float(r['c03_out'])),fresh=('v',BF,'0','Fresh',r['volts']) if k=='5' else None,air=air)
for r in rows('2026-12-23-bfe99-25gsm/readings.csv'):
    if r['date'] and r['c03']: rd(D.fromisoformat(r['date']+' '+r['time']),'v','0',r['test'][2:],r['position'],r['set_volts'],None,r['c03'],r['c05'],r['c10'],r['pm25'])
# three pieces, 60 mm holder
I=log('2026-12-24-bfe99-small-holder/inlet_temtop_142.csv')
def inl(t):
    for a,b in zip(I,I[1:]):
        if a[0]<=t<=b[0]: return min((a,b),key=lambda r:abs(r[0]-t))[4] if (b[0]-a[0]).total_seconds()>360 else at(I,t)
    return I[-1][4]
R=rows('2026-12-24-bfe99-small-holder/outlet_readings.csv')
for r in R: rd(dt(24,r['time']),'3',r['sample'],{'room':'room air','incense':'incense','discharged':'after IPA'}[r['aerosol']]+(', second mixing tube' if r['extra_baffle']=='1' else ''),'outlet',r['volts'],None,r['c03'],r['c05'],r['c10'],r['pm25'])
for ae,state,air in(('room','Fresh, room air','room air'),('incense','Fresh','incense smoke'),('discharged','After IPA','incense smoke')):
    for p in'123':
        for v in('3','5','10'):
            g=[r for r in R if (r['aerosol'],r['sample'],r['volts'],r['extra_baffle'])==(ae,p,v,'0')]
            sw(24,'3',BF,p,state,int(v),W[v],FAN,m([true(inl(dt(24,r['time']))) for r in g]),m([true(.926*float(r['c03'])) for r in g]),fresh=('3',BF,p,'Fresh',v) if ae=='discharged' else None,air=air)
# piece 4, ten bursts at the fan inlet
X=script('2026-12-24-bfe99-direct-incense/count_vs_pm25.py'); os.chdir(T/'2026-12-24-bfe99-direct-incense')
src=X['src'].replace("def C(r): return","def C(r):\n    return T(float(r['c03']))\n    return"); G={'T':X['T']}
with contextlib.redirect_stdout(io.StringIO()): exec(src,G)
os.chdir(T); R=rows('2026-12-24-bfe99-direct-incense/readings.csv'); cv=rows('2026-12-24-bfe99-direct-incense/curve_counts.csv')
for r in R: rd(dt(24,r['time']),'4','4','start' if r['burn_s_so_far']=='0' and r['where']!='burn' else 'burst 1' if r['where']=='burn' else f"after burst {int(r['burn_s_so_far'])//30}",'outlet, PTFE over the counter' if r['where']=='burn' else r['where'].rstrip(' 12345678')+(', PTFE over the counter' if r['counter']=='ptfe' else ''),r['volts'] if r['where']!='burn' else 5,None,r['c03'],r['c05'],r['c10'],r['pm25'])
ds=[float(r['dose_mg_per_m2']) for r in cv]; dw=[float(r['dose_with_sweeps_mg_per_m2'])-a for r,a in zip(cv,ds)]
for n in range(1,11):
    b=[r for r in R if r['where']=='burn'] if n==1 else rows(f'2026-12-24-bfe99-direct-incense/burst{n}.csv')
    if n>1:
        for r in b: rd(dt(24,r['time']),'4','4',f'burst {n}','outlet, PTFE over the counter',10 if n==2 else 5,None,r['c03'],r['c05'],r['c10'],r['pm25'])
    bn(f'4.{n}','4',BF,'4',n,'incense',dt(24,b[0]['time']),dt(24,b[-1]['time']),10 if n==2 else 5,W['10' if n==2 else '5'],ds[n]-ds[n-1],dw[n]-dw[n-1],f'4.{n-1}' if n>1 else None)
for v in('3','5','10'):
    for n in range(11):
        g=[r for r in R if r['where']=='outlet' and r['burn_s_so_far']==str(30*n) and r['volts']==v]
        sw(24,'4',BF,'4',f'After burst {n}' if n else 'Fresh',int(v),W[v],FAN,m([G['inlet'](int(s(r['time']))) for r in g]),m([true(float(r['c03'])) for r in g]),dose=f'4.{n}' if n else 0,fresh=('4',BF,'4','Fresh',v) if n else None)
# two layers
L=log('2026-12-24-bfe99-two-layer/temtop_141_24dec.csv')
for f,state in(('fresh.csv','Fresh'),('after.csv','After incense')):
    g={}
    for r in rows('2026-12-24-bfe99-two-layer/'+f):
        t=dt(24,r['time']); rd(t,'2',r['piece'],state.lower(),'outlet',r['volts'],None,r['c03'],r['c05'],r['c10'],r['pm25'])
        g.setdefault((r['piece'],r['volts']),[]).append((true(.947*at([x for x in L if f!='fresh.csv' or x[0]>dt(24,'18:18:00')],t)),true(float(r['c03']))))
    for (p,v),x in g.items(): sw(24,'2',BF,p,state,int(v),W[v],FAN,m([a for a,_ in x]),m([b for _,b in x]),fresh=('2',BF,p,'Fresh',v) if f!='fresh.csv' else None,note='' if f=='fresh.csv' else {'A':'front','B':'behind A'}[p])
R=rows('2026-12-24-bfe99-two-layer/stack.csv')
for r in R: rd(dt(24,r['time']),'2','A+B',r['stage'],r['where'],7,None,r['c03'],r['c05'],r['c10'],r['pm25'])
for stg,state in(('fresh','Fresh'),('after burn','After incense')):
    o=[r for r in R if r['stage']==stg and r['where']=='outlet']; i=true(.947*396089) if stg=='fresh' else m([true(.947*at(L,dt(24,r['time']))) for r in o])
    sw(24,'2',BF,'A+B',state,7,W['7'],FAN,i,m([true(float(r['c03'])) for r in o]),fresh=('2',BF,'A+B','Fresh','7') if stg!='fresh' else None,layers=2)
b=rows('2026-12-24-bfe99-two-layer/burn.csv')
for r in b: rd(dt(24,r['time']),'2','A+B','burn','outlet',7,None,r['c03'],r['c05'],r['c10'],r['pm25'])
bn('2.1','2',BF,'A in front of B',1,'incense',dt(24,b[0]['time']),dt(24,b[-1]['time']),7,W['7'],None,note='Roughly 200-260 mg/m² on the front layer')
# five layers
q=script('2026-12-25-bfe99-five-layer/after.py'); P5=q['q']; g={}
for f,stg in(('pretest.csv','fresh, first set'),('pretest_2.csv','fresh'),('after_1.csv','after 9 min'),('after_2.csv','after 27 min'),('after_3.csv','after 27 min, next morning')):
    for r in rows('2026-12-25-bfe99-five-layer/'+f):
        rd(dt(25,r['time']),'5',r['piece'],stg,'outlet',5,None,r['n03'],r['n05'],r['n1']); g.setdefault((f,r['piece']),[]).append((true(P5.inl(P5.s(r['time']),1)),true(float(r['n03']))))
for (f,p),x in g.items():
    state={'pretest.csv':'Fresh, first set','pretest_2.csv':'Fresh','after_1.csv':'After 9 min of incense','after_2.csv':'After 27 min of incense','after_3.csv':'After 27 min, next morning'}[f]; front=p=='new 1' and f.startswith('after')
    sw(25,'5',BF,p,state,5,W['5'],FAN,m([a for a,_ in x]),m([b for _,b in x]),dose={'after_1.csv':'5.1'}.get(f,'5.2') if front else None,fresh=('5',BF,p,'Fresh','5') if f.startswith('after') else None,note='' if not f.startswith('after') else 'front' if front else 'layer '+p[-1])
bn('5.1','5',BF,'five layers, new 1 in front',1,'incense',dt(25,'01:16:30'),dt(25,'01:25:30'),11,W['11'],463,note='Estimated from burn time and the front layer\'s loss')
bn('5.2','5',BF,'five layers, new 1 in front',2,'incense',dt(25,'01:47:30'),dt(25,'02:05:30'),11,W['11'],1698-463,after='5.1',note='Estimated from burn time and the front layer\'s loss')
# two layers with PTFE between
L=log('2026-12-25-bfe99-ptfe-between/temtop_141_25dec.csv'); g={}
for r in rows('2026-12-25-bfe99-ptfe-between/after.csv'):
    t=D.fromisoformat(r['time']); rd(t,'p',r['piece'],'after incense','outlet',r['volts'],None,r['n03'],r['n05'],r['n1'],r['pm25']); g.setdefault((r['piece'],r['volts']),[]).append((true(.947*at(L,t)),true(float(r['n03']))))
for (p,v),x in g.items(): sw(25,'p',BF,p,'After incense',int(v),W[v],FAN,m([a for a,_ in x]),m([b for _,b in x]),note='No fresh sweep of this piece'+('; PTFE in front of it' if p=='back' else ''))
bn('p.1','p',BF,'front, PTFE, back',1,'incense',None,dt(24,'23:48:30'),12,W['12'],None,note='About 9 min planned; dose not measured')
# TEDA, nine bursts at 6 V on the old fan
Z=script('2026-12-26-sample8-teda-p3/loading.py'); F8='2026-12-26-sample8-teda-p3/'; g={}
def pair(f):
    o={}
    for r in rows(F8+f): t=int(s(r['time'])); o.setdefault(r['volts'],[]).append((true(Z['inl'](t,1)),true(float(r['n03'])))); rd(dt(26,r['time']),'t','T1',{'readings.csv':'fresh','retest_before_8.csv':'before burst 8'}.get(f,'after burst '+f[6]+(', room not mixed' if 'unmixed' in f else '')),'outlet',r['volts'],None,r['n03'],r['n05'],r['n1'])
    return {v:(m([a for a,_ in x]),m([b for _,b in x])) for v,x in o.items()}
for v,(a,b) in pair('readings.csv').items(): sw(26,'t',TE,'T1','Fresh',int(v),W[v],FAN,a,b,dose=0)
pair('after_5_unmixed.csv'); pair('retest_before_8.csv')
# split each burst's dose into the burst and the room smoke taken in while measuring, as loading.py does
prev=Z['p0']
for n in range(1,10):
    a,b=pair(f'after_{n}.csv')['6']; R=rows(F8+f'burst{n}.csv'); c=[(int(s(r['time'])),true(float(r['n03']))) for r in R]
    for r in R: rd(dt(26,r['time']),'t','T1',f'burst {n}','outlet',6,None,r['n03'],r['n05'],r['n1'],r['pm25'])
    A=sum((y[0]-x[0])*(x[1]+y[1])/2 for x,y in zip(c,c[1:]))+c[0][1]*5/2; p,_=Z['pen'](f'after_{n}.csv','n03',1); d=A/((p-prev)/math.log(p/prev))*1e3*Z['v']*Z['K']*1e-12; prev=p; tot=Z['PTS'][n][0]-Z['PTS'][n-1][0]
    bn(f't.{n}','t',TE,'T1',n,'incense',dt(26,R[0]['time']),dt(26,R[-1]['time']),6,W['6'],d,tot-d,f't.{n-1}' if n>1 else None)
    sw(26,'t',TE,'T1',f'After burst {n}',6,W['6'],FAN,a,b,dose=f't.{n}',fresh=('t',TE,'T1','Fresh','6'))
# TEDA, IPA
for f,state in(('before.csv','Fresh'),('after.csv','After IPA')):
    R=rows('2026-12-26-sample8-ipa/'+f); i=m([true(float(r['n03_inlet_disp'])) for r in R if r['n03_inlet_disp']])
    for r in R:
        if r['n03_outlet_raw']: rd(dt(26,r['time']),'i','T2',state.lower(),'outlet',r['volts'],None,r['n03_outlet_raw'])
        if r['n03_inlet_disp']: rd(dt(26,r['time']),'i','T2',state.lower(),'inlet',r['volts'],None,r['n03_inlet_disp'])
    for v in dict.fromkeys(r['volts'] for r in R):
        sw(26,'i',TE,'T2',state,int(v),W[v],FAN,i,m([true(.947*float(r['n03_outlet_raw'])) for r in R if r['volts']==v and r['n03_outlet_raw']]),fresh=('i',TE,'T2','Fresh',v) if f=='after.csv' else None)
# TEDA, salt
S=script('2026-12-26-salt/dose_curve.py'); A=S['A']; h=A.hms
for r in rows('2026-12-26-salt/photos.csv'): rd(dt(26,r['time']),'s','T3','box','outlet',6,None,r['n03'],r['n05'],r['n1'],r['pm25'])
def win(a,b):
    q=[r for r in A.O if h(a)<=r['t']<=h(b) and A.P(r,20) is not None]; return m([A.inlet_real(r['t'],20) for r in q]),m([A.out_real(r) for r in q])
ia=m([true(x['n03']) for x in A.I if h('17:57:00')<=x['t']<=h('17:58:30')])
dB,dC=S['D'](S['tB']),S['D'](S['tC'])
k0=sw(26,'s',TE,'T3','Fresh',6,W['6'],FAN,ia,m([A.out_real(r) for r in A.O if h('17:57:30')<=r['t']<=h('17:59:30')]),dose=0,air='salt')
bn('s.1','s',TE,'T3',1,'salt, sprayed into a box',dt(26,'17:57:47'),dt(26,'18:24:47'),6,W['6'],dB); bn('s.2','s',TE,'T3',2,'salt, sprayed into a box',dt(26,'18:24:47'),dt(26,'18:47:17'),6,W['6'],dC-dB,after='s.1')
sw(26,'s',TE,'T3','After first salt',6,W['6'],FAN,*win('18:23:30','18:27:00'),dose='s.1',fresh=k0,air='salt'); sw(26,'s',TE,'T3','After more salt',6,W['6'],FAN,*win('18:42:30','18:52:00'),dose='s.2',fresh=k0,air='salt')
Y=script('2026-12-26-salt-direct-spray/analyse.py'); q=[r for r in Y['O'] if r['t']>=h('20:08:00') and Y['inlet'](r['t'])]
bn('s.3','s',TE,'T3',3,'salt, sprayed into the fan',dt(26,'19:57:30'),dt(26,'20:05:28'),6,W['6'],Y['DOSE'],after='s.2',note='At least this much')
sw(26,'s',TE,'T3','After salt sprayed into the fan',6,W['6'],FAN,m([Y['inlet'](r['t']) for r in q]),m([r['n03'] for r in q]),dose='s.3',fresh=k0,air='salt')
# TEDA, air speed: pressure measured
def said(day,start,test,piece,stage,pos,pa,vals):
    for n,x in enumerate(vals,1): rd(dt(day,start),test,piece,stage,pos,None,pa,x,n=n)
F='2026-12-26-sample8-speed/'
for p,pa,i in(('1A',50.8,418535),('1B',50.1,191908),('2A',50.4,181804),('2B',49.7,175510)):
    x=[r for r in rows(F+'fresh.csv') if r['piece']==p]; o=368.
    if x: v=x[0]['outlet_03_per_L'].split(); said(26,x[0]['start'],'sp',p,'fresh','outlet',50,v); o=m([true(float(y)) for y in v])
    sw(26,'sp',TE,p,'Fresh',None,pa,MEAS,i,o,dose=0)
def two(f,day,start,state,pa,dose,fpa=None):
    for r in rows(F+f):
        q=float(r.get('pressure_pa') or pa); i,o=r['inlet_141_displayed'].split(),r['outlet_142_displayed'].split(); said(day,start,'sp',r['piece'],state.lower(),'inlet',q,i); said(day,start,'sp',r['piece'],state.lower(),'outlet',q,o)
        front=r['piece'][1]=='A'; sw(26,'sp',TE,r['piece'],state,None,q,MEAS,m([true(.947*float(x)) for x in i]),m([true(float(x)) for x in o]),dose=(dose if front or dose==0 else None),fresh=None if state=='Fresh' else ('sp',TE,r['piece'],'Fresh','200' if q==200 else {'1A':'51','1B':'50','2A':'50','2B':'50'}[r['piece']]),note='' if state=='Fresh' else 'front' if front else 'behind '+r['piece'][0]+'A')
two('fresh200.csv',26,'23:19:40','Fresh',200,0); two('after1.csv',26,'23:06:35','After incense at 10 cm/s',50,'sp.1'); two('after2a.csv',26,'23:35:25','After incense at 31 cm/s',200,'sp.2'); two('after2a_50.csv',26,'23:43:20','After incense at 31 cm/s',50,'sp.2'); two('after2b.csv',26,'23:55:00','After more incense at 31 cm/s',None,'sp.3')
for f,k,p,a,b,pa,d,af in(('burn1.csv','sp.1','1A in front of 1B','22:58:00','23:04:00',100,830,None),('burn2.csv','sp.2','2A in front of 2B','23:27:16','23:29:58',400,443,None),('burn2b.csv','sp.3','2A in front of 2B','23:50:44','23:52:38',400,985,'sp.2')):
    said(26,a,'sp',p.replace(' in front of ','+'),'burn','outlet',pa,rows(F+f)[0]['outlet_03_per_L'].split()); bn(k,'sp',TE,p,{'sp.1':1,'sp.2':1,'sp.3':2}[k],'incense',dt(26,a),dt(26,b),None,pa,d,after=af)
# TEDA, about 1 cm/s
def pres(f): return [(s(r['time'][11:19]),float(r['pressure_pa'])) for r in rows(f)]
pr=pres('2026-12-27-abc-100pa/pressure.csv')
def spoken(r,test,day,stage,start):
    i=[r['inlet_before'],r['inlet_after']]; o=r['outlet_03_per_L'].split(); said(day,start,test,r['piece'],stage.lower(),'inlet',100,i); said(day,start,test,r['piece'],stage.lower(),'outlet',100,o)
    return m([true(.947*float(x)) for x in i]),m([true(float(x)) for x in o])
for r in rows('2026-12-27-abc-100pa/readings.csv'): sw(27,'abc',TE,r['piece'],'Fresh',None,st.mean(y for t,y in pr if s(r['fan_on'])+15<=t<=s(r['fan_off'])-15),MEAS,*spoken(r,'abc',27,'Fresh',r['fan_on']),dose=0)
pr=pres('2026-12-27-sample8-slow/pressure.csv'); fk={r['piece']:r['key'] for r in SW if r['test']==N['abc']}
for r in rows('2026-12-27-sample8-slow/after.csv'):
    state='After first burn' if r['after_burn']=='1' else 'After second burn'
    sw(27,'abc',TE,r['piece'],state,None,st.mean(y for t,y in pr if s(r['start'])+5<=t<=s(r['end'])-10),MEAS,*spoken(r,'abc',27,state,r['start']),fresh=fk[r['piece']],note={'A':'front','B':'behind A','C':'behind B; more than 100% not explained'}[r['piece']])
bn('abc.1','abc',TE,'A, B, C in that order',1,'incense',dt(27,'01:38:00'),dt(27,'01:44:35'),None,14,None,note='Dose not measured'); bn('abc.2','abc',TE,'A, B, C in that order',2,'incense',dt(27,'01:51:40'),dt(27,'02:00:05'),None,15,None,note='Dose not measured')
# TEDA, long run
B2=script('2026-12-27-sample8-long-run/after_2.py'); B3=script('2026-12-27-sample8-long-run/after_3.py'); LF='2026-12-27-sample8-long-run/'
for f,pf,day,state,dose in(('fresh.csv','f',27,'Fresh',0),('after.csv','a',28,'After 23 h','l.1'),('after_2.csv','b',30,'After 70 h','l.2'),('after_3.csv',None,32,'After 117 h','l.3')):
    for r in rows(LF+f):
        i,o=spoken(r,'l',day,state,r['start']); k=r['piece']; sw(day,'l',TE,'L-'+k,state if k!='control' or f=='fresh.csv' else state+' (kept out)',None,B2[pf][k][0] if pf else 100,MEAS if pf else 'assumed, not logged',i,o,dose=dose if k=='1' or dose==0 else None,fresh=None if f=='fresh.csv' else next(x['key'] for x in SW if x['piece']=='L-'+k and x['state']=='Fresh'),note='' if f=='fresh.csv' else {'1':'front','2':'behind 1','3':'behind 2','control':'unloaded'}[k])
d1,d2=B2['DOSES']; bn('l.1','l',TE,'L-1, L-2, L-3 in that order',1,'room air, over half of the dose left-over incense',dt(27,'03:42:00'),dt(28,'02:20:00'),None,450,d1); bn('l.2','l',TE,'L-1, L-2, L-3 in that order',2,'room air, window open',dt(28,'03:08:00'),dt(30,'02:07:00'),None,450,d2-d1,after='l.1',note='216 of this came on the evening of 29 Dec from an indoor source'); bn('l.3','l',TE,'L-1, L-2, L-3 in that order',3,'room air',dt(30,'02:57:00'),dt(32,'02:17:00'),None,450,B3['LEG3'],after='l.2',note='Pressure and run time assumed')
# paper towel
for v,x,pm in((7.8,6300,3.2),(5,8200,5.2),(12,4400,1.8)): sw(28,'w','Paper towel','-','Fresh',v,None,'not measured',true(15600),true(x),air='room air',note='Rough'); rd(D(2026,12,28,18,59),'w','-','fresh','outlet',v,None,x,pm=pm)
rd(D(2026,12,28,18,59),'w','-','fresh','inlet',None,None,15600,pm=12.2)
for f in('pairs.csv','pairs2.csv'):
    for r in rows('2026-12-26-undercount/'+f): rd(dt(26,r['time_bare']),'u','-','side by side','open counter',None,None,r['bare03'],r['bare05'],r['bare1'],r['bare_pm25']); rd(dt(26,r['time_covered']),'u','-','side by side','PTFE with a small hole over the counter',None,None,r['covered03'],r['covered05'],r['covered1'],r['covered_pm25'])
RD.sort(key=lambda r:(r[0],r[7] or 0))

# minute logs of both counters, joined, with where each one was
C={'a':{},'b':{}}; t0=D(2026,12,23,21,30)
for k,fs in(('a',['2026-12-24-bfe99-degradation/raw/temtop_141.csv','2026-12-26-counts-vs-pm25/temtop_141.csv','2026-12-24-bfe99-two-layer/temtop_141_24dec.csv','2026-12-25-bfe99-ptfe-between/temtop_141_25dec.csv','2026-12-25-bfe99-five-layer/temtop_141.csv','2026-12-26-sample8-teda-p3/temtop_141.csv','2026-12-26-salt/temtop_141.csv','2026-12-26-salt-direct-spray/temtop_141.csv',F+'temtop_141.csv',LF+'temtop_141.csv',LF+'temtop_141_leg2.csv',LF+'temtop_141_leg3.csv']),
            ('b',['2026-12-24-bfe99-degradation/raw/temtop_142.csv','2026-12-24-bfe99-small-holder/inlet_temtop_142.csv','2026-12-26-counts-vs-pm25/temtop_142.csv','2026-12-26-salt/temtop_142.csv','2026-12-26-salt-direct-spray/temtop_142.csv',F+'temtop_142.csv',LF+'temtop_142.csv'])):
    for f in fs:
        for r in log(f):
            if r[0]>=t0: C[k][r[0]]=r
turn='inlet and outlet in turn'
WIN=[(23,'23:04:00',23,'23:41:30','v','outlet',turn),(23,'23:52:00',24,'00:08:30','v','outlet',turn),(23,'21:48:00',24,'11:41:00','o','outlet','inlet'),(24,'11:41:01',24,'13:06:00','3','outlet','inlet'),(24,'14:24:00',24,'18:07:00','4','outlet, PTFE over the counter during burns',turn),(24,'18:18:00',24,'19:18:00','2','inlet','outlet'),
     (24,'23:39:00',25,'00:04:00','p','inlet','outlet'),(25,'00:22:00',25,'02:20:00','5','inlet','outlet'),(25,'11:35:00',25,'11:43:00','5','inlet','outlet'),(26,'00:17:00',26,'03:05:00','t','inlet','outlet'),(26,'12:27:00',26,'14:44:00','t','inlet','outlet'),(26,'17:44:00',26,'18:55:00','s','outlet','inlet'),(26,'19:57:00',26,'20:12:30','s','inlet','outlet'),
     (26,'21:57:00',27,'00:05:00','sp','inlet','outlet'),(27,'03:15:00',28,'02:41:00','l','inlet','outlet'),(28,'03:07:00',30,'02:36:00','l','inlet','outlet'),(30,'02:57:00',32,'02:47:30','l','inlet','outlet')]
WIN=[(dt(a,b),dt(c,d),t,p,q) for a,b,c,d,t,p,q in WIN]; LG=[]
for k in'ab':
    for t,r in C[k].items():
        w=next((w for w in WIN if w[0]<=t<=w[1]),None); LG.append([t,N[w[2]] if w else 'between tests',(w[3] if k=='a' else w[4]) if w else '',*r[1:]])
LG.sort(key=lambda r:(r[0],r[2]))
PL=[]
for f,name in(('2026-12-24-baffle-pressure/pressure_2026-12-24_200439.csv','Fan pressure sweep'),('2026-12-24-baffle-pressure/pressure_2026-12-24_201506_warm-check.csv','Fan pressure sweep, warm check'),*[(f'2026-12-24-bfe99-resistance/bag_fill{x}.csv','BFE99 bag fills') for x in('','_small','_small_fast','_big_2')],
              *[(f'2026-12-25-ptfe-fulio-140313SL/pressure{x}.csv','Fulio PTFE') for x in('','_8V_12V','_10V_3p5V','_10V_taped')],('2026-12-26-sample8-resistance/pressure.csv','TEDA bag fills'),(F+'pressure.csv',N['sp']),('2026-12-27-abc-100pa/pressure.csv',N['abc']),('2026-12-27-sample8-slow/pressure.csv',N['abc']),*[(LF+f'pressure_{x}.csv',N['l']) for x in('fresh','450','after','after_2')]):
    g={}
    for r in rows(f):
        t=D.fromisoformat(r['time']); g.setdefault(t.replace(microsecond=0,second=t.second//10*10),[]).append(float(r['pressure_pa']))
    PL+=[[t,name,m(x),min(x),max(x)] for t,x in g.items()]
PL={(r[0]):r for r in PL}; PL=[PL[k] for k in sorted(PL)]

# ---------------------------------------------------------------- workbook
wb=Workbook(); HF=PatternFill('solid',fgColor='1F3A5F'); INP=Font(name='Arial',size=10,color='0000FF'); BASE=Font(name='Arial',size=10); GIT='https://github.com/mattnewell-cam/filter-and-cleanroom-testing/tree/main/filter-tests/'
def sheet(name,heads,widths,first=1,note=None):
    ws=wb.create_sheet(name);
    for i,(h_,w) in enumerate(zip(heads,widths),1):
        c=ws.cell(first,i,h_); c.font=Font(name='Arial',size=10,bold=True,color='FFFFFF'); c.fill=HF; c.alignment=Alignment(wrap_text=True,vertical='center'); ws.column_dimensions[CL(i)].width=w
    if note: ws.cell(first,1).comment=Comment(note,'Claude')
    ws.freeze_panes=ws.cell(first+1,1); return ws
def put(ws,r,vals,fmts={}):
    for i,v in enumerate(vals,1):
        if v is None: continue
        c=ws.cell(r,i,v); c.font=BASE; f=fmts.get(i)
        if f: c.number_format=f
DTF='yyyy-mm-dd hh:mm:ss'
sm=wb.active; sm.title='Summary'
te=sheet('Tests',['Date','Test','Medium','What was done','Result (0.3 µm)','Files'],[12,34,14,58,72,12])
sp=sheet('Sweeps',['Date','Test','Medium','Piece','Layers','State','Air','Dose on it (mg/m²)','Fan (V)','Pressure (Pa)','Pressure from','Speed (cm/s)','Inlet (/L)','Outlet (/L)','Through','PF','Logs','QF (kPa⁻¹)','QF kept','Note'],[12,36,12,12,8,30,14,12,8,10,17,9,11,11,10,10,8,10,9,34],
         note='Source: the filter-and-cleanroom-testing repo, filter-tests. Counts are 0.3 µm averages, matched between the two counters and corrected for undercounting.')
bs=sheet('Burns',['Test','Medium','Piece','Burn','Aerosol','Start','End','Fan (V)','Pressure across the stack (Pa)','Dose while loading (mg/m²)','Dose while measuring (mg/m²)','Running total (mg/m²)','Note'],[36,12,28,7,30,20,20,8,14,14,14,14,52],note='Dose is mg of PM2.5 per m² reaching the front layer. Source: each test\'s own dose script in the same repo.')
fl=sheet('Bag fills',['Date','Medium','Bag (L)','Holder area (cm²)','Pressure, bag loose (Pa)','Pressure x time, leak removed (Pa s)','Resistance (Pa per cm/s)','Speed (cm/s)','Note'],[12,14,9,12,14,18,14,10,60])
fp=sheet('Fan pressure',['Fan (V)','Baffle on, fan warming (Pa)','Baffle off, fan warm (Pa)'],[10,16,16],note='Old fan, 24 Dec 2026. Source: 2026-12-24-baffle-pressure/steps.csv')
rs=sheet('Readings',['Time','Test','Piece','Stage','Position','Fan (V)','Pressure set (Pa)','Reading no.','0.3 µm (/L)','0.5 µm (/L)','1 µm (/L)','PM2.5 (µg/m³)'],[20,36,10,28,30,8,10,9,11,11,10,10],note='As displayed, uncorrected. Readings called out one after another share the start time of their run.')
lg=sheet('Counter logs',['Time','Test','Position','PM2.5 (µg/m³)','PM10 (µg/m³)','TSP (µg/m³)','0.3 µm (/L)','0.5 µm (/L)','1 µm (/L)','Temp (°C)','RH (%)'],[20,36,30,10,10,10,11,11,10,8,8],note='Both counters\' own logs, one row a minute, as displayed.')
pg=sheet('Pressure log',['Time','Test','Mean (Pa)','Lowest (Pa)','Highest (Pa)'],[20,36,11,11,11],note='10-second averages of a 10 Hz log.')
cs=sheet('Constants',['Constant','Value','Unit','Where from'],[44,12,16,90]); cd=sheet('Chart data',['Dose or speed','BFE99, 5 V, incense','TEDA P3, 6 V, incense','TEDA P3, 6 V, salt','TEDA P3, 6 V, salt sprayed into the fan','TEDA P3, 26 cm/s, room air'],[14]*6)
K=[('Undercount: real = displayed / (1 - this x displayed)',4.30e-7,'L','Side-by-side with a covered counter, 26 Dec'),('Counter match, from 24 Dec evening',.947,'','Side by side, 24 Dec'),('Counter match, 23 Dec to 24 Dec 13:05',.926,'','Side by side, 23 Dec'),
   ('BFE99 resistance',6.1,'Pa per cm/s','Two small-bag fills. Two big-bag fills gave 7.8 and 10, so this isn\'t settled'),('TEDA P3: pressure = a x speed^b, a',2.68,'','Seven bag fills, 26 Dec'),('TEDA P3: pressure = a x speed^b, b',1.24,'','Seven bag fills, 26 Dec'),
   ('Logs fall as pressure to the power of',.245,'','TEDA P3 sweeps; used in QF kept when the two pressures differ slightly'),('74 mm holder',43,'cm²','Measured'),('60 mm holder',28.3,'cm²','From its diameter'),
   ('BFE99',25,'g/m²','Meltblown, sample 2'),('TEDA P3 (TDKHP3)',30,'g/m²','Hydro-charged meltblown, sample 8'),('Fulio FLO-140313SL',140,'g/m²','PET / ePTFE / PET')]
for i,r in enumerate(K,2):
    put(cs,i,r); cs.cell(i,2).font=INP
cs['B2'].number_format='0.00E+00'; kR,kA,kB,kE='Constants!$B$5','Constants!$B$6','Constants!$B$7','Constants!$B$8'
bpos={}
for i,b in enumerate(BN,2):
    bpos[b['key']]=i; tot=f"=SUM(J{i}:K{i})"+(f"+L{bpos[b['after']]}" if b['after'] else '') if b['dose'] is not None else None
    put(bs,i,[b['test'],b['med'],b['piece'],b['burn'],b['air'],b['a'],b['b'],b['v'],b['pa'],b['dose'],b['room'],tot,b['note'] or None],{6:DTF,7:DTF,9:'0',10:'#,##0',11:'#,##0',12:'#,##0'})
pos={}
for i,r in enumerate(SW,2): assert r['key'] not in pos,r['key']; pos[r['key']]=i
for i,r in enumerate(SW,2):
    v=f'=J{i}/E{i}/{kR}' if r['med']==BF else f'=(J{i}/E{i}/{kA})^(1/{kB})' if r['med']==TE else None; f=pos[r['fresh']] if r['fresh'] else None
    dose=f"=Burns!L{bpos[r['dose']]}" if isinstance(r['dose'],str) else r['dose']
    put(sp,i,[r['day'],r['test'],r['med'],r['piece'],r['layers'],r['state'],r['air'],dose,r['v'],r['pa'],r['basis'],v,r['inlet'],r['outlet'],f'=N{i}/M{i}',f'=1/O{i}',f'=LOG10(P{i})',f'=-LN(O{i})/J{i}*1000' if r['pa'] else None,f'=Q{i}/Q{f}*(J{i}/J{f})^{kE}' if f else None,r['note'] or None],
        {1:'yyyy-mm-dd',8:'#,##0',10:'0.0',12:'0.0',13:'#,##0',14:'#,##0',15:'0.000%',16:'[<100]0.0;#,##0',17:'0.00',18:'#,##0',19:'0%'})
V=(47**2*49.7/math.pi-.112*47**3)/1000; VB=(73**2*85/math.pi-.112*73**3)/1000
BG=[(24,BF,VB,79.9,18342,'Big bag, about 34 Pa of leak at the end'),(24,BF,V,18,3360,'Small bag'),(24,BF,V,61.3,3277,'Small bag'),(24,BF,VB,73,23550,'Big bag, about 51 Pa of leak at the end')]
BG+=[(25,'Fulio PTFE',V,p,r*V*1000/43,n) for p,r,n in((68.6,22.5,'Leak uncertain: 21.6-23.3'),(185.4,26.6,'25.9-27.3'),(284,26.9,'10 V'),(387.5,30.0,'Little leak'))]
BG+=[(26,TE,V,p,n,'') for p,n in((48.3,2577),(168,3413),(302.9,3691),(397.3,3898),(75.2,2683),(110,2785),(29.5,2389))]
for i,(d,md,vol,p,n,note) in enumerate(BG,2): put(fl,i,[D(2026,12,d),md,vol,43,p,n,f'=D{i}*F{i}/C{i}/1000',f'=E{i}/G{i}',note or None],{1:'yyyy-mm-dd',3:'0.0',5:'0',6:'#,##0',7:'0.0',8:'0.0'})
for i,r in enumerate(rows('2026-12-24-baffle-pressure/steps.csv'),2): put(fp,i,[int(r['volts']),float(r['baffle_on_pa']),float(r['baffle_off_pa'])],{2:'0.0',3:'0.0'})
for i,r in enumerate(RD,2): put(rs,i,r,{1:DTF,7:'0',9:'#,##0',10:'#,##0',11:'#,##0',12:'0.0'})
for i,r in enumerate(LG,2): put(lg,i,r,{1:DTF,7:'#,##0',8:'#,##0',9:'#,##0'})
for i,r in enumerate(PL,2): put(pg,i,r,{1:DTF,3:'0.0',4:'0.0',5:'0.0'})
TS=[('23 Dec',N['v'],BF,'One layer, 74 mm holder, 3-12 V, then the same after isopropyl alcohol','Fresh: 0.11% through at 3 V, 9.4% at 12 V. After IPA: 37-51% at every voltage','2026-12-23-bfe99-25gsm'),
('23-24 Dec',N['o'],BF,'One layer in a smoky room for 14 h','About 7% through at the start and 25% by morning. The outlet counter was moved at 02:28','2026-12-24-bfe99-degradation'),
('24 Dec',N['3'],BF,'60 mm holder, 3, 5 and 10 V','At 5 V: 1.6% through in room air, 2.1% in incense, 39% after IPA','2026-12-24-bfe99-small-holder'),
('24 Dec',N['4'],BF,'One layer, incense at the fan inlet, swept at 3, 5 and 10 V after each burst','At 5 V: 1.5% to 16.5% through after 1,908 mg/m², 43% of QF kept','2026-12-24-bfe99-direct-incense'),
('24 Dec',N['2'],BF,'Two layers loaded together at 7 V, each swept alone before and after','@two','2026-12-24-bfe99-two-layer'),
('24 Dec','BFE99 bag fills',BF,'Resistance from timed bag fills','6.0 and 6.2 Pa per cm/s with the small bag, 7.8 and 10 with the big one. Not settled','2026-12-24-bfe99-resistance'),
('24 Dec','Fan pressure sweep','-','Old fan, 2-15 V','Warm: 5.4 Pa at 3 V, 17.6 at 5 V, 25.9 at 6 V, 69 at 10 V','2026-12-24-baffle-pressure'),
('24-25 Dec',N['p'],BF,'Meltblown, PTFE, meltblown, loaded together','The back layer read the same as fresh pieces, so particles do the damage, not vapour','2026-12-25-bfe99-ptfe-between'),
('25 Dec',N['5'],BF,'Five layers loaded together at 11 V, each swept alone at 5 V','@five','2026-12-25-bfe99-five-layer'),
('25 Dec',N['f'],'Fulio PTFE','Bag fills at 69-388 Pa; incense at the fan inlet at 5, 10 and 15 V','About 22 to 30 Pa per cm/s, rising with pressure. No particles at the outlet in 2 min at 15 V','2026-12-25-ptfe-fulio-140313SL'),
('26 Dec',N['t'],TE,'One layer, incense at the fan inlet, swept at 6 V after each burst','0.058% to 21% through after 5,266 mg/m², 21% of QF kept','2026-12-26-sample8-teda-p3'),
('26 Dec',N['u'],'-','Open counter beside one covered with PTFE with a small hole','Real count = displayed / (1 - 0.43 x displayed in millions). At 500,000/L displayed the real count is 1.27 times that','2026-12-26-undercount'),
('26 Dec',N['i'],TE,'One layer swept, then again after isopropyl alcohol','At 6 V: 0.115% to 53% through, 9% of QF kept','2026-12-26-sample8-ipa'),
('26 Dec',N['s'],TE,'One layer at 6 V','93% of QF kept after 6,155 mg/m² of dry salt, 82% after at least 2,644 more sprayed into the fan','2026-12-26-salt'),
('26 Dec','TEDA bag fills',TE,'Resistance from seven bag fills','4.4 Pa per cm/s at 29 Pa, rising to 7.2 at 397 Pa','2026-12-26-sample8-resistance'),
('26 Dec',N['sp'],TE,'Two layers loaded at 10 cm/s, another two at 31 cm/s','At 830 mg/m² the front layer keeps 66% at 10 cm/s and about 59% at 31. The layer behind keeps 91% and about 93%','2026-12-26-sample8-speed'),
('27 Dec',N['abc'],TE,'Three layers loaded at about 15 Pa across the stack','Front layer keeps 77%, the one behind 93%. The third read better than fresh, not explained','2026-12-27-sample8-slow'),
('27 Dec - 1 Jan',N['l'],TE,'Three layers at 450 Pa, a fourth piece kept out as a control','After 708 mg/m² the front layer keeps 88% against the control, the two behind 99%. After 1,045 mg/m² it keeps 74% and the two behind 97% and 96%; the control was not swept that day','2026-12-27-sample8-long-run'),
('28 Dec',N['w'],'Paper towel','Three fan voltages, speed not measured','53% through at 5 V, 40% at 7.8 V, 28% at 12 V. Rough','2026-12-28-paper-towel')]
def P(k): r=SW[pos[k]-2]; return r['outlet']/r['inlet']
kept=lambda k:100*math.log(P(k))/math.log(P(SW[pos[k]-2]['fresh']))
two_=[[kept(('2',BF,p,'After incense',v)) for v in('3','5','10')] for p in'AB']; five=[kept(('5',BF,f'new {i}','After 27 min of incense','5')) for i in range(1,6)]
fill={'@two':f"Front layer keeps {min(two_[0]):.0f}-{max(two_[0]):.0f}% of its QF, back layer {min(two_[1]):.0f}-{max(two_[1]):.0f}%",'@five':'QF kept after 27 min, front to back: '+', '.join(f'{x:.0f}' for x in five)+'%'}
for i,r in enumerate(TS,2):
    put(te,i,[*r[:4],fill.get(r[4],r[4]),'open']); c=te.cell(i,6); c.hyperlink=GIT+r[5]; c.font=Font(name='Arial',size=10,color='0563C1',underline='single')
    for j in(4,5): te.cell(i,j).alignment=Alignment(wrap_text=True,vertical='top')
    for j in(1,2,3,6): te.cell(i,j).alignment=Alignment(vertical='top')
# summary table
for c,w in zip('ABCDEFGHI',(12,8,13,11,18,16,11,19,17)): sm.column_dimensions[c].width=w
sm['A1']='Filter media tests'; sm['A1'].font=Font(name='Arial',size=14,bold=True)
sm['A2']='0.3 µm, one layer. Speeds are worked out from the fan voltage, not measured in the runs.'; sm['A2'].font=BASE
for j,t in enumerate(['Medium','Fan (V)','Speed (cm/s)','Fresh, through','Most incense so far, through','Incense dose (mg/m²)','After IPA, through','QF kept, incense','QF kept, IPA'],1):
    c=sm.cell(4,j,t); c.font=Font(name='Arial',size=10,bold=True,color='FFFFFF'); c.fill=HF; c.alignment=Alignment(wrap_text=True,vertical='center')
for i,(md,v,t,p,last,ipa) in enumerate([(BF,v,'4','4','After burst 10',[('3',BF,q,'After IPA',v) for q in'123']) for v in('3','5','10')]+[(TE,'6','t','T1','After burst 9',[('i',TE,'T2','After IPA','6')])],5):
    a,b=pos[(t,md,p,'Fresh',v)],pos[(t,md,p,last,v)]; q=[pos[k] for k in ipa]; av=lambda col:f"=AVERAGE({','.join(f'Sweeps!{col}{x}' for x in q)})" if len(q)>1 else f'=Sweeps!{col}{q[0]}'
    put(sm,i,[md,int(v),f'=Sweeps!L{a}',f'=Sweeps!O{a}',f'=Sweeps!O{b}',f'=Sweeps!H{b}',av('O'),f'=Sweeps!S{b}',av('S')],{3:'0.0',4:'0.00%',5:'0.0%',6:'#,##0',7:'0%',8:'0%',9:'0%'})
# chart data: QF kept against dose, then through against dose, then logs against speed
r=2; blocks={}
def block(col,items,name,x='H',y='S'):
    global r; a=r
    for k,yy in items: put(cd,r,[f'=Sweeps!{x}{pos[k]}']+[None]*(col-2)+[yy if yy is not None else f'=Sweeps!{y}{pos[k]}'],{1:'#,##0' if x=='H' else '0.0',col:'0%' if y=='S' else '0.000%' if y=='O' else '0.00'}); r+=1
    blocks[name]=(a,r-1)
k4=lambda n,v='5':('4',BF,'4',f'After burst {n}' if n else 'Fresh',v); kt=lambda n:('t',TE,'T1',f'After burst {n}' if n else 'Fresh','6')
start=r; block(2,[(k4(n),1 if n==0 else None) for n in range(11)],'q1'); block(3,[(kt(n),1 if n==0 else None) for n in range(10)],'q2'); ks=[('s',TE,'T3',x,'6') for x in('Fresh','After first salt','After more salt','After salt sprayed into the fan')]
block(4,[(ks[0],1),(ks[1],None),(ks[2],None)],'q3'); block(5,[(ks[2],None),(ks[3],None)],'q4')
con=[x['key'] for x in SW if x['piece']=='L-control']; one=[x['key'] for x in SW if x['piece']=='L-1']; block(6,[(one[0],1),(one[1],f'=Sweeps!S{pos[one[1]]}/Sweeps!S{pos[con[1]]}'),(one[2],f'=Sweeps!S{pos[one[2]]}/Sweeps!S{pos[con[2]]}'),(one[3],f'=Sweeps!S{pos[one[3]]}/AVERAGE('+','.join(f"Sweeps!S{pos[x['key']]}" for x in SW if x['piece'] in('L-2','L-3') and x['state']=='After 117 h')+')')],'q5')   # no control on 1 Jan: against the two layers behind; blocks['kept']=(start,r-1)
def head(names):
    global r; r+=1
    for j,t in enumerate(names,1): c=cd.cell(r,j,t); c.font=Font(name='Arial',size=10,bold=True,color='FFFFFF'); c.fill=HF; c.alignment=Alignment(wrap_text=True)
    r+=1; return r
a=head(['Dose (mg/m²)','BFE99, 5 V, incense','TEDA P3, 6 V, incense','BFE99, 5 V, after IPA','TEDA P3, 6 V, after IPA']); block(2,[(k4(n),None) for n in range(11)],'t1',y='O'); block(3,[(kt(n),None) for n in range(10)],'t2',y='O')
for col,cell in((4,'=Summary!G6'),(5,'=Summary!G8')):
    for x in(0,5500): put(cd,r,[x]+[None]*(col-2)+[cell],{1:'#,##0',col:'0.0%'}); r+=1
blocks['through']=(a,r-1)
a=head(['Speed (cm/s)','BFE99, fresh','TEDA P3, fresh'])
for col,md in((2,BF),(3,TE)):
    fr=sorted((x for x in SW if x['med']==md and x['state']=='Fresh' and x['layers']==1 and x['air']!='room air'),key=lambda x:x['pa']); block(col,[(x['key'],None) for x in fr],f'f{col}',x='L',y='Q')
blocks['speed']=(a,r-1); cd.cell(1,1).value='Dose (mg/m²)'
for ws in(te,sp,bs,rs,lg,pg): ws.auto_filter.ref=f'A1:{CL(ws.max_column)}{ws.max_row}'
out=sys.argv[1]; wb.save(out)
print({ws.title:(ws.max_row,ws.max_column) for ws in wb}); print(blocks,'size',os.path.getsize(out)); print(fill)
if len(sys.argv)>2:                                        # check against the values already in the notes
    old={}
    for x in rows('2026-12-28-logpf-vs-speed/sweeps.csv'): old.setdefault((x['material'][:4],x['piece'],x['state'],x['volts'] or x['pressure_pa']),float(x['through_pct']))
    mp={'23 Dec':('v','0'),'small holder 1':('3','1'),'small holder 2':('3','2'),'small holder 3':('3','3'),'piece 4':('4','4'),'two-layer A':('2','A'),'two-layer B':('2','B'),'PTFE between, front':('p','front'),'PTFE between, back':('p','back'),'loading piece':('t','T1'),'IPA piece':('i','T2'),'2A':('sp','2A'),'2B':('sp','2B')}
    bad=0
    for (md,pc,state,v),o in old.items():
        t,p=mp[pc]; md=BF if md[0]=='B' else TE; c=[x for x in SW if x['key'][0]==t and x['piece']==p and x['med']==md and (str(x['v'])==v if t!='sp' else (x['pa']>100)==(float(v)>100))]
        stt={'fresh':'Fresh','fresh, room air':'Fresh, room air','discharged':'After IPA','loaded':'After incense','443 mg/m2':'After incense at 31 cm/s','1,428 mg/m2':'After more incense at 31 cm/s'}.get(state) or 'After burst '+str(int(state[-2:]))
        if t=='p': stt='After incense'
        x=next(x for x in c if x['state']==stt); n=100*x['outlet']/x['inlet']
        if abs(n/o-1)>.02: bad+=1; print('differs',pc,state,v,o,round(n,4))
    print(len(old),'checked,',bad,'differ by more than 2%')
    for k in(('t',TE,'T1','After burst 9','6'),('t',TE,'T1','After burst 1','6'),('s',TE,'T3','After more salt','6'),('s',TE,'T3','After salt sprayed into the fan','6'),('sp',TE,'1A','After incense at 10 cm/s','50'),('sp',TE,'1B','After incense at 10 cm/s','50'),('abc',TE,'A','After second burn','100'),('abc',TE,'B','After second burn','100'),one[1],one[2],con[1],con[2]): print(k,f'{100*P(k):.3f}% kept {kept(k):.1f}')
    print('total doses',{b['key']:round(sum(filter(None,(b['dose'],b['room'])))) for b in BN if b['dose']})
