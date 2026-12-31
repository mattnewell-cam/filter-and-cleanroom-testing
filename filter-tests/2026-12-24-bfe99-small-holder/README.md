# BFE99 25 gsm, single layer, small (60 mm) holder with mixing tube: 24 Dec 2026, 12:01-13:05

- Three samples cut from the same piece (the tester). Room air first (samples in order 1, 2, 3; 12:01-12:24), then incense (order 3, 2, 1; 12:30-12:43), then after discharging with isopropyl alcohol (order 1, 2, 3; 12:57-13:05). Outlet: counter 141, read from the tester's photos (`outlet_readings.csv`). Inlet: counter 142 USB log (`inlet_temtop_142.csv`), minute readings.
- Voltages: 3, 5, 10 V in that order, as the tester stated ("same sweep" for samples 2 and 3; for the incense and discharged runs, inferred from the three stages per sample).
- `analyse.py`: inlet interpolated in time; outlet scaled by the 23 Dec side-by-side ratio (142/141 = 0.926 at 0.3 µm, 0.914 at 0.5 µm; 24 Dec 11:47 gave 0.898 and 0.960).

Share getting through at 0.3 µm (PF in brackets), room air, inlet 27,000-33,000/L:

| V | Face velocity, estimated (cm/s) | Sample 1 | Sample 2 | Sample 3 | Mean |
|---|---|---|---|---|---|
| 3 | 1.1 | 0.093% (1,076) | 0.139% (720) | 0.221% (452) | 0.15% (662) |
| 5 | 3.0 | 1.32% (76) | 1.57% (64) | 2.11% (47) | 1.67% (60) |
| 10 | 11.5 | 5.39% (19) | 5.89% (17) | 7.06% (14) | 6.11% (16) |

Incense, inlet 155,000-184,000/L (well below the counter's 1.9M/L limit):

| V | Sample 1 | Sample 2 | Sample 3 | Mean | Mean, incense ÷ room air |
|---|---|---|---|---|---|
| 3 | 0.208% (480) | 0.274% (365) | 0.323% (309) | 0.27% (372) | 1.8 |
| 5 | 2.08% (48) | 2.33% (43) | 2.35% (43) | 2.25% (44) | 1.35 |
| 10 | 7.18% (14) | 8.80% (11) | 9.01% (11) | 8.33% (12) | 1.36 |

After discharging with isopropyl alcohol, leftover incense in the room, inlet 108,000-124,000/L:

| V | Sample 1 | Sample 2 | Sample 3 | Mean |
|---|---|---|---|---|
| 3 | 31% (3.2) | 35% (2.8) | 34% (2.9) | 34% (3.0) |
| 5 | 37% (2.7) | 42% (2.4) | 41% (2.5) | 40% (2.5) |
| 10 | 36% (2.8) | 39% (2.5) | 39% (2.6) | 38% (2.6) |

- Discharged: 1-4 outlet readings per point. The 23 Dec discharged sweep (74 mm holder, no mixing tube) gave 47%, 52% and 43% at 3, 5 and 10 V.
- More incense than room air got through for every sample at every voltage. Same samples, incense always second, so aerosol and any charge lost in between are not separated.
- PF of the mean is 1 / mean penetration.
- 3 V in room air rests on outlet readings of 0-137/L, so it is rough.
- Sample 3 let the most through at every voltage, sample 1 the least, in both aerosols. Discharged, sample 1 is still lowest and samples 2 and 3 are within 1-2 points.
- Sample 1 at 10 V with a second baffle tube: 5.6%, so the first tube mixes the air well enough.
- Sample 3 at 3 V includes an all-zero reading at 12:20:49. The tester took it because the counter showed zero a few times between photos, so he thinks the photos overstate the 3 V count for this sample.
- The 23 Dec room-air test at 10 V gave 0.17% through, without the mixing tube; the 23 Dec incense result was 5.6%.
- Face velocity: same method as `../2026-12-23-bfe99-25gsm/face_velocity.py` with 28.3 cm². Less flow than the 74 mm holder (19.5 against 28 L/min at 10 V) but slightly higher face velocity: with less flow the fan holds slightly more pressure across the filter.
- The 12:31:50 display was photographed mid-change; read as 4,320 at 0.3 µm and about 904 at 0.5 µm.

At 1.0 µm (`pen_1um.py`), outlet scaled by 0.788 (23 Dec side by side; the 24 Dec 11:47 check gave 0.875, which would raise every figure by 11%). Mean of three samples, PF in brackets:

| V | Discharged | Incense, charged | Room air, charged |
|---|---|---|---|
| 3 | 9.1% (11) | 0.01% (outlet 0 in 13 of 14 readings) | 0% (outlet 0 in all 21) |
| 5 | 9.5% (11) | 0.32% (310) | 0.19% (outlet 0 in 12 of 14) |
| 10 | 4.4% (23) | 0.52% (190) | 0.23% (outlet 0 in 8 of 11) |
