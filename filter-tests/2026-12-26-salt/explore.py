import csv
def hms(s): h,m,x=map(int,s.split(":")); return h*3600+m*60+x
def load(p):
    out=[]
    for r in csv.reader(open(p,encoding="utf8")):
        if r[0].startswith("DATE"): continue
        out.append(dict(t=hms(r[1]),pm=float(r[2]),n03=float(r[5]),n05=float(r[6]),n1=float(r[7]),rh=float(r[11])))
    return out
true=lambda d: d/(1-4.30e-7*d)
I=load("temtop_142.csv"); O=load("temtop_141.csv")
print("INLET 142: time  d03   r05   r1   branch   real(if usable)")
for r in I:
    r05=r["n05"]/r["n03"]; r1=r["n1"]/r["n03"]
    br="usable" if (r1<=0.115 and r["n03"]<=1.1e6) else ("saturated" if r1>0.35 else "peak/ambiguous")
    print(f"{r['t']//3600}:{r['t']%3600//60:02d}:{r['t']%60:02d} {r['n03']:9.0f} {r05:5.2f} {r1:5.3f}  {br:15s} {true(r['n03']) if br=='usable' else float('nan'):10.0f}")
