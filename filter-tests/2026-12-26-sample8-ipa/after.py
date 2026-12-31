import csv,math,statistics as s
true=lambda c: c/(1-4.30e-7*c)
rows=list(csv.DictReader(open("after.csv")))
out=[float(r["n03_outlet_raw"]) for r in rows if r["n03_outlet_raw"]]
inn=[float(r["n03_inlet_disp"]) for r in rows if r["n03_inlet_disp"]]
O=true(s.mean(out))*0.947; I=true(s.mean(inn))
print(f"outlet {s.mean(out):,.0f} disp -> {true(s.mean(out)):,.0f} real -> {O:,.0f} after x0.947  (n={len(out)}, spread {min(out):,.0f}-{max(out):,.0f})")
print(f"inlet  {s.mean(inn):,.0f} disp -> {I:,.0f} real  (n={len(inn)})")
pen=O/I; print(f"\nthrough {pen*100:.1f}%   {-math.log10(pen):.2f} logs")
before=2.94
print(f"before IPA at 6 V: {before} logs -> keeps {-math.log10(pen)/before*100:.0f}% of the quality factor")
print("\nBFE99 25 gsm at 5 V (24 Dec): charged 2.25% = 1.65 logs, discharged 40% = 0.40 logs -> keeps 24%")
