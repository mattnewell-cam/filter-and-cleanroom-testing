# Salt sprayed straight into the blower inlet: 26 Dec 2026, about 19:58-20:03

**Doses redone 26 Dec at 6.0 cm/s, from the measured resistance (`../2026-12-26-sample8-resistance`): 1.71 times the figures in this file, which use the earlier 3.5 cm/s. The spray is 2,644 mg/m², a lower bound.**

The tester's idea: dry salt does little, but droplets that have not dried when they reach the filter might do more. Nebuliser held at the fan inlet instead of in the box. `temtop_141.csv`, `temtop_142.csv`: USB logs from 18:55. `analyse.py`.

**Taken as, not stated by the tester:** the same TEDA piece as `../2026-12-26-salt`, still at 6 V, carried on from that run's last point. **The counters are the other way round from the box run**: 142 is behind the filter (900-1,800/L while 141 reads 500,000+/L), 141 is the inlet. 141 x 0.947 to match 142, undercount correction as before.

Neither counter logged between 19:00 and 19:58. The spray began at 19:57:30 (the tester); 142's log starts at 19:58:28 with the outlet at 167,000/L. The outlet is taken to rise in a straight line over those 58 s, which fits the next reading (267,000 at 118 s). 141 starts at 20:04:10, after it.

## During the spray (outlet only)

Outlet 167,000 rising to 299,000/L (19:58:28-20:02:28), twice the box run's highest (155,000), then 82,000 at 20:03:28 and 3,300 at 20:04:28. 1 µm is 0.8-0.9% of the 0.3 µm count at the outlet throughout.

## Afterwards

| time | outlet /L | inlet real /L | through |
|---|---|---|---|
| 20:05:28 | 860 | 1,069,000 | 0.080% |
| 20:06:28 | 873 | 605,000 | 0.144% |
| 20:07:28 | 1,187 | 739,000 | 0.161% |
| 20:08:28 | 1,687 | 662,000 | 0.255% |
| 20:09:28 | 1,799 | 637,000 | 0.282% |
| 20:10:28 | 1,511 | 620,000 | 0.244% |
| 20:11:28 | 1,386 | 617,000 | 0.225% |

**0.251% through** over 20:08-20:11 (4 readings, sd 0.024), inlet steady: 2.60 logs. Before the spray the piece was at 0.113% (window C) or 0.089% (window D), fresh 0.066%. QF kept against fresh: **82%, from 93%**.

The first three readings are lower. The inlet was falling fast then (1.56M displayed at 20:04:10, 934,000, 466,000, then 611,000), and each row is one instantaneous reading, so they do not show whether the filter itself was changing over those minutes (for example drying).

## Dose

Same method as the box run: outlet / penetration x 3.5 cm/s x K (814), ln P linear in dose from 0.113% to 0.251%. Outlet integral 93.7 million/L x s over 19:57:30-20:05:28: **1,543 mg/m² of PM2.5** (1,711 if the start is taken as window D's 0.089%). One thing this misses, making the real figure larger:
- salt arriving in droplets too big to get through. The outlet count only stands for particles of the size that penetrate. Undried droplets of several µm are caught almost entirely, carry most of the salt, and leave no trace at the outlet.

So the x-position of this point is a lower bound, and on a different footing from the dry-salt points.

## Reading

Per mg/m² counted, the direct spray cost about 3.3 times more QF than the dry salt did over its last 2,200 mg/m² (11 points over 1,543 against 7 over 2,185), and far more than the first 1,400 mg/m² (1 point). That is in the direction the tester expected, but the dose here is undercounted, so the factor is an upper bound. Still an order of magnitude gentler than incense: sample 8 had lost 23% of its QF by 71 mg/m² of incense.
