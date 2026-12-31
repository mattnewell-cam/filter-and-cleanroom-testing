"""Vent pressure across US homes with a ducted central system: one room's vent open, every other vent taped shut.
Monte Carlo over RECS 2020 homes (house type x year built x blower age x floor area). Output in Pa at the open vent.
python us_homes.py            -> tables + results.csv"""
import os, sys, json, numpy as np, pandas as pd
from blowers import library, GRID, HERE
from network import N_LEAK

P = dict(
    n=60000, seed=1,
    q_room=22.0,            # cfm: a taped test bedroom at 10 Pa (617 L/min)
    loss_med=162.0, loss_sd=0.27,     # Pa, return + filter + coil at as-found airflow, lognormal (101 homes)
    loss_ah=0.67,           # air handlers: coil is inside the unit's own rating (coil = 54 of 162 Pa)
    asfound=322 / 400,      # as-found airflow / nominal
    m_loss=1.9,
    tape_cfm25=(10.0, 0.7), # what still leaks past ALL the taped vents: median, log-sd (assumed)
    untaped_per_reg=14.4,   # CFM25 per closed but untaped register (LBNL-54005: 144 for ten)
    ca_plim=(310.0, 25.0),  # Pa where a constant-airflow motor hits its limit
    ca_p0=(430.0, 40.0),    # its zero-flow pressure
    ca_cutback=0.25,        # share of constant-airflow units that cut back at about 200 Pa (assumed; Lennox documents it)
    ca_fan=0.45,            # fan-only airflow / cooling airflow
    psc_fan_low=0.5,        # share of PSC systems whose fan-only runs a lower tap
    # supply CFM25 per 100 ft2, (median, log-sd): sources/ducts.md sec 4 medians / its floor areas; sd from its p10-p90
    leak={"pre-1980": (15.0, .63), "1980-99": (10.0, .61), "2000-09": (7.6, .72), "2010-15": (5.2, .76),
          "2016+": (3.6, .80), "mobile": (14.0, .71)},
    leak_x=1.0,             # multiplier for sensitivity runs
    n_leak=N_LEAK,
    open_vents=0,           # vents missed, i.e. left fully open: each passes 100 cfm at 25 Pa (one 6 in branch)
)
AGES = ["<2 yr", "2-4 yr", "5-9 yr", "10-14 yr", "15-19 yr", "20+ yr"]
AREA = {"<1000": 800, "1000-1499": 1250, "1500-1999": 1750, "2000-2499": 2250, "2500-2999": 2750, "3000-3999": 3400, "4000+": 4800}

def stock():
    s = pd.read_csv(os.path.join(HERE, "sources", "stock.csv"))
    j = s[s.quantity.str.startswith("joint distribution")].copy()
    j["house"] = j.category.str.extract(r"house=([^;]+)")[0].str.strip()
    j["built"] = j.category.str.extract(r"built=(.+)$")[0].str.strip()
    j["age"] = j.subcategory.str.extract(r"blower_age=([^;]+)")[0].str.strip()
    j["area"] = j.subcategory.str.extract(r"area_ft2=(.+)$")[0].str.strip()
    m = s[s.quantity == "modelled motor share, end of 2026"].copy()
    m["age"] = m.category.str.replace("blower age ", "")
    share = m.pivot_table(index="age", columns="subcategory", values="value", aggfunc="first").astype(float)
    return j.assign(w=j.value.astype(float))[["house", "built", "age", "area", "w"]], share

def era(built, house):
    if "mobile" in house: return "mobile"
    y = int("".join(ch for ch in built if ch.isdigit())[:4] or 1949) if "efore" not in built else 1949
    return "pre-1980" if y < 1980 else "1980-99" if y < 2000 else "2000-09" if y < 2010 else "2010-15" if y < 2016 else "2016+"

def run(P, mode="fan", taped=True, q_room=None, detail=False):
    r = np.random.default_rng(P["seed"]); n = P["n"]
    j, share = stock()
    d = j.iloc[r.choice(len(j), n, p=(j.w / j.w.sum()).to_numpy())].reset_index(drop=True)
    d["era"] = [era(b, h) for b, h in zip(d.built, d.house)]
    ft2 = d.area.map(AREA).to_numpy(float) * np.exp(r.normal(0, .12, n))
    # second system: New York 0 / 23 / 37 %
    two = r.random(n) < np.select([ft2 < 1500, ft2 < 3000, ft2 < 4000], [0, .08, .23], .37)
    ft2s = np.where(two, ft2 / 2, ft2)
    # size: midway between New York (2018) and Florida (1995) fits, standard half-ton steps
    tons = np.clip(np.round(2 * (0.5 * (1.42 + .00073 * ft2s) + 0.5 * (1.12 + ft2s / 887) + r.normal(0, .6, n))) / 2, 1.5, 5)
    nom = 400 * tons
    # motor type by blower age
    S = share.loc[d.age, ["PSC", "constant-torque ECM", "constant-airflow ECM"]].to_numpy()
    u = r.random(n); typ = np.where(u < S[:, 0], "PSC", np.where(u < S[:, 0] + S[:, 1], "CT", "CA"))
    # fan curve on a common grid
    L = library(); F = np.zeros((n, len(GRID))); brand = np.array([""] * n, object)
    scale = np.ones(n)
    for t in ("PSC", "CT"):
        role = np.full(n, mode, object)
        if t == "PSC" and mode == "fan": role = np.where(r.random(n) < P["psc_fan_low"], "fan", "cool")
        for ro in ("fan", "cool"):
            lib = L[(L.type == t) & (L.role == ro)]
            brands = sorted(lib.brand.unique())
            idx = np.where((typ == t) & (role == ro))[0]
            if not len(idx): continue
            bw = np.array([P.get("brand_w", {}).get(b, 1.0) for b in brands]); b = r.choice(brands, len(idx), p=bw / bw.sum())
            for bb in brands:
                sub = lib[lib.brand == bb].reset_index(drop=True); ii = idx[b == bb]
                gap = np.abs(np.log(sub.nominal.to_numpy()[None] / nom[ii][:, None])) + 1e-3 * r.random((len(ii), len(sub))) + np.abs(r.normal(0, .08, (len(ii), len(sub))))
                pick = gap.argmin(1); F[ii] = np.stack(sub.curve.to_numpy())[pick]
                scale[ii] = nom[ii] / sub.nominal.to_numpy()[pick]; brand[ii] = bb
    ca = typ == "CA"; k = ca.sum()
    if k:
        q0 = nom[ca] * (P["ca_fan"] if mode == "fan" else P["asfound"] * 1.1)
        cut = r.random(k) < P["ca_cutback"]
        pl = np.where(cut, r.normal(200, 15, k), r.normal(*P["ca_plim"], k)); p0 = np.where(cut, pl + 50, np.maximum(r.normal(*P["ca_p0"], k), pl + 40))
        x = GRID[None] / q0[:, None]
        F[ca] = np.where(x < 1, p0[:, None] - (p0 - pl)[:, None] * np.clip(x, 0, 1) ** 1.5, pl[:, None] * (1 - (x - 1) / .02))
    fan = lambda q: _interp(F, q / scale)
    # losses upstream of the vent
    ah = r.random(n) < 26.6 / 101.1
    loss = P["loss_med"] * np.exp(r.normal(0, P["loss_sd"], n)) * np.where(ah, P["loss_ah"], 1) * np.where(d.era == "mobile", .45, 1)
    kl = loss / (nom * P["asfound"]) ** P["m_loss"]
    # leakage
    med = d.era.map(lambda e: P["leak"][e][0]).to_numpy(float); sd = d.era.map(lambda e: P["leak"][e][1]).to_numpy(float)
    c25 = P["leak_x"] * med * ft2s / 100 * np.exp(r.normal(0, 1, n) * sd)
    regs = np.clip(ft2s / 170, 4, 24)
    c25 = c25 + (P["tape_cfm25"][0] * regs / 10 * np.exp(r.normal(0, P["tape_cfm25"][1], n)) if taped else regs * P["untaped_per_reg"])
    nl = P["n_leak"]; c = c25 / 25 ** nl
    q = P["q_room"] if q_room is None else q_room
    lo, hi = np.zeros(n), np.full(n, 600.0)
    for _ in range(40):
        mid = .5 * (lo + hi); Q = c * mid ** nl + q + P["open_vents"] * 100 * (mid / 25) ** (1 / 1.9); ok = fan(Q) - kl * Q ** P["m_loss"] > mid
        lo, hi = np.where(ok, mid, lo), np.where(ok, hi, mid)
    ps = .5 * (lo + hi); vent = np.maximum(ps - 25 * (q / 100) ** 1.9, 0)   # one 6 in branch, about 25 Pa at 100 cfm
    shared = (d.house.str.contains("apartment")) & (r.random(n) < 7.2 / 21.0)
    d = d.assign(vent=vent, type=typ, brand=brand, tons=tons, c25=c25, cfm=c * ps ** nl + q, ft2=ft2s, shared=shared)
    return d[~d.shared] if detail else d.vent[~d.shared].to_numpy()

def _interp(F, q):
    x = np.clip(q / (GRID[1] - GRID[0]), 0, len(GRID) - 1.001); i = x.astype(int); a = np.arange(len(q))
    return F[a, i] * (1 - (x - i)) + F[a, i + 1] * (x - i)

def pct(v): return np.percentile(v, [10, 25, 50, 75, 90]).round().astype(int)

if __name__ == "__main__":
    rows = []
    for mode in ("fan", "cool"):
        for taped in (True, False):
            v = run(P, mode, taped)
            rows.append([mode, "taped" if taped else "closed only", *pct(v)] + [round(100 * np.mean(v >= t)) for t in (50, 100, 150, 200)])
    T = pd.DataFrame(rows, columns=["setting", "other vents", "p10", "p25", "p50", "p75", "p90", "%>=50", "%>=100", "%>=150", "%>=200"])
    print(T.to_string(index=False)); T.to_csv(os.path.join(HERE, "results.csv"), index=False)
    for mode in ("fan", "cool"):
        d = run(P, mode, detail=True)
        for by in ("type", "era", "brand"):
            g = d.groupby(["type", "brand"] if by == "brand" else by).vent
            print("\n", mode, by); print(g.agg(share=lambda x: round(100 * len(x) / len(d)), p10=lambda x: x.quantile(.1), p25=lambda x: x.quantile(.25), p50="median", p90=lambda x: x.quantile(.9)).round().astype(int).to_string())
