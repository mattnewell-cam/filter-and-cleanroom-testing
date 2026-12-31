# Sample 8, TEDA TDKHP3 (30 g, hydro-charged, FFP3 grade), one fresh piece: 26 Dec 2026, 00:18-00:22

- Outlet from the tester's 25 photos (`readings.csv`), inlet from 141's log x 0.947 (`temtop_141.csv`), `analyse.py`. Room incense, inlet 265,000-277,000/L at 0.3 µm after matching, below the 500,000 trust limit.
- Voltages 6, 9, 12 (the tester). Photos split by the gaps in their times and the order he gave: 11, 6 and 8 photos.

| V | 0.3 µm through | PF | -ln P | 0.5 µm through | PF | Particles seen, 0.3 / 0.5 µm |
|---|---|---|---|---|---|---|
| 6 | 0.066% ± 0.005 | 1,520 | 7.33 | 0.020% ± 0.005 | 4,900 | 66 / 8 |
| 9 | 0.21% ± 0.01 | 470 | 6.16 | 0.12% ± 0.015 | 820 | 114 / 26 |
| 12 | 0.43% ± 0.02 | 230 | 5.45 | 0.24% ± 0.02 | 420 | 300 / 67 |

± is the standard error between photos; the counter match and inlet are not included.

- Pressure not measured: the sensor was logging but read zero (-0.05 Pa) from 23:38 to 00:27.

## Speed and QF, on sensible assumptions (`estimate.py`): replace once measured

| V | Pressure (assumed) | Speed (assumed) | QF, 0.3 µm | BFE99 25 g at the same speed |
|---|---|---|---|---|
| 6 | 26 Pa | 3.5 cm/s | 283 kPa⁻¹ | 165 |
| 9 | 57 Pa | 7.8 cm/s | 108 | 59 |
| 12 | 96 Pa | 13.0 cm/s | 57 | 30 |

Known (the tester): old, lower-pressure fan; 30 g/m² against 25 for BFE99. Taken as one layer.

SENSIBLE ASSUMPTIONS, none measured on this piece:
1. **Pressure** = the old fan's warm sweep of 24 Dec (`../2026-12-24-baffle-pressure/steps.csv`, baffle off). The filter in the holder then wasn't recorded. A cold fan gave 21, 52 and 94 Pa, which would make QF 347, 120 and 58, so the 6 V figure is the least certain.
2. **Resistance** = 7.3 Pa per cm/s, i.e. BFE99's 6.1 scaled by 30/25. **Since measured: 4.4 at 29 Pa, 4.8 at 57 Pa and 5.1 at 95 Pa** (`../2026-12-26-sample8-resistance`), so 6, 9 and 12 V are 6.0, 11.8 and 18.9 cm/s. Affects speed and the BFE99 comparison, not QF.
3. **Pressure in proportion to speed**, as BFE99 was between 18 and 60 Pa.
4. **BFE99 comparison**: mean of three pieces in incense (`../2026-12-24-bfe99-small-holder`), same pressure sweep, interpolated between 5 and 10 V; 12 V is slightly beyond its fastest point.

To fill in: pressure at 6, 9 and 12 V with this piece in, and a bag fill for its resistance.

## Notes
- 00:21:17 was photographed mid-change; read as 987 at 0.3 µm (new value overlaid on 1,1x0). 1.0 µm in that photo is a guess.

## Incense loading at the blower inlet, from 00:26 (`loading.py`, `burstN.csv`, `after_N.csv`)

Before and after readings at 6 V (the tester). Inlet from 141's log x 0.947, 382,000-407,000/L during the first sweep. In the second the counter displayed 552,000 falling to 524,000/L; used as displayed, not worked back from PM2.5 (the tester). The last 20 s carries on the log's trend.

In the third, 425,000-453,000/L on the log; in the fourth, 467,000-460,000/L; in the fifth, 248,000-243,000/L after the tester mixed the room; in the sixth, 380,000-427,000/L; in the seventh, 176,000-196,000/L; in the eighth, 621,000 falling to 378,000/L (141 as displayed).

**The measurements load the filter too (the tester, 26 Dec).** Since then every total in the table, the graph and `loading.py` includes the room smoke taken in from the end of each burst to the end of its sweep (141's PM2.5 x speed, fan assumed on throughout): 3, 4, 4, 7, 3, 2, 5, 12 and 42 mg/m², 82 in all. Fan time between a sweep and the next burst isn't recorded; if it always ran, that adds about 30 more. The BFE99 curve has its sweeps added the same way (42 in all). Totals and points per 100 mg/m² quoted in the bullets below are bursts only, up to about 5% lower.

Dose is mg of PM2.5 per m², as for the BFE99 (the tester's unit for loading; particles per m² was used here briefly on 26 Dec, unasked). The counts rule is only about the inlet in the sweeps.

**Current, with the undercount calibration of 26 Dec (`../2026-12-26-undercount`, both runs), applied in `loading.py` to every inlet and outlet count, and the measured resistance (6.0 cm/s at 6 V):**

**Doses in this table are 1.71 times the earlier ones, which assumed 3.5 cm/s. The old table and every bullet below still use 3.5 cm/s.**

| After burst | Dose, mg/m², tests included | 0.3 µm through, 6 V | PF | QF kept | BFE99 at the same dose |
|---|---|---|---|---|---|
| 0 | 0 | 0.058% | 1,730 | 100% | 100% |
| 1 | 122 | 0.32% | 310 | 77% | 92% |
| 2 | 327 | 0.64% | 157 | 68% | 80% |
| 3 | 577 | 1.05% | 95 | 61% | 63% |
| 4 | 780 | 1.67% | 60 | 55% | 58% |
| 5 | 1,232 | 2.95% | 34 | 47% | 50% |
| 6 | 1,660 | 4.52% | 22 | 42% | 46% |
| 7 | 2,813 | 9.5% | 10 | 32% | (43% at 1,908) |
| 8 | 4,456 | 19.4% | 5.2 | 22% | |
| 9 | 5,266 | 21.1% | 4.7 | 21% | |

- Sample 8 falls faster than BFE99 up to about 330 mg/m², then the two are within 2-4 points of each other from about 580 to 1,660.
- Bursts 8 and 9 (1,623 and 738) are inside the calibration since the second run: they displayed up to 1.61 million/L, it reaches 1.85 million.
- None of the outlet readings were past the counter's peak, where the display falls as smoke rises: 1 µm stayed under 3% of the 0.3 µm count, against 32-56% past the peak.
- By outlet PM2.5 instead (`mass_route.py`) bursts 7-9 come out much lower (0.4-0.6 of the count route). Not used (the tester).

Old table, with the rough +20% correction:

| After burst | Dose, mg/m² | 0.3 µm through, 6 V | PF | QF kept | 0.5 µm through | QF kept, 0.5 µm | BFE99 at the same dose (5 V) |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 0.066% | 1,520 | 100% | 0.020% | 100% | 100% |
| 1 (00:26:33-00:27:50) | 69 | 0.39% ± 0.02 | 258 | 76% | 0.21% | 72% | 93% |
| 2 (00:39:49-00:41:44) | 170 | 0.82% ± 0.03 | 122 | 66% | 0.43% | 64% | 86% |
| 3 (00:55:49-00:58:17) | 289 | 1.28% ± 0.01 | 78 | 60% | 0.74% | 58% | 77% |
| 4 (01:09:58-01:12:39) | 385 | 2.04% ± 0.05 | 49 | 53% | 1.25% | 52% | 68% |
| 5 (01:29:51-01:33:28) | 579 | 3.27% ± 0.15 (counting) | 31 | 47% | 2.06% | 46% | 58% |
| 6 (01:58:23-02:03:39) | 761 | 5.39% ± 0.05 | 19 | 40% | 3.56% | 39% | 54% |
| 7 (02:17:10-02:41:04) | 1,231 | 10.2% ± 0.05 | 10 | 31% | 7.4% | 31% | 44% |
| 8 (12:32:42-13:04:43, est.) | 1,727 | 23.1% ± 0.2 | 4.3 | 20% | 16.1% | 22% | not loaded this far (41% at 1,420) |
| 9 (13:58:15-14:18:15) | 1,959 | 28% (24-34%) | 3.6 | 17% (15-20%) | 17% | 21% | not loaded this far |

- BFE99 needed about 300, 406, 489, 785 and 1,027 mg/m² to fall as far (4.3, 2.4, 1.7, 2.0 and 1.8 times as much), so sample 8 loses its share of QF faster. After burst 6 sample 8 is at 40%, below the 41% BFE99 reached at 1,380 mg/m².
- Burst 5: outlet counts above 600,000/L for 78% of the time, so they are raised by up to 20% (full from 800,000/L; the evidence is 15-25%). As displayed it is 162 mg/m², corrected 191. The same correction adds 2 to burst 4. To be replaced by the PTFE-covered side-by-side test the tester plans.
- Burst 6: 181 mg/m² corrected, 154 as displayed (outlet counts above 600,000/L for 85% of the time, up to 1,142,000/L), so provisional like burst 5; total 738, or 680 as displayed throughout. No photos from 02:00:56 to 02:03:17 (the tester was away); three minutes from 142's own log fill it (`source` column in `burst6.csv`). Without the log the dose would be 169. The first two photos carry more large particles (0.5 µm 47 and 32% of 0.3 µm); they add 3 mg/m².
- Burst 9: 190 mg/m² corrected, plus 42 during the test after it, when the room was at 810-890 µg/m³. Minute logs only; outlet averaged 1,330,000/L.
- **Burst 9's 190 mg/m² is probably too low (the tester questioned it).** The +20% correction stops at 800,000/L, but the outlet averaged 1,330,000/L and never displayed more than 1,614,000. The share of large particles also climbs with the displayed count (0.5 µm from 34% of 0.3 µm at 0.8-1.0 million to 48% above 1.4 million), as overlapping particles would do. Corrections that keep growing with count (`undercount_check.py`, true count 1.6-1.9 times the display at 1.33 million) give 250-320 for burst 9, 620-750 for burst 8, 520-590 for burst 7 and 2,210-2,520 for all bursts, against 1,877. By outlet PM2.5 instead: 240, 355 and 394, so burst 8 is the least certain. QF kept hardly changes (18-19% after burst 9). Table and graph still use the +20% cap until the covered-counter test.
- **Sweep after burst 9 is not settled.** Nine minutes with both counters, 14:35:24-14:43:24, but the inlet displayed 1,150,000-1,200,000/L, far above the 500,000 limit. As displayed: 33.7% through, 15% of QF kept. With the +20% correction (now applied to sweep inlets here as for the BFE99): 28%, 17%. With +50%: 22.5%, 20%, i.e. no loss since burst 8. A larger undercount is plausible: during those minutes the inlet count fell 0.50 ± 0.06% a minute, against 1.01 ± 0.08 for its PM2.5 and 0.75 ± 0.20 for the outlet count. The sweep after burst 8 points to about +20% (ln P rose 0.31 ± 0.09 per million/L of displayed inlet).
- Retest before burst 8 (12:28:52-12:31:53, about 9.5 h after the last sweep, `retest_before_8.csv`): 10.7, 11.6, 11.0, 10.7%, mean 11.0%, 30% kept, against 31% last night, so no recovery and no clear further loss overnight. Inlet from 142 in the room at 12:27:52 and 141 at 12:29:16 and 12:30:16. 6 V as before.
- Burst 8: from the two minute logs only, no photos. Start and end are estimated from how far the PM2.5 reading lagged the count (first and last rows of `burst8.csv`), good to about 10 s. 484 mg/m² corrected, 403 as displayed; the outlet averaged 1,310,000/L and reached 1,610,000/L, where the +20% correction is a guess, so this is the least certain dose. By mass alone (outlet PM2.5 over PM2.5 penetration, 6.3% rising to 15.6%) it is about 370. Total 1,687, or about 1,480 as displayed throughout.
- Sweep after burst 8: 26 outlet minutes, 13:14:53-13:39:53, 21.3-24.2%. The nine with the inlet above 500,000/L give 23.8% (19.6% kept), the 17 at or below it 22.7% (20.3%), so the count limit makes no real difference; all are used. The room smoke was finer than before (0.5 µm 25% of 0.3 µm, against 35%), which on the 0.5 µm split is worth under 1 point of QF kept. With this much getting through the filter, the room mostly held smoke that had already been filtered.
- Burst 7: 465 mg/m² corrected, 391 as displayed (above 600,000/L for 78% of the time, up to 1,230,000/L), so provisional; total 1,203, or about 1,070 as displayed throughout. Mostly 142's minute log, plus three photos; the last photo (02:41:04) marks the end (the tester). The incense died part-way and was relit: from the log, out at about 02:20:40 and relit just before 02:25:17. The gap itself adds 5 mg/m²; the minute of the restart is worth 1-17 (9 used). If penetration rose linearly with dose rather than exponentially, 449.
- Sweep after burst 7: no photos, both counters logging by the minute, 17 outlet minutes 02:47:50-03:03:50, 9.8-10.6%, no drift (first six 10.3%, middle five 10.0%, last six 10.3%).
- Sweep after burst 6: seven photos, 5.2-5.6%, no drift (first three 5.38%, last four 5.40%).
- Burst 5 ended at about its last photo (01:33:28, 928,000/L): the tester stopped the fan instead of taking the incense away, so there is no fall and nothing to add. Its dose stays provisional until the side-by-side test shows whether counts this high are cut by coincidence.
- Burst 5 sweep: the point uses the two photos taken at 01:43 after the tester mixed the room (`after_5.csv`; 3.26 and 3.28%). The first sweep, 01:38-01:39 (`after_5_unmixed.csv`, six photos, inlet 217,000-251,000/L and moving), gave 3.7, 4.1, 3.8, 3.2, 3.3, 3.1%, mean 3.54%, 46% of QF kept. BFE99 reached 47% at roughly 994 mg/m².
- Loss by burst: 24 points in 67 mg/m², 10 in 97, 6 in 114, 6 in 89, 6 in 191, 7 in 181, 9 in 465, 11 in 484, i.e. 36, 10.5, 5.3, 7.2, 3.4, 3.8, 1.9, 2.3 points per 100 mg/m². No levelling off by 20%. Burst 4 against burst 3: 7.3 ± 0.4 and 5.3 ± 0.4 on photo scatter alone; a 5% error in the sweep inlets would make that ± 1.2 and ± 0.9, so the speeding up could be noise.
- How penetration rises during a burst (linear or exponential, in dose or in time) hardly matters after burst 1: 54-71 mg/m² for burst 1, 85-97 for burst 2, 113-115 for burst 3, 86-88 for burst 4.
- Burst 4: all 26 photos count (the tester). The first two (01:09:58, 01:10:06; 508,000 and 858,000/L, as displayed) carry more large particles than the start of other bursts: 0.5 µm 44-50% of 0.3 µm, against 23-31%. They add 12 mg/m². No sign of a leak in the sweep after: 1 µm penetration 0.2%, where a leak big enough to explain the rise at 0.3 µm would add 0.8%.
- Burst 4 was a bigger burn than burst 3 (the tester), and the room agrees: 141's PM2.5 rose 296 to 519 µg/m³ about 2 min after it, against 367 to 448 for burst 3. Outlet counts were similar (means 342,000 and 307,000/L) but penetration was higher, so the smoke reaching the filter works out lower.
- Burst 4 sweep: first two photos 1.9-2.0%, last three 2.1%, so it may still have been settling.
- With the assumed 26 Pa, QF at 6 V went 283, 214, 186, 168, 150, 132, 113, 88, 57, 49 kPa⁻¹; BFE99 at the same speed is about 165 fresh, about 94 at 57% kept, 88 at 53%, 73 at 44% and 68 at 41%.
- Dose = outlet count / penetration x assumed 3.5 cm/s x 721 µg/m³ per million/L (141's settled minutes below 500,000/L up to 01:20, before the room thinned out to about 220,000/L, on the outlet counter's count scale). The BFE99 smoke was 555, and 671 from burst 9. Assumes the smoke at the blower inlet has the same PM2.5 per count as the room.
- All bursts and the sweeps after them were at 6 V (the tester).
- Dose error, burst 1 (`dose_error.py`): about 40-70 mg/m²; BFE99 would have kept 93-94% anywhere in it. Penetration's rise during the burst: 54 if the inlet was steady at its final 27 million/L, 67 as tabled. Air speed, not measured: 2.5-3.5 cm/s takes up to 30% off. Before-reading: ±6%.
- BFE99 curve: `../2026-12-24-bfe99-direct-incense/curve_counts.csv` (sweep inlets from counts only since 26 Dec, no PM2.5), speed on the same pressure basis (2.89 cm/s at 5 V). One BFE99 piece and one TEDA piece; BFE99 pieces differed by up to about 20%.
