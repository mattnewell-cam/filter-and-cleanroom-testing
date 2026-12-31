"""Check the network against LBNL-54005 (Walker 2003): 3-ton-class lab duct system, ten registers closed one by one.
The fan curve is fitted to the NO-LEAK runs only; the leaky runs are then predicted, not fitted.
Readings are off Figures D3, D5, D7 (+/-3 Pa, +/-10 cfm)."""
import numpy as np
from network import solve
noleak = np.array([[1130,48,48],[1120,52,47],[1090,67,45],[1080,71,45],[1030,91,41],[975,115,37],
                   [920,138,33],[868,153,29],[795,176,24],[690,204,19],[562,241,12]], float)
Q, Pt = noleak[:,0], noleak[:,1] + noleak[:,2]
c = np.polyfit(Q, Pt, 2)
fan = lambda q: np.polyval(c, q)
k = np.exp(np.mean(np.log(noleak[:,2]) - 1.9*np.log(Q)))
print("fan curve Pa:", {q: round(float(fan(q))) for q in (0,300,560,800,1000,1130)}, "return k", k)
c_regs = 562 / 241**0.6                       # ten closed, untaped registers
print("ten closed registers: CFM25 =", round(c_regs*25**0.6))
c_sp = 113 / 42**0.5                          # plenum nozzle: 10% of 1130 cfm with registers open, n = 0.5
boots = lambda p: 10*3.01*p**0.61             # report's own calibration
sp = lambda p: c_sp*p**0.5
for name, ex, obs in [("supply plenum leak", sp, (185,775)), ("boot leaks", boots, (157,850)),
                      ("plenum + boot leaks", lambda p: sp(p)+boots(p), (114,980))]:
    P, q = solve(fan, np.array(k), c_regs, 0.0, extra=ex)
    print(f"{name:22s} predicted {float(P):4.0f} Pa {float(q):5.0f} cfm | measured {obs[0]} Pa {obs[1]} cfm")
