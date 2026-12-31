"""Estimate flow and face velocity: GDSTIME 7530 12 V blower curve against one meltblown layer.
Curve: "Electret loading tests" sheet, "Blower curves" tab, measured at 12.1 V. Scaled Q ~ V, P ~ V^2."""
Q = [0, .89, 1.29, 1.39]   # L/s
P = [78, 63, 51, 28]       # Pa
A = 43.0                   # cm2, 74 mm holder (blower_clamp_adapter.scad)

def fan(q, V):
    s = V / 12.1; x = q / s
    for i in range(3):
        if x <= Q[i+1]:
            return s*s*(P[i] + (P[i+1]-P[i])*(x-Q[i])/(Q[i+1]-Q[i]))
    return -1

def solve(R, V):           # R: Pa per cm/s
    a, b = 0, 1.39*V/12.1
    for _ in range(60):
        m = (a+b)/2
        if fan(m, V) > R*m*1000/A: a = m
        else: b = m
    return m

for R in (4.25, 5.3):
    print(f"R = {R} Pa per cm/s")
    for V in (3, 4, 5, 6, 8, 10, 12):
        q = solve(R, V)
        print(f"  {V:>2} V  {q*60:5.1f} L/min  {q*1000/A:5.1f} cm/s  {fan(q, V):4.0f} Pa")
