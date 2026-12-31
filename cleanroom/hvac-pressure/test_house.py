"""The test house: about 40 Pa at the vent on cooling, every visible vent taped (28 Dec 2026).
1. How likely is 45 Pa or less, by vents missed and air escaping at the filter.  2. How far one such house moves the national figures."""
import numpy as np
from concurrent.futures import ThreadPoolExecutor
from us_homes import P, run, pct
B = dict(P, n=20000)
def like(p, q=22., tol=8.0):
    d = run(p, "cool", True, q_room=q, detail=True)
    d = d[(d.ft2 > 1000) & (d.ft2 < 2000) & d.era.isin(["pre-1980", "1980-99"])]
    return d, float(np.mean(np.exp(-.5 * ((d.vent - 40) / tol) ** 2)))
print("missed open vents | vent flow cfm | median Pa | % at 45 Pa or less")
for k in (0, 1, 2, 3, 4):
    for q in (22., 150.):
        d, _ = like(dict(B, open_vents=k), q); print(f"{k:17d} | {q:13.0f} | {d.vent.median():9.0f} | {100*np.mean(d.vent<=45):4.0f}")
d, _ = like(B); s = d[(d.vent > 30) & (d.vent < 50)]
print("simulated homes that do read 30-50 Pa: supply CFM25", pct(s.c25), "against", pct(d.c25), "| motors", s.type.value_counts(normalize=True).round(2).to_dict())
# national leakage multiplier: prior log-normal, sd 0.35 (the stock median is known to roughly +/-40%)
xs = np.exp(np.linspace(-.9, .9, 13)); prior = np.exp(-.5 * (np.log(xs) / .35) ** 2)
with ThreadPoolExecutor(4) as ex:
    A = list(ex.map(lambda x: like(dict(B, leak_x=x))[1], xs)); A150 = list(ex.map(lambda x: like(dict(B, leak_x=x), 150.)[1], xs))
    R = {m: np.array(list(ex.map(lambda x: np.percentile(run(dict(B, leak_x=x), m), [10, 25, 50]), xs))) for m in ("fan", "cool")}
for name, L in (("prior only", np.ones(len(xs))), ("Test house, tight filter", A), ("Test house, 150 cfm at the filter", A150)):
    w = prior * np.array(L); w /= w.sum()
    print(f"{name:30s} leakage x{np.exp((w*np.log(xs)).sum()):.2f} | p10 p25 p50  fan-only", (w @ R["fan"]).round(), " cooling", (w @ R["cool"]).round())
