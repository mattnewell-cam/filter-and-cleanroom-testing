"""Predictions to compare with house tests: all vents taped but one, about 22 cfm through it.  -> predictions.csv"""
import numpy as np, pandas as pd, json
from us_homes import P, run
order = ["pre-1980", "1980-99", "2000-09", "2010-15", "2016+", "mobile"]
out, cdf = [], {}
for mode in ("fan", "cool"):
    d = run(P, mode, detail=True)
    x = np.arange(0, 401, 10); cdf[mode] = [round(100 * float(np.mean(d.vent >= t)), 1) for t in x]
    for e in order:
        for t in ("any", "PSC", "CT", "CA"):
            v = d[(d.era == e) & ((d.type == t) | (t == "any"))].vent
            if len(v) > 150: out.append([e, t, mode, len(v), *np.percentile(v, [10, 50, 90]).round().astype(int)])
    leak = d.cfm - 22
    print(mode, "leak flow cfm", np.percentile(leak, [25, 50, 75]).round(), "| area factor vs 200 Pa at p50,p25,p10:", [round((190 / max(np.percentile(d.vent, p) - 10, 1)) ** .7, 1) for p in (50, 25, 10)])
T = pd.DataFrame(out, columns=["built", "motor", "setting", "n", "p10", "p50", "p90"]); T.to_csv("predictions.csv", index=False)
print(T[T.motor == "any"].to_string(index=False)); print(json.dumps(cdf))
