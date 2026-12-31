"""Blower library: P(Q) from published/lab tables, extended to zero flow.
Extension follows the slope of the last two points (a straight line runs slightly low where checkable, sources/blowers.md
sec 5) and bends over to the pressure the motor's top speed allows."""
import os, numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__))
def cap(typ, nominal):
    """Highest pressure at zero flow. PSC: measured 349 Pa at 3.5 ton, about 310 at 3 ton, about 285 at 2 ton.
    CT: 10.75 in wheel at the 1,200 rpm rating of constant-torque motors gives 423 Pa; a 10 in wheel 366 Pa."""
    if typ == "PSC": return 350.0 if nominal >= 1300 else 310.0 if nominal >= 950 else 285.0
    return 420.0 if nominal >= 1300 else 370.0
GRID = np.linspace(0, 3000, 301)            # cfm at the unit's own size
IN = 249.0

def _curve(g, cap):
    g = g.groupby("cfm", as_index=False).esp_inwc.mean().sort_values("cfm")
    q, p = g.cfm.to_numpy(float), g.esp_inwc.to_numpy(float) * IN
    if len(q) < 2: return None
    p = np.minimum.accumulate(p)             # static falls as flow rises
    out = np.interp(GRID, q, p)  # inside the table
    s0 = (p[1] - p[0]) / (q[1] - q[0]); s1 = (p[-1] - p[-2]) / (q[-1] - q[-2])
    lo, hi = GRID < q[0], GRID > q[-1]
    p0 = min(p[0] - s0 * q[0], max(cap, p[0] * 1.02))         # zero-flow pressure
    m = max(1.0, -s0 * q[0] / (p0 - p[0]))                    # matches the slope at the last table point; m > 1 when capped
    out[lo] = p0 - (p0 - p[0]) * (GRID[lo] / q[0]) ** m
    out[hi] = p[-1] + min(s1, -0.05) * (GRID[hi] - q[-1])
    return out

def library():
    d = pd.read_csv(os.path.join(HERE, "sources", "blower_curves.csv"))
    d = d[(d.cfm > 0) & (d.esp_inwc > 0)]
    rows = []
    def add(typ, role, brand, unit, nominal, g):
        c = _curve(g, cap(typ, float(nominal)))
        if c is not None: rows.append((typ, role, brand, unit, float(nominal), c))
    for (unit, tap, role, nom, brand), g in d.groupby(["unit", "tap", "tap_role", "tons_or_max_cfm", "brand"]):
        r, u = str(role).lower(), str(unit)
        num = float("".join(ch for ch in str(nom).split()[0] if ch.isdigit() or ch == ".") or 0) if str(nom)[0].isdigit() else 0
        if u.startswith("58STA"):
            add("PSC", "cool" if "cool" in r else "fan", "Carrier", u, num, g)
        elif u.startswith("ARUF"):
            t = str(tap).lower(); n = num / 12 * 400
            if "high" in t: add("PSC", "cool", "Goodman", u, n, g)
            if "low" in t or "med" in t: add("PSC", "fan", "Goodman", u, n, g)
        elif u.startswith("59SC5A"):
            if "continuous fan" in r: add("CT", "fan", "Carrier", u, num, g)
            if "cool" in r: add("CT", "cool", "Carrier", u, num, g)
        elif u.startswith("GM9S"):
            if tap == "F01": add("CT", "fan", "Goodman", u, num, g)
            if tap == "F05": add("CT", "cool", "Goodman", u, num, g)
        elif u.startswith("S8X1"):
            if "fan-only" in r: add("CT", "fan", "Trane", u, num * 400, g)
            if "cool" in r: add("CT", "cool", "Trane", u, num * 400, g)
    return pd.DataFrame(rows, columns=["type", "role", "brand", "unit", "nominal", "curve"])

if __name__ == "__main__":
    L = library()
    at = lambda c, q: np.interp(q, GRID, c)
    for k, g in L.groupby(["type", "role", "brand"]):
        C = np.stack(g.curve)
        s = lambda q: "%4.0f (%3.0f-%3.0f)" % ((np.median([at(c, q) for c in C]),) + tuple(np.percentile([at(c, q) for c in C], [0, 100])))
        print(k, "n", len(g), "nominal", int(g.nominal.min()), int(g.nominal.max()), "| Pa at 0:", s(0), "| 300:", s(300), "| 600:", s(600))
