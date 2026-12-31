"""Salt run, 26 Dec 2026. Counter 142 = inlet, 141 = outlet (141 x 0.947 to match 142).
Inlet counts are usable only off the saturated branch (1 um / 0.3 um <= 0.115, displayed <= 1.1M/L); undercount correction
real = displayed / (1 - 4.30e-7 x displayed) from ../2026-12-26-undercount. Outlet counts are low enough that the correction is under 8%."""
import csv, math, statistics as st
hms=lambda s:sum(int(x)*m for x,m in zip(s.split(":"),(3600,60,1)))
fmt=lambda t:f"{t//3600}:{t%3600//60:02d}:{t%60:02d}"
true=lambda d:d/(1-4.30e-7*d)
def load(p):
    return [dict(t=hms(r[1]),pm=float(r[2]),n03=float(r[5]),n05=float(r[6]),n1=float(r[7])) for r in csv.reader(open(p,encoding="utf8")) if not r[0].startswith("DATE")]
I=load("temtop_142.csv"); O=load("temtop_141.csv")
for r in csv.DictReader(open("photos.csv")): O.append(dict(t=hms(r["time"]),pm=float(r["pm25"]),n03=float(r["n03"]),n05=float(r["n05"]),n1=float(r["n1"]),photo=True))
O.sort(key=lambda r:r["t"])
for r in I: r["ok"]= r["n1"]/r["n03"]<=0.115 and r["n03"]<=1.1e6
def inlet_real(t,lag=0):
    """linear in log between the two bracketing inlet rows, only if both usable and 60 s apart or less"""
    t-=lag
    for a,b in zip(I,I[1:]):
        if a["t"]<=t<=b["t"] and b["t"]-a["t"]<=60 and a["ok"] and b["ok"]:
            w=(t-a["t"])/(b["t"]-a["t"]); return math.exp((1-w)*math.log(true(a["n03"]))+w*math.log(true(b["n03"])))
    return None
def P(r,lag=20):
    i=inlet_real(r["t"],lag)
    return None if i is None else true(0.947*r["n03"])/i
out_real=lambda r:true(0.947*r["n03"])
# ---- windows
W=[("A  17:57-17:59, before the first big burst",hms("17:57:30"),hms("17:59:30")),
   ("B  18:23-18:26, after the 18:17 burst",hms("18:23:30"),hms("18:27:00")),
   ("C  18:42-18:51, after the 18:27 burst",hms("18:42:30"),hms("18:52:00")),
   ("D  18:52-18:54",hms("18:52:30"),hms("18:55:00"))]
print("window                                   n_out  outlet/L  inlet real  through   logs   (inlet shifted 0 / 20 / 40 s)")
res={}
for name,a,b in W:
    rows=[r for r in O if a<=r["t"]<=b]
    ps={lag:[P(r,lag) for r in rows] for lag in (0,20,40)}
    use=[r for r,p in zip(rows,ps[20]) if p is not None]
    if name.startswith("A"):   # inlet not logged 17:58:23-18:05:23: use the two rows around 17:57-17:58 for every outlet reading in the window
        ia=st.mean([true(x["n03"]) for x in I if hms("17:57:00")<=x["t"]<=hms("17:58:30")])
        o=st.mean([out_real(r) for r in rows]); p=o/ia; ex=f"{len(rows):5d} {o:8.0f} {ia:10.0f}"
        res[name[0]]=p; print(f"{name:41s}{ex}  {100*p:6.3f}%  {-math.log10(p):5.2f}   (inlet = mean of 17:57:23 and 17:58:23 rows, {len(rows)} outlet readings incl. 7 photos)")
        continue
    o=st.mean([out_real(r) for r in use]); ia=st.mean([inlet_real(r["t"],20) for r in use])
    p=o/ia; res[name[0]]=p
    print(f"{name:41s}{len(use):5d} {o:8.0f} {ia:10.0f}  {100*p:6.3f}%  {-math.log10(p):5.2f}   ({', '.join(f'{100*st.mean([q for q in ps[l] if q]):.3f}%' for l in (0,20,40))})")
print()
print("per-reading penetration (outlet reading vs inlet 20 s earlier), only where the inlet is usable at both ends")
for r in O:
    if r.get("photo"): continue
    p=P(r,20)
    if p: print(f"  {fmt(r['t'])} outlet {out_real(r):8.0f}  P {100*p:6.3f}%  (+-{100/math.sqrt(max(r['n03']*0.0333,1)):.0f}% counting)")
# ---- K for salt: counter PM2.5 per million/L real count at the settled steady minutes (same definition as the incense K)
Ks=[x["pm"]/(true(x["n03"])/1e6) for x in I if hms("18:43:00")<=x["t"]<=hms("18:55:00")]
K=st.mean(Ks); print(f"\nK_salt = {K:.0f} ug/m3 per million/L real count at 0.3 um  (18:43-18:54, n={len(Ks)}, sd {st.pstdev(Ks):.0f}); incense was 555-721")

# ---- dose: outlet / penetration x speed x K, integrated over the whole outlet log (17:57:47-18:54:48; the 17:54-17:56 burst has no outlet log)
v=0.060   # m/s at 6 V: 26 Pa and the resistance measured at 29 Pa (../2026-12-26-sample8-resistance); was 0.035 assumed
ts=[(r["t"],out_real(r)) for r in O]
def dose(a,b,Pn):
    s=0
    for (t0,c0),(t1,c1) in zip(ts,ts[1:]):
        lo,hi=max(t0,a),min(t1,b)
        if hi<=lo: continue
        f=lambda t:c0+(c1-c0)*(t-t0)/(t1-t0)
        s+=(f(lo)+f(hi))/2*(hi-lo)
    return s/Pn/1e6*K*v/1e3          # (count/L x s) / P -> million/L x s  x ug/m3 per M/L x m/s = ug/m2 ; /1e3 = mg/m2
BURSTS=[("1  17:59:50-18:06:50",hms("17:59:50"),hms("18:06:50")),("2  18:06:50-18:14:00",hms("18:06:50"),hms("18:14:00")),
        ("3  18:14:00-18:23:00",hms("18:14:00"),hms("18:23:00")),("4  18:23:00-18:42:00",hms("18:23:00"),hms("18:42:00")),("after  18:42-18:54",hms("18:42:00"),hms("18:54:48"))]
print("\ndose in mg/m2 of PM2.5 (K_salt, 6.0 cm/s) for three penetrations used to work the inlet back from the outlet")
print("segment                    outlet peak   P=0.113%   P=0.067%   P=0.040%")
tot=[0,0,0]
for n,a,b in BURSTS:
    pk=max(c for t,c in ts if a<=t<=b)
    d=[dose(a,b,p) for p in (0.00113,0.00067,0.0004)]; tot=[x+y for x,y in zip(tot,d)]
    print(f"{n:27s}{pk:9.0f}   {d[0]:9.0f}  {d[1]:9.0f}  {d[2]:9.0f}")
print(f"{'total':27s}{'':9s}   {tot[0]:9.0f}  {tot[1]:9.0f}  {tot[2]:9.0f}")
# implied peak inlet
pk=max(c for t,c in ts); print(f"\noutlet peak {pk:.0f}/L real at {fmt(next(t for t,c in ts if c==pk))} -> inlet {pk/0.00113/1e6:.0f} to {pk/0.0004/1e6:.0f} M/L at P 0.113% to 0.040%")
