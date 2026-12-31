import csv,math,statistics as s
true=lambda c: c/(1-4.30e-7*c)
rows=list(csv.DictReader(open("before.csv")))
inlet=[true(float(r["n03_inlet_disp"])) for r in rows if r["n03_inlet_disp"]]
IN=s.mean(inlet)
print(f"inlet: {len(inlet)} rows, mean {s.mean([float(r['n03_inlet_disp']) for r in rows if r['n03_inlet_disp']]):.0f} displayed -> {IN:.0f} real/L\n")
# velocity: old fan's pressures (26, 57, 95 Pa, warm sweep of 24 Dec) over the resistance measured at those pressures (4.4, 4.81, 5.06 Pa per cm/s, ../2026-12-26-sample8-resistance)
V={6:6.0,9:56.91/4.81,12:95.48/5.06}
res=[]
for v in (6,9,12):
    g=[float(r["n03_outlet_raw"]) for r in rows if int(r["volts"])==v]
    o=s.mean(g)*0.947
    pen=o/IN
    lp=-math.log10(pen)
    res.append((v,V[v],len(g),o,pen*100,lp))
    print(f"{v:2d} V  {V[v]:4.2f} cm/s  n={len(g):2d}  outlet {o:6.0f}/L  through {pen*100:6.3f}%  {lp:.2f} logs")
a,b=res[0],res[-1]
al=math.log(a[5]/b[5])/math.log(b[1]/a[1])
print(f"\nlogPF ~ v^-{al:.3f}  (fit on 6 and 12 V)")
for v,vel,_,_,_,lp in res:
    print(f"   {v:2d} V predicted {res[0][5]*(vel/res[0][1])**-al:.2f} vs measured {lp:.2f}")
print("\nextrapolated to the PAPR duty point (200 L/min):")
for area in (0.2,0.3,0.4):
    vel=200/60/10/area  # cm/s
    print(f"   {area} m2 -> {vel:.2f} cm/s -> {res[0][5]*(vel/res[0][1])**-al:.2f} logs, {4.4*vel:.0f} Pa fresh")
