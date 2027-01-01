# Sample 8 long run, four pieces, 27 Dec 2026

Pieces 1, 2, 3 stacked in that order (taken from the numbering; only 1 lost efficiency), 27 Dec 03:42 to 28 Dec 02:20, 22.6 h, 450 Pa over the stack (the tester). The control stayed out. `after.py` does everything below.

## Result

| Piece, 100 Pa | 0.3 µm through, before | After | Logs | QF kept |
|---|---|---|---|---|
| 1 (front) | 0.053% | 0.128% | 3.27 to 2.89 | 89% ± 1 |
| 2 | 0.121% | 0.147% | 2.92 to 2.83 | 98% ± 2 |
| 3 | 0.203% | 0.167% | 2.69 to 2.78 | 103% ± 3 |
| Control | 0.291% | 0.311% | 2.54 to 2.51 | 99% ± 1 |

- **Dose on piece 1: 131 mg/m², 560 µg on 43 cm².** Mean PM2.5 6.3 µg/m³ (141's minute log, no gaps), 25.7 cm/s (150 Pa a layer through 2.68 x speed^1.24).
- **Same dose in the same air: 580 h at 1 cm/s, 390 h at 1.5, 290 h at 2.** In air at 10 µg/m³: 364, 243, 182 h.
- 55% of the dose came in the first 4 h, as PM2.5 fell from 55 to 7 µg/m³; 70% in the first 8 h. Taken as incense smoke left in the room (inferred from the smooth fall after the evening's burns). Afterwards 1-6 µg/m³. So this isn't a clean test of outdoor air.
- Incense at the same dose left the first sample 8 piece with 77% (122 mg/m²; `../2026-12-26-sample8-teda-p3`).
- **The leftover smoke alone would be expected to cost 10-16% of QF; piece 1 lost 11%** (`incense_share.py`). Smoke taken as PM2.5 above 3 µg/m³ in the first 8 h: 69 mg/m² (56-77 for a background of 5-2). Loss read off the earlier sample 8 incense tests, extrapolated below their lowest front-layer dose, 122 mg/m². So no loss is left over to put down to the other 63 mg/m² of ordinary room air.
- Outlet of the stack: 0.3, 0.5 and 1 µm counts zero in all 1,358 logged minutes. The log looks like a snapshot of the 4 s display each minute, not a minute's mean: its smallest non-zero 0.3 µm values are 17-36/L, about one particle in 4 s, where a minute's mean would give about 2. So it covers about 45 L of the 680 L sampled.
- Two minutes had mass but no counts: 04:35:48 (PM10 0.3, TSP 1.5 µg/m³) and 16:57:53 (PM2.5 0.1, PM10 0.1, TSP 1.0). One particle of about 10 µm in a minute's air is about 1 µg/m³, so probably one coarse particle each time, between the logged counts. Origin not known.
- Pressure during the run wasn't logged (laptop asleep 27 Dec 03:44 to 28 Dec 02:24). Just before, 03:29-03:31, it read 447-451 Pa (`pressure_450.csv`).
- The pieces really do differ: the control and piece 2 read the same a day later, and 3 still reads worse than 2 though swept before it. That rules out the rig drifting as pieces are swapped as the reason for the rising order below.
- Sweeps 28 Dec 02:26-02:40, order 1, 3, 2, control. Inlet 141 read out by the tester, except the control's closing one, from 141's log.

## Second leg, 28 Dec 03:08 to 30 Dec 02:07: 47 h more (`temtop_141_leg2.csv`, `after_2.csv`, `after_2.py`)

Swept 30 Dec 02:21-02:35, one at a time at 100 Pa, read out by the tester. He named piece 1 and the control; the two between are taken as 2 and 3. Order 1, 2, 3, control.

| Piece | Fresh | 28 Dec | 30 Dec | QF kept, 28 Dec | 30 Dec | Against the control, 28 Dec | 30 Dec |
|---|---|---|---|---|---|---|---|
| 1 (front) | 0.053% | 0.128% | 0.108% | 89% | 91% ± 2 | 90% | **88%** |
| 2 | 0.121% | 0.147% | 0.100% | 98% | 103% ± 2 | 99% | 99% |
| 3 | 0.203% | 0.167% | 0.170% | 103% | 103% ± 3 | 104% | 99% |
| Control | 0.291% | 0.311% | 0.234% | 99% | 104% ± 1 | - | - |

- **577 mg/m² more on piece 1 (708 in all, 70 h) cost it about 2 points of QF, inside the ± 2 error.** Incense took the same material to about 57% at 708 mg/m².
- The unloaded control also read 5% better than on 28 Dec, so tonight's sweeps read slightly high throughout; hence the columns against the control. Cause not known (inlets were 300,000-329,000/L real tonight, 614,000-737,000 on 28 Dec).
- Dose assumes the stack ran the whole time at 450 Pa (25.7 cm/s) as in the first leg. The tester hasn't said so, and pressure and outlet weren't logged.
- Air: mean PM2.5 13.3 µg/m³, median 9.5; 14.8 °C, 61% RH; no gaps in the inlet log.
- **The air was outdoor air apart from the evening of 29 Dec** (`outdoor.py`, `outdoor_pm25.csv`: mean of the city's two official monitors, [UK-AIR](https://uk-air.defra.gov.uk/data/), provisional). Window wide open, door shut (the tester). Outside 18:00-24:00 on the 29th the room followed the monitors hour by hour (r 0.92 over 42 h), at 2.0 times their value.
- 37% of this leg's dose (216 mg/m²) came between 18:40 and 23:00 on 29 Dec. PM2.5 went from 2 to 148 between 18:42 and 19:15, then decayed over about 3 h. Not outdoor air: the monitors read 1-2 µg/m³ throughout. Coarser than incense (0.5 µm count 57% of 0.3 µm, against 35-38%). Some toast was made that evening and nothing else was cooked; toast is the likely source, time not confirmed. The other 361 mg/m² is outdoor air.
- The counter reading twice the monitors means its mg/m² may be about twice the true figure in outdoor air. It doesn't touch comparisons with incense at the same displayed dose, but it does the next line, which could be half as long against a true 10 µg/m³.
- Total in PAPR terms: 1,970 h at 1 cm/s or 980 h at 2 cm/s in air at 10 µg/m³.

## Fresh, one at a time at 100 Pa, 03:16-03:26 (`fresh.csv`, `fresh.py`)

```
1: 98.8 Pa, inlet 338614/L, outlet 181/L +-11%, through 0.053%, 3.27 logs, QF 76 /kPa
2: 98.6 Pa, inlet 316768/L, outlet 385/L +-9%, through 0.121%, 2.92 logs, QF 68 /kPa
3: 99.6 Pa, inlet 308915/L, outlet 626/L +-15%, through 0.203%, 2.69 logs, QF 62 /kPa
control: 99.9 Pa, inlet 287079/L, outlet 836/L +-6%, through 0.291%, 2.54 logs, QF 58 /kPa
```

- Piece 3 includes its first reading, 1,493; without it 0.175%.
- Each piece let through more than the one tested before it, as with A, B, C (`../2026-12-27-abc-100pa`). By chance both batches would come out in rising order 1 time in 144. The speed test's 1A, 1B, 2A, 2B did not do this. Cause: the pieces themselves (see above). With BFE99 on 25 Dec the pieces were the cause: an earlier piece put back read as before.
- Pieces that caught little or no smoke have also read better later than when fresh: C 110% of its QF, BFE99 layers 4 and 5 103-107%.

## Third leg, 30 Dec 02:57 to 1 Jan 02:17: 47 h more (`temtop_141_leg3.csv`, `after_3.csv`, `after_3.py`)

Swept 1 Jan 02:37-02:47, order 1, 2, 3 (the tester), then the control at about 02:58. Times of 1 to 3 come from matching the spoken inlet readings to the inlet log.

| Piece | Fresh | 30 Dec | 1 Jan | QF kept, 30 Dec | 1 Jan | Against the control, 30 Dec | 1 Jan |
|---|---|---|---|---|---|---|---|
| 1 (front) | 0.053% | 0.108% | 0.388% | 91% | 74% ± 1 | 88% | **73%** |
| 2 | 0.121% | 0.100% | 0.154% | 103% | 97% ± 2 | 99% | 96% |
| 3 | 0.203% | 0.170% | 0.264% | 103% | 96% ± 2 | 99% | 95% |
| Control | 0.291% | 0.234% | 0.276% | 104% | 101% ± 1 | - | - |

- **303 mg/m² more on piece 1 (1,011 in all, 117 h) took it from 88% to 73% of the control; the 577 before that cost about 2 points.** Why this leg cost so much more isn't known.
- The control reads as it did fresh, so the drop isn't the night's sweeps reading low. Pieces 2 and 3 are 3-4 points down on 30 Dec against the control, about the size of the errors.
- Incense at the same dose: about 50% (between 780 mg/m², 55%, and 1,232, 47%).
- Pressure wasn't logged (logger running, not recording). The control was at 99.8 Pa, read from the live page's last minute; 1 to 3 are taken as 100. At 90 Pa piece 1 would be 72%, at 110 Pa 76%. 450 Pa over the stack and running the whole time are assumed too.
- Mean PM2.5 6.9 µg/m³ without the nebuliser below. **31 Dec from 23:16: a nebuliser with salt in it, run in the room (the tester), up to 25 µg/m³.** Taken off the dose: 34 mg/m², everything above the 2.8 µg/m³ just before it. Its particles were finer than incense (0.5 µm at 31-33% of 0.3 µm), which fits. It is still in `temtop_141_leg3.csv`.
- One other spell, 31 Dec 01:40-07:00 (up to 33 µg/m³, 95 mg/m²), is counted. **It isn't city-wide outdoor air:** the two monitors used above read 1-4 µg/m³ throughout (`outdoor_pm25_leg3.csv`). No sweep was taken that night. It rose over an hour and had 0.5 µm at 48% of 0.3 µm, where incense gives 35-38%. Source not known.
- Smoke left from the sweeps was still clearing when this leg started (18 µg/m³ in the first 20 min, back to 8 by 04:30): about 5 mg/m² of the dose.
