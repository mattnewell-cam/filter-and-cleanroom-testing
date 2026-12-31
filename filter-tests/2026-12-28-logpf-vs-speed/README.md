# Log PF against speed and pressure, all single-layer sweeps to 28 Dec 2026 (0.3 µm)

`collect.py` puts every sweep at two or more speeds into `sweeps.csv` (110 points; counts undercount-corrected on both sides), `fit.py` fits, `plot.py` draws `logpf_vs_speed_and_pressure.png`.

**Fresh, above about 18 Pa: log PF ∝ pressure^-0.24 for TEDA and pressure^-0.31 for BFE99.** Doubling the pressure takes 16% and 19% off log PF.
**In speed: TEDA speed^-0.30; BFE99 between speed^-0.31 and speed^-0.39, not settled**, because its resistance isn't (below). So it isn't shown that the two materials have the same slope against speed. The speed columns, chart and pooled 0.309 below all assume BFE99's pressure is in proportion to speed (6.1 Pa per cm/s).

| Fresh, in smoke | Pieces | Range | Speed exponent | Pressure exponent |
|---|---|---|---|---|
| BFE99 25 g/m² | 8 | 2.9-16 cm/s, 18-95 Pa | 0.31 | 0.31 |
| BFE99, 3 V to 5 V | 8 | 0.9-2.9 cm/s | 0.41 | 0.41 |
| TEDA P3 30 g/m² | 4 | 6-32 cm/s, 26-200 Pa | 0.30 | 0.24 |

- **BFE99's resistance (the tester queried this, 28 Dec; `bfe99_resistance.py`).** There were four bag fills (`../2026-12-24-bfe99-resistance`): 6.2 Pa per cm/s at 18 Pa and 6.0 at 61 (small bag), 7.8 at 80 and about 10 at 73 (big bag). The 6.1 in use drops the big-bag two as leaks, which was never shown directly. All four together give pressure ~ speed^1.11 and log PF ~ speed^-0.34. If it rises as TEDA's and the Fulio PTFE's do (speed^1.24, 1.19), 80 Pa would read 8.3, close to the 7.8 dropped, and log PF ~ speed^-0.39 (^-0.51 below 18 Pa). The 6.0 at 61 Pa doesn't fit that.
- **The exponent falls as charge is lost.** BFE99 5 to 10 V: 0.32 fresh (piece 4), 0.17 after 1,908 mg/m² of incense. TEDA 2A, in speed: 0.30 fresh, 0.25 at 443 mg/m², 0.20 at 1,428. Discharged BFE99: 0, i.e. no fall between 1 and 16 cm/s (it rises above about 7 cm/s in the 23 Dec sweep).
- So QF kept looks better the faster the test: a loaded layer loses less of its log PF at high speed.
- Room air instead of smoke (three BFE99 pieces): 0.33 against 0.33 in smoke over 3-10 V.

Basis:
- Only TEDA's 2A and 2B had pressure measured in the run (0.303, 0.310 in speed; 0.244, 0.250 in pressure). The rest use the old fan's warm sweep by voltage. If the fan was cold, BFE99's exponents are 0.38 (3 to 5 V) and 0.28 (5 to 10 V) instead of 0.42 and 0.31.
- The steeper part below 3 cm/s rests on the 3 V points, where the outlet counts and the pressure are both least certain. TEDA has no sweep below 6 cm/s.
- The 23 Dec sweep went up in voltage with time, so some smoke damage is mixed in.
