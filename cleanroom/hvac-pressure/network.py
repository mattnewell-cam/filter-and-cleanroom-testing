"""Duct network: blower -> supply plenum -> (duct leaks + sealed registers + one open vent).
Units: cfm and Pa throughout. All supply ducts sit near plenum pressure because, with the registers
sealed, flow in each branch is small; this is also the condition of a duct-blaster test, so measured
CFM25 can be used directly."""
import numpy as np

N_LEAK = 0.60

def solve(fan, k_loss, c_leak, q_room, n=N_LEAK, m_loss=1.9, extra=None):
    """Supply plenum pressure Ps (Pa) and blower flow Q (cfm), by bisection on Ps.
    fan(Q) -> Pa rise across blower; k_loss*Q**m_loss -> return + filter + coil loss;
    c_leak*Ps**n -> leakage; q_room -> flow through the open vent; extra(Ps) -> any other leak."""
    lo, hi = np.zeros_like(np.asarray(k_loss, float)), np.full_like(np.asarray(k_loss, float), 1500.0)
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        q = c_leak * mid ** n + q_room + (extra(mid) if extra else 0)
        ok = fan(q) - k_loss * q ** m_loss > mid
        lo, hi = np.where(ok, mid, lo), np.where(ok, hi, mid)
    q = c_leak * mid ** n + q_room + (extra(mid) if extra else 0)
    return mid, q
