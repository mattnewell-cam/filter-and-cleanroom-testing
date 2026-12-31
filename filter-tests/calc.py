"""The filter-test calculations on their own, no packages needed. The method is in README.md next to this file.

python calc.py sweep --inlet 598879 583568 --outlet 943 980 873 809 833 827 926 857 1106 1043 1088 1035 971 --pa 100.5 --fresh-logs 3.27 --fresh-pa 98.8
python calc.py speed --medium teda --pa 150
python calc.py room  --pm25 6.27 --hours 22.63 --cms 25.7
python calc.py burst --readings 0:12000 8:45000 16:90000 --before 0.058 --after 0.323 --cms 6.0 --k 609
python calc.py bag   --width 47 --length 49.7 --log 2026-12-26-sample8-resistance/pressure.csv --start 2026-12-26T21:43:01.9 --end 2026-12-26T21:43:13.5
python calc.py check      reproduces results already in the notes
"""
import argparse,csv,math,statistics as st
from datetime import datetime
from pathlib import Path
MATCH=.947; TAU=4.30e-7; EXP=.245; HOLDER=43.   # inlet counter to outlet counter; undercount; logs ~ pressure^-EXP; cm2, 74 mm holder (60 mm: 28.3)
def real(shown,match=1.): c=shown*match; return c/(1-TAU*c)
def sweep(inlet,outlet,pa=None,match=MATCH):
    """0.3 um counts per litre as displayed. match multiplies the inlet counter's readings."""
    i=st.mean(real(x,match) for x in inlet); y=[real(x) for x in outlet]; o=st.mean(y); p=o/i
    scatter=st.stdev(y)/math.sqrt(len(y))/o if len(y)>1 else 0; counting=1/math.sqrt(max(sum(outlet)/30,1))      # one particle shows as 30/L
    return dict(inlet=i,outlet=o,through=p,pf=1/p,logs=-math.log10(p),qf=-1000*math.log(p)/pa if pa else None,error=max(scatter,counting))
def kept(logs,fresh_logs,pa=1.,fresh_pa=1.): return logs/fresh_logs*(pa/fresh_pa)**EXP
def speed(medium,pa): return pa/6.1 if medium=='bfe99' else (pa/2.68)**(1/1.24)      # cm/s through ONE layer; pa is per layer
def room(pm25,hours,cms): return pm25*cms*.036*hours                                  # mg/m2
def burst(readings,before,after,cms,k):
    """readings: (seconds, outlet 0.3 um per L as displayed). before, after: fraction through. k: ug/m3 of PM2.5 per million/L of real count. ln(through) rises in a straight line with dose."""
    r=[(t,real(c)) for t,c in readings]; area=sum((b[0]-a[0])*(a[1]+b[1])/2 for a,b in zip(r,r[1:])); p=before if before==after else (after-before)/math.log(after/before)
    return area/p*k/1e6*cms/100/1000
def bag_litres(w,l): w,l=sorted((w,l)); return (w*w*l/math.pi-.112*w**3)/1000          # flat size in cm between the seams
def bag(litres,log,start,end,holder=HOLDER):
    """Pa per cm/s, before taking off the bag's leak, so an upper limit."""
    d=[(datetime.fromisoformat(r['time']),abs(float(r['pressure_pa']))) for r in csv.DictReader(open(log))]; d=[x for x in d if start<=x[0]<=end]
    return holder*sum((b[0]-a[0]).total_seconds()*(a[1]+b[1])/2 for a,b in zip(d,d[1:]))/litres/1000
def show(r): return f"inlet {r['inlet']:,.0f}/L and outlet {r['outlet']:,.0f}/L real; {100*r['through']:.3f}% through (+-{100*r['error']:.0f}% of that), PF {r['pf']:,.0f}, {r['logs']:.2f} logs"+(f", QF {r['qf']:.0f} /kPa" if r['qf'] else '')
def check():
    H=Path(__file__).resolve().parent; L=H/'2026-12-27-sample8-long-run'; T=H/'2026-12-26-sample8-teda-p3'; rd=lambda f:list(csv.DictReader(open(f,encoding='utf-8-sig'))); n=lambda s:[float(x) for x in s.split()]; out=[]
    def ok(name,got,want): out.append(abs(got/want-1)<.015); print(f"{'ok ' if out[-1] else 'BAD'} {name}: {got:.4g}, notes {want}")
    f,a=(next(r for r in rd(L/x) if r['piece']=='1') for x in('fresh.csv','after.csv')); F=sweep(n(f['inlet_before']+' '+f['inlet_after']),n(f['outlet_03_per_L']),98.8); A=sweep(n(a['inlet_before']+' '+a['inlet_after']),n(a['outlet_03_per_L']),100.5)
    ok('long run, piece 1 fresh, % through',100*F['through'],.0534); ok('piece 1 after 23 h, % through',100*A['through'],.1283); ok('QF kept, %',100*kept(A['logs'],F['logs'],100.5,98.8),88.7); ok('speed at 150 Pa, cm/s',speed('teda',150),25.7); ok('dose over 23 h, mg/m2',room(6.27,22.63,speed('teda',150)),131)
    b=rd(T/'burst1.csv'); s=lambda t:sum(int(x)*y for x,y in zip(t.split(':'),(3600,60,1))); r=[(s(x['time']),float(x['n03'])) for x in b]; ok('TEDA burst 1 dose, mg/m2',burst([(r[0][0]-5,0)]+r,.000580,.00323,6.0,K_TEDA),118)      # the count takes about 5 s to rise before the first photo
    V=bag_litres(47,49.7); ok('small bag, L',V,23.3); ok('TEDA at 397 Pa, Pa per cm/s, leak left in',bag(V,H/'2026-12-26-sample8-resistance'/'pressure.csv',datetime(2026,12,26,21,43,1,900000),datetime(2026,12,26,21,43,13,500000)),7.28)
    print(f'{sum(out)} of {len(out)} match'); return all(out)
K_TEDA=609.                                                   # ug/m3 per million/L real, 141 settled minutes, from loading.py
if __name__=='__main__':
    q=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter); z=q.add_subparsers(dest='do',required=True)
    p=z.add_parser('sweep'); p.add_argument('--inlet',type=float,nargs='+',required=True); p.add_argument('--outlet',type=float,nargs='+',required=True); p.add_argument('--pa',type=float); p.add_argument('--fresh-logs',type=float); p.add_argument('--fresh-pa',type=float); p.add_argument('--match',type=float,default=MATCH,help='multiplies the inlet readings; 1 if one counter did both')
    p=z.add_parser('speed'); p.add_argument('--medium',choices=('teda','bfe99'),required=True); p.add_argument('--pa',type=float,required=True,help='across one layer')
    p=z.add_parser('room'); [p.add_argument('--'+x,type=float,required=True) for x in('pm25','hours','cms')]
    p=z.add_parser('burst'); p.add_argument('--readings',nargs='+',required=True,help='seconds:count'); [p.add_argument('--'+x,type=float,required=True) for x in('before','after','cms','k')]
    p=z.add_parser('bag'); p.add_argument('--width',type=float,default=47); p.add_argument('--length',type=float,default=49.7); p.add_argument('--holder',type=float,default=HOLDER); [p.add_argument('--'+x,required=True) for x in('log','start','end')]
    z.add_parser('check'); a=q.parse_args()
    if a.do=='sweep':
        r=sweep(a.inlet,a.outlet,a.pa,a.match); print(show(r))
        if a.fresh_logs: print(f"QF kept {100*kept(r['logs'],a.fresh_logs,a.pa or 1,a.fresh_pa or a.pa or 1):.0f}%")
    elif a.do=='speed': print(f'{speed(a.medium,a.pa):.1f} cm/s')
    elif a.do=='room': d=room(a.pm25,a.hours,a.cms); print(f'{d:.0f} mg/m2; the same dose takes {d/.36:,.0f} h at 1 cm/s in air at 10 ug/m3')
    elif a.do=='burst': print(f"{burst([tuple(map(float,x.split(':'))) for x in a.readings],a.before/100,a.after/100,a.cms,a.k):.0f} mg/m2")
    elif a.do=='bag': V=bag_litres(a.width,a.length); print(f'bag {V:.1f} L; at most {bag(V,a.log,datetime.fromisoformat(a.start),datetime.fromisoformat(a.end),a.holder):.2f} Pa per cm/s (leak not taken off)')
    elif not check(): raise SystemExit(1)
