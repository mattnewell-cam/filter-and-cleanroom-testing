# Resistance of sample 8 (TEDA TDKHP3, 30 g/m²), one layer: seven small-bag fills, 26 Dec 2026, 21:38-21:54

`pressure.csv` (SDP810 across the filter, 10 Hz), `fills.py`. Bag 23.3 L. Holder taken as the 74 mm one (43 cm²); the tester didn't say. In the 60 mm holder every resistance would be 34% lower.

**Resistance rises with pressure: 4.4 Pa per cm/s at 29 Pa to 7.2 at 397 Pa. Pressure = 2.68 x speed^1.24 (Pa, cm/s).**

| Order | Loose-bag pressure | Net of leak | R, Pa per cm/s | Speed |
|---|---|---|---|---|
| 7 | 29 Pa | 2,389 Pa s | 4.4 | 6.7 cm/s |
| 1 | 48 Pa | 2,577 | 4.8 | 10 |
| 5 | 75 Pa | 2,683 | 5.0 | 15 |
| 6 | 110 Pa | 2,785 | 5.1 | 21 |
| 2 | 168 Pa | 3,413 | 6.3 | 27 |
| 3 | 302 Pa | 3,691 | 6.8 | 44 |
| 4 | 397 Pa | 3,898 | 7.2 | 55 |

- 29 Pa fill: the bag was still being squeezed as the fan came up, so its start is good to about 1.5 s (2%); a zero of -0.4 Pa would add 2%. The 21:51:40 attempt before it (780 Pa s) is not used.
- Not air left in the bag. Squeezing it out through the filter took 2,933, 2,761, 2,716 and 2,686 Pa s after fills 2-5, much the same whatever pressure it was filled at. With one fixed resistance, what went out would have matched what went in.
- Exception, not explained: 4,022 Pa s went out after fill 1.
- Cause of the rise not known. The Fulio PTFE did the same (speed^1.19, `../2026-12-25-ptfe-fulio-140313SL`), and its rise lines up by pressure rather than by flow, so it may be the rig and not the fabric. BFE99 on the older fan was flat, 6.2 at 18 Pa and 6.0 at 60.
- One layer at 30 cm/s: about 183 Pa.
- 26 Pa (6 V on the older fan) is 6.0 cm/s. The sample 8 and salt doses had assumed 3.5; they were redone at 6.0 on 26 Dec, 1.71 times higher. The 26 Pa itself was not measured in those runs.
