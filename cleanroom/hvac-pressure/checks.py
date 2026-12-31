"""Input sanity, sensitivity runs, and comparison with measurements."""
import sys, numpy as np
from concurrent.futures import ThreadPoolExecutor
from us_homes import P, run, pct
B = dict(P, n=20000)
d = run(B, "cool", detail=True)
print("supply CFM25 incl. tape residue, all:", pct(d.c25), "| tons", pct(d.tons * 10) / 10, "| ft2 per system", pct(d.ft2))
print("by era median:", d.groupby("era").c25.median().round().to_dict())
cases = {"base": {}, "leakage x0.7": dict(leak_x=.7), "leakage x1.5": dict(leak_x=1.5), "exponent 0.5": dict(n_leak=.5), "exponent 0.65": dict(n_leak=.65),
 "tape 3x leakier": dict(tape_cfm25=(30., .7)), "upstream loss -40% (furnace filter out)": dict(loss_med=162 * .6), "upstream loss +40%": dict(loss_med=162 * 1.4),
 "no cutback": dict(ca_cutback=0.), "all const-airflow cut back": dict(ca_cutback=1.), "no Trane fan tap": dict(brand_w={"Trane": 1e-9}), "half Trane": dict(brand_w={"Trane": 2.}),
 "room 50 cfm": dict(q_room=50.), "room 100 cfm": dict(q_room=100.)}
with ThreadPoolExecutor(4) as ex:
    out = list(ex.map(lambda kv: (kv[0], [pct(run(dict(B, **kv[1]), m)) for m in ("fan", "cool")]), cases.items()))
print("%-42s %-26s %s" % ("case", "fan-only p10 25 50 75 90", "cooling speed"))
for k, (a, b) in out: print("%-42s %-26s %s" % (k, " ".join(map(str, a)), " ".join(map(str, b))))
# Test house: about 40 Pa at the vent
print("\nLike the test house (1,000-2,000 ft2, built before 2000): chance of <=45 Pa, and median")
for mode in ("fan", "cool"):
    for taped in (True, False):
        for q in (22., 150.):
            e = run(B, mode, taped, q_room=q, detail=True); e = e[(e.ft2 > 1000) & (e.ft2 < 2000) & e.era.isin(["pre-1980", "1980-99"])]
            print(f"  {mode:5s} {'taped' if taped else 'closed only':12s} vent flow {q:3.0f} cfm: {100*np.mean(e.vent<=45):3.0f}%  median {e.vent.median():3.0f} Pa")
