# BFE99 25 gsm, single layer: incense held at the blower inlet in 30 s bursts, 24 Dec 2026, from 14:24

- `readings.csv`: from the tester's photos. `analyse.py`: penetration at 0.3 µm. USB logs not in yet, so counter IDs aren't confirmed.
- One counter has PTFE over its inlet with some bypass. Side by side in incense it read 22.7x lower at 0.3 µm (22.2 and 23.2). It is only used at the outlet during burns. The bare counter does inlet and outlet in the sweeps, so no counter-to-counter correction.
- Sweeps at 3, 5, 10 V in room incense (inlet 605,000-715,000/L). The sample is labelled 4 (the tester). Holder size not stated; 60 mm assumed.

Penetration at 0.3 µm (`exposure.py`). Inlet count = PM2.5 / 555 µg/m³ per M/L, except 671 from burst 9 (new stick) (superseded 26 Dec: see "Counts or PM2.5" at the end). `analyse.py` uses displayed counts and overstates the sweeps after bursts 1-3.

| V | Before | After 1 | After 2 | After 3 | After 4 | After 5 | After 6 | After 7 | After 8 | After 9 | After 10 | Discharged (isopropyl alcohol) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 0.156% | 0.21% | 0.22% | 0.33% | 0.43% | 1.45% | 1.81% | 2.24% | 4.8% | 4.4% | 6.1% | 34% |
| 5 | 2.0% | 2.4% | 2.7% | 3.3% | 4.0% | 7.9% | 9.6% | 10.1% | 18.0% | 15.2% | 17.5% | 40% |
| 10 | 9.0% | 9.2% | 10.1% | 11.0% | 12.2% | 18.5% | 20.4% | 22.2% | 27.3% | 24.6% | 25.8% | 38% |

- Why not the displayed count above 0.62M/L: inlet PM2.5 per count was 548-580 at 0.47-0.61M/L but rose with count to 697 at 0.86M/L, while at the 10 V outlet (below 0.12M/L) it stayed 236-261 through burst 4. Not proven: PM2.5 may itself be off above 450 µg/m³, and the smoke's 1 µm share changed.
- Burst 5 inlet: 498,768/L (316 µg/m³) at 15:48:03 and 483,277/L (286) at 15:57:22 (counter's own 1 min log), so the room barely faded. Using the displayed counts there instead gives 1.63, 8.8, 20.3%.
- After burst 5 the outlet PM2.5 at 10 V read 12.8 µg/m³, the same as at 5 V, though the count had more than doubled; earlier sweeps imply about 25. Not explained; outlet PM2.5 isn't used. Only one 5 V photo.
- Burst 6 sweep: inlet from the side-by-sides at 16:37:53 and 16:38:10 (318.5 and 317.0 µg/m³), none after it; 0.5%/min fade assumed (total effect under 3%).
- Burst 7 sweep: inlet 237 µg/m³ at 17:01:26 (side-by-side) and 263 at 17:06:06, interpolated; it had read 366 at 17:00:13 (count off the edge of the photo, not used), so the room was still mixing. With the inlet flat at 237: 2.3, 10.7, 24.2%; flat at 263: 2.1, 9.7, 21.9%.
- Burst 8 sweep: inlet 194 µg/m³ at 17:23:29 (side-by-side, 400,583/L) and 212 at 17:27:27 (389,902/L), interpolated. Using those counts directly gives 4.35, 16.8, 26.2%. Only one 10 V photo.
- Burst 9 sweep: new incense stick (the tester), coarser smoke (0.5 µm count 43% of 0.3 µm, against 38%). Inlet 432 µg/m³ and 520,196/L at 17:40:36, 328 and 490,854/L at 17:45:08; side-by-side at 17:46:30 323 and 479,864/L. So its own conversion is used, 671 (669 and 673 at 480,000-491,000/L). The first reading was 830, not explained (count low at 520,000/L, or PM2.5 still settling). Using the counts directly: 5.3, 17.3, 26.2%. Using 555: 3.7, 12.6, 20.4%, rejected: it needs a PTFE ratio of 34.8 at 17:46, against 21-28 all day; by count the ratio is 28.7.
- Burst 10 sweep: inlet 405 µg/m³ and 480,920/L at 18:01:52; side-by-side 333 and 478,312/L at 18:06:22 (696 µg/m³ per M/L). As after burst 9, the first reading has high PM2.5 for its count (841), so the 3 and 5 V inlets may be overstated. Using counts directly: 7.3, 19.9, 28.2%.
- `burn_s_so_far` in the CSV is nominal (30 per burst). The tester says the 3 V flow after burst 2 had settled.

## Exposure per burst (`burst2.csv` to `burst10.csv`)

Outlet 0.3 µm count (PTFE counter x dilution factor) / penetration x face velocity (3.0 cm/s at 5 V, 11.5 at 10 V, assuming the 60 mm holder), with ln(penetration) rising linearly with dose within each burst.

| Burst | V | PTFE factor | PM2.5, mg/m² | Running total |
|---|---|---|---|---|
| 1 (14:33:30) | 5 | 22.3 | 35 | 35 |
| 2 (14:48:55) | 10 (by accident) | 24.1 | 60 | 95 |
| 3 (15:02:00) | 5 | 25.5 | 54 | 149 |
| 4 (15:18:17) | 5, assumed | 27.3 | 77 | 225 |
| 5 (15:34:25) | 5, assumed | 28.0 | 226 | 451 |
| 6 (16:35:17) | 5, assumed | 27.5 | 90 | 542 |
| 7 (16:55:07) | 5, assumed | 26.5 | 126 | 667 |
| 8 (17:14:10) | 5, assumed | 23.5 | 405 | 1,072 |
| 9 (17:34:10) | 5, assumed | 25.7 | 121 | 1,193 |
| 10 (17:52:14) | 5, assumed | 28.5 | 278 | 1,471 |

- PTFE factor from side-by-sides, bare counter from PM2.5: 21.3 at 14:24, 27.7 at 15:22, 28.1 at 15:40, 27.4 at 16:38, 26.3 at 17:01, 22.1 at 17:23 (25.4 from the bare count), 28.8 at 17:46, 28.1 at 18:06; interpolated in time.
- Burst 5: the tester thinks more of the incense was burning. PTFE counter 90,000-130,000/L in the first 35 s, then 169,000-217,000.
- Burst 6: cut short at about 75 s because counts were high (225,000-326,000/L). Its smoke had more large particles (0.5 µm count 29% of 0.3 µm, against 20-24% in bursts 2-5), so 90 mg/m² may be low.
- Burst 7: first photo 16:55:15, already rising; start time and first row (16:55:07, 20,000/L) are estimated. No photos 16:55:24-16:55:52, interpolated.
- Burst 8: first (17:14:10) and last (17:19:33) rows estimated. PTFE counter 325,000-582,000/L; the tester has seen the 0.3 µm count read low at 500,000-600,000/L, so 405 mg/m² may be slightly low.
- Burst 9: PTFE counter 50,000-308,000/L, about half burst 8.
- Burst 10: PTFE counter 106,000-493,000/L; first row (17:52:14) estimated.
- Burst 1's photos stop partway down; 16% added by copying burst 3's sharp fall.
- Overnight, for comparison: 2,750-3,300 mg/m² from back-calculated 0.3 µm counts, or 6,600 mg/m² if the displayed PM2.5 was right all night.

## Trend

ln(penetration / before) per 100 mg/m², cumulative after bursts 2 to 8: 3 V 0.34, 0.51, 0.45, 0.49, 0.45, 0.40, 0.32; 5 V 0.28, 0.32, 0.30, 0.30, 0.28, 0.24, 0.20; 10 V 0.12, 0.14, 0.14, 0.16, 0.15, 0.14, 0.10. Straight to 450 mg/m², then slower.

## Quality factor (`qf.py`, `qf_vs_exposure.png`)

QF at 0.3 µm at the start and after burst 8: 3 V (1.1 cm/s) 1,383 to 649 kPa⁻¹; 5 V (3.0 cm/s) 305 to 134; 10 V (11.5 cm/s) 49 to 27. Pressure drop assumed 4.25 Pa per cm/s (Liu 2020, not measured on this sample) and constant.

- Starting QF left: 47, 44, 54% (48, 46, 56% from inlet counts). Discharged with isopropyl alcohol: 17, 24, 40%.
- Share of starting QF lost per 100 mg/m²: bursts 1-4 7.0, 7.6, 5.6 points; burst 5 8.3, 7.8, 7.6; bursts 6 and 7 together 3.1, 2.9, 3.6; burst 8 2.9, 3.7, 2.1. About half the early rate after 450 mg/m², but still falling: no floor at 60%, and 10 V is now below the overnight band.
- After burst 9, starting QF left: 48, 48, 58% (45, 45, 56% from inlet counts), against 47, 44, 54% (48, 46, 56%) after burst 8. Flat within error. Suggests a floor but not proof: at the burst 8 rate, 121 mg/m² would cost 2.5-4.5 points, about the size of the disagreement between methods, and the stick changed.
- After burst 10, starting QF left: 43, 45, 56% (41, 41, 53% from inlet counts). Over bursts 9 and 10 together (399 mg/m²) QF moved -4, +1, +2 points (counts: -8, -5, -3), against -12, -15, -9 in burst 8 (405 mg/m², old stick). Clearly slower; near flat at 5 and 10 V, 3 V still falling. Not fully flat: burst 10 alone lost ground at every voltage by both methods. The tester's judgement: the new stick caused a small step, not a large (e.g. 50%) change in damage rate. On that basis burst 10 alone gives the current rate: 1.8, 1.3, 0.7 points per 100 mg/m² (counts: 2.0, 1.5, 1.2), against 2.9, 3.7, 2.1 in burst 8 and 7.0, 7.6, 5.6 in bursts 1-4. The first slowdown, after about 450 mg/m², was on the old stick.
- Overnight plateau band on the chart (10 V only): penetration 24.7% as displayed over 05:00-09:00, against 6.76% at 21:52-22:37 before the counter moved. Taking the 1.71x jump out of the plateau leaves 72% of starting QF; applying it to the start as well leaves 65%. About 1,500 mg/m² (displayed PM2.5) went through during the flat stretch. Different piece and holder (74 mm) from today's. Smoke deposits also catch particles, so a flat QF doesn't show the remaining charge survived.

- Velocities and mg/m² here assume 4.25 Pa per cm/s. The layer measured about 6.1 (`../2026-12-24-bfe99-resistance/`), which lowers both by about 29%.

## Counts or PM2.5 for the inlet (26 Dec, `count_vs_pm25.py`, `curve_counts.csv`)

The tester: work back from PM2.5 only where the 0.3 µm count is above 500,000/L, unless the data fits better the other way. It doesn't clearly, so **use counts at or below 500,000/L and PM2.5 above**.

| Inlet from | Scatter of QF kept about a smooth curve, 3 / 5 / 10 V | Spread of the PTFE counter ratio, 8 side-by-sides |
|---|---|---|
| PM2.5 throughout | 2.2 / 2.3 / 2.7 points | 11.0% |
| Counts to 500,000/L, PM2.5 above | 2.9 / 2.6 / 3.0 | 8.7% |
| Counts throughout | 2.8 / 2.7 / 3.1 | 7.6% |

- 11 points per voltage, and the three voltages share inlet readings, so the scatter differences are too small to decide it.
- QF kept after burst 10, new against old: 41, 41, 53% against 43, 45, 56%. The tables and plot above still use PM2.5 throughout.
- **No floor shown (the tester, 26 Dec).** QF kept after bursts 8, 9, 10: PM2.5 throughout 47/44/54, 48/48/58, 43/45/56%; counts 48/46/56, 48/48/58, 41/41/53% (3/5/10 V). By PM2.5 the last 5 V point is level with the third last; by counts it is 4 points lower. Counts are the better guide for the burst 10 sweep: the count held at 481,000 to 478,000/L while PM2.5 fell 405 to 333 µg/m³, and PM2.5 per count over these three sweeps ranged from 484 to 841, so a fixed conversion doesn't hold. Making the last 5 V point level again would need the inlet to be about 18% above the count. Each 5 V figure after bursts 9 and 10 is one photo.
- **Now in use (26 Dec, the tester: PM2.5 should never have been used for the sweeps): every sweep inlet from counts, raised by up to 20% above 600,000/L** (rough, the same as sample 8's; replace after the PTFE side-by-side test). QF kept after bursts 1-10: 3 V 95, 94, 88, 84, 64, 60, 59, 48, 45, 41; 5 V 95, 92, 87, 82, 62, 57, 59, 46, 45, 41; 10 V 97, 93, 90, 86, 66, 61, 63, 55, 55, 53%. Dose 35, 93, 143, 214, 413, 484, 598, 1,046, 1,165, 1,396 mg/m².
- The rise after burst 9 (46 to 48% at 5 V) came from one PM2.5 reading, 432 µg/m³ at 17:40:36, taken as 643,000/L when the counter showed 520,000/L. Without it the last three points fall steadily. PTFE ratio spread is also the lowest of the versions tried, 6.9%.
- The counter's PM2.5 lags: after a step in sample 8's burst 5 (01:31:12) it had covered about half the rise in 5 s and 95% in about 20 s. That is too short to explain 405 falling to 333 over 4.5 min on its own.
- Rise after burst 7 (57 to 59% at 5 V, 61 to 63% at 10 V; 3 V fell, 60 to 59%): not taken as a recovery. It is worth about 9% in the inlet, and neither inlet was steady: before burst 6's sweep two readings 17 s apart were 539,000 and 504,000/L, with none after it; over burst 7's the inlet went 432,000 to 482,000/L and the 5 V outlet rose 13% in 25 s. Burst 6's point is the one furthest off the trend (about 3-4 points low); it dropped from 60% when PM2.5 was taken out.
- Cold motor as the cause (the tester's suggestion)? Large enough: 5 V gave 13.7 Pa cold and 19.0 warm on 24 Dec (`../2026-12-24-baffle-pressure`), and about 8% less air would make the 2.2 points at 5 V. Timings are mixed. For: burst 7's sweep began 5.4 min after its burst, burst 6's 2.9 min; burst 7's 5 V photos came 37 s after the last 3 V photo, the shortest gap of any sweep (others 44-107 s), and were still climbing (43,000, 45,500, 48,700/L); its last photo alone gives 58%, about level with burst 6. Against: the gap before burst 6 was 42 min and before burst 7 12 min, so a fan switched off between runs would have been colder for burst 6. Whether it was off isn't recorded.
- **The rise after burst 7 was the inlet (142's own log, pulled 26 Dec 02:05; `../2026-12-26-counts-vs-pm25/temtop_142.csv`).** Five logged inlet readings added to `readings.csv`. Burst 6's inlet did not fade: 526,000/L before the sweep and 528,000/L just after, not the 504,000 falling that was assumed. Burst 7's started lower: 397,000/L at 17:02:00, 449,000 at 17:05:40. QF kept after bursts 6 and 7 is now 60 and 58% (3 V), 58 and 57% (5 V), 63 and 60% (10 V), with no rise at any voltage in the whole series. Replaces the values and the cold-motor discussion above; a cold motor isn't needed. Doses after burst 6: 485, 597, 1,029, 1,149, 1,380 mg/m².
- Room smoke taken in during the ten sweeps after bursts, first to last outlet photo at each voltage's own speed: 42 mg/m² in all, 2-9 a sweep (the tester, 26 Dec: the measurements are loading too). Column `dose_with_sweeps_mg_per_m2` in `curve_counts.csv`, used for the graph with sample 8; the total becomes 1,422. The five-layer dose estimate still uses the bursts-only column.
- **Undercount calibration, 26 Dec (`../2026-12-26-undercount`):** all counts in `count_vs_pm25.py` now corrected with it. Doses, sweeps included: 0, 57, 140, 211, 304, 567, 672, 817, 1,412, 1,571, 1,908 mg/m². QF kept at 5 V: 100, 94, 91, 87, 82, 63, 59, 58, 46, 47, 43%. PM2.5 per million/L is put on the real count too (555 becomes about 426, 671 becomes about 531).
