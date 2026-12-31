# Fulio FLO-140313SL (PET/ePTFE/PET, 140 g/m², 0.48 mm): incense and bag fills, 25 Dec 2026

Data sheet: 125 ± 30 Pa and 99.95% typical, 5.3 cm/s, 0.3-0.5 µm NaCl. November bench: 23.7 Pa per cm/s.

## First piece, 60 mm holder, 12 V (the tester thinks something was wrong with this one)
- About 2 min of incense into the blower, no particles counted at the outlet. Smoke at the inlet not measured.
- Bag fill 1:43, pressure not logged (logger had stopped). Small bag: 13.6 L/min, 8.0 cm/s. A short fan run at 12:07 reached 126 Pa; if that was the same setup, about 16 Pa per cm/s, below the data sheet range.

## Second piece, 74 mm holder (43 cm²), small bag (23.3 L): `fills.py`, `pressure.csv`, `pressure_8V_12V.csv`
The 185 Pa run fell while recording was off; it was recovered from the logger's memory buffer.

| Run | Pressure while the bag was loose | End | Resistance, Pa per cm/s |
|---|---|---|---|
| 12:40:14, probably 5 V | 69 Pa | steady at 35 Pa | 22-23 |
| 12:59:07, probably 8 V | 185 Pa | steady at 91 Pa | 26-27 |
| 13:03:41 | 388 Pa | stopped as the bag tightened, no steady end | about 31 |

- The 388 Pa run needs almost no leak correction, so the bag's leak can't explain its higher figure.
- Resistance rises with pressure across the three. Cause not known. November: 23.7 at about 10 cm/s on another rig; data sheet 18-29 at 5.3 cm/s.
- The 185 Pa run is the one the tester described as ending at about 90 Pa. Leak then about 9 L/min with about 94 Pa in the bag; in the 69 Pa run about 4 L/min with 34 Pa. Same leak in proportion to bag pressure.
- Also logged, purpose not known: 12:19:59 (312-356 Pa), 12:29:48 (390 Pa), 12:33:17 (92 Pa). `resistance.py` integrates these.

## 10 V and 3.5 V (`pressure_10V_3p5V.csv`, `five_fills.py`)

| Run | Pressure while loose | End | Resistance, Pa per cm/s |
|---|---|---|---|
| 13:10:40, 10 V | 284 Pa | stopped as the bag tightened | 27-28 |
| 13:13:11, 3.5 V | 28.4 Pa | steady at 19.6 Pa | 33 or less, not usable |

- 10 V sits between the 185 and 388 Pa runs. The earlier fit (pressure ~ speed^1.19) predicted 10.1 cm/s; measured about 10.3.
- Without 3.5 V, the power is about 1.2. With it as calculated, about 0.97, i.e. no curve; but its figure is an upper limit.
- 3.5 V: with only 9 Pa in the bag the leak was 69% of the filling flow, so a bag pressure of 1-3 Pa over the 9-minute loose stage would lose about 15-30%. That loss isn't measured, and would put the resistance at about 23-28. The power law predicts about 19.
- Replaces the note above that leak is in proportion to bag pressure: over the three steady ends it goes as about pressure^0.64 (about 2, 4 and 9 L/min at 9, 34 and 94 Pa), as an open gap would.

## 10 V again, joint between the two cones taped (`pressure_10V_taped.csv`, `taped.py`), 13:49:50
- Loose-bag pressure 255 Pa, against 284 Pa untaped. Cause of the drop not known; fan warm-up is one candidate.
- Stopped at the same point (reading 10, 20, 40 Pa below the loose value): taped 27.4, 27.6, 27.9 Pa per cm/s; untaped 26.5, 27.4, 27.9 (small leak near the end not subtracted). No measurable change, so the cone joint was not losing a significant amount of air.

## Incense into the blower at 5, 10 and 15 V, evening of 25 Dec: lower bound on protection
- Same fan as the bag fills (the tester). About 2 min at 15 V, zero particles at the outlet; also zero at 5 and 10 V. One particle reads as 30/L for about 4 s (the tester), i.e. about 0.5 L/min sampled, so 2 min of zeros is no particles in 1 L.
- Inlet not measured. Estimated from the ten incense bursts of 24 Dec (`../2026-12-24-bfe99-direct-incense/exposure.py`): 2.5-7.8 million particles/s at 0.3 µm entering the blower, 24-81 million/L at those flows.
- 15 V: speed about 18 cm/s, 0.79 L/s, scaled from 388 Pa at 12 V and pressure ~ speed^1.2. Smoke diluted to 3-10 million/L, so protection of at least about 3-10 million (6.5-7 logs); 1-3 million (6.0-6.5 logs) at 95% confidence, i.e. under 3 particles in 1 L.
- The log has no 15 V run. It shows only three short runs at 71 Pa, 23:35:48-23:37:18, and the laptop was not logging for most of 14:27-23:34.
