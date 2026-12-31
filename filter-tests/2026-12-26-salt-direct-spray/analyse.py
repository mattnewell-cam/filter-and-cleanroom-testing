"""Salt sprayed straight into the blower inlet, 26 Dec 2026, about 19:58-20:03. Counters swapped against the box run:
142 is now behind the filter (reads 900-1,800/L while 141 reads 500,000+), 141 is the inlet. 141 x 0.947 to match 142."""
import csv, math, statistics as st, sys, os, io, contextlib
H=os.path.dirname(os.path.abspath(__file__)); S=os.path.join(H,'..','2026-12-26-salt'); sys.path.insert(0,S)
cwd=os.getcwd(); os.chdir(S)
with contextlib.redirect_stdout(io.StringIO()): import dose_curve as DC
os.chdir(cwd); A=DC.A
hms=A.hms; fmt=A.fmt; true=A.true
def load(p): return [dict(t=hms(r[1]),pm=float(r[2]),n03=float(r[5]),n05=float(r[6]),n1=float(r[7])) for r in csv.reader(open(os.path.join(H,p),encoding="utf8")) if not r[0].startswith("DATE")]
I=[r for r in load("temtop_141.csv") if r["t"]>hms("19:30:00")]; O=[r for r in load("temtop_142.csv") if r["t"]>hms("19:30:00")]
for r in I: r["ok"]=r["n1"]/r["n03"]<=0.115 and r["n03"]<=1.1e6; r["real"]=true(0.947*r["n03"])
def inlet(t):
    for a,b in zip(I,I[1:]):
        if a["t"]<=t<=b["t"] and a["ok"] and b["ok"]:
            w=(t-a["t"])/(b["t"]-a["t"]); return math.exp((1-w)*math.log(a["real"])+w*math.log(b["real"]))
print("after the spray: outlet reading / inlet at the same moment")
P=[]
for r in O:
    i=inlet(r["t"])
    if i: P.append((r["t"],r["n03"]/i)); print(f"  {fmt(r['t'])} outlet {r['n03']:6.0f}  inlet real {i:9.0f}  through {100*r['n03']/i:.3f}%")
late=[p for t,p in P if t>=hms("20:08:00")]; PD=st.mean(late)
print(f"20:08-20:11, inlet steady: {100*PD:.3f}% through (n={len(late)}, sd {100*st.stdev(late):.3f}), {-math.log10(PD):.2f} logs")
PA,PC=DC.PA,DC.PC
print(f"QF kept against window A of the box run ({100*PA:.3f}%): {100*math.log(PD)/math.log(PA):.0f}%   (window C was {100*math.log(PC)/math.log(PA):.0f}%)")
# dose seen by the outlet counter during the spray, ln P linear in dose from window C's penetration to PD
START=hms("19:57:30")                      # spray began (the tester); outlet taken to rise in a straight line from its settled level to the first logged reading
ts=[(START,1300.0)]+[(r["t"],true(r["n03"])) for r in O if r["t"]<=hms("20:05:28")]
Aint=sum((b[0]-a[0])*(a[1]+b[1])/2 for a,b in zip(ts,ts[1:]))
for p0,lab in ((PC,"from window C's 0.113%"),(DC.A.res['D'],"from window D's 0.089%")):
    Pm=(PD-p0)/math.log(PD/p0); d=Aint/Pm/1e6*A.K*A.v/1e3
    print(f"outlet integral {Aint/1e6:.1f} M/L s over {fmt(ts[0][0])}-{fmt(ts[-1][0])}; mean P {100*Pm:.3f}% ({lab}) -> dose {d:.0f} mg/m2 PM2.5-equivalent")
print("outlet during the spray: 1 um / 0.3 um =",[round(r['n1']/r['n03'],4) for r in O if r['t']<=hms('20:03:00')],"; peak",max(r['n03'] for r in O))
DOSE=Aint/((PD-PC)/math.log(PD/PC))/1e6*A.K*A.v/1e3
