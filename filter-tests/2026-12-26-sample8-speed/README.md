# Sample 8 (TEDA TDKHP3, 30 g/m²): does incense damage depend on air speed? 26 Dec 2026, from 21:57

Plan (the tester): load two or three layers at about 30 cm/s with the same mg/m² as before, to see whether the loss of QF matches the slow curve and whether more reaches the back layers. Pieces 1A, 1B, 2A, 2B; what each pair is for isn't stated yet (taken as two stacks of two).

## Fresh pieces, one at a time at 50 Pa (`fresh.csv`, `fresh.py`)

About 10 cm/s by `../2026-12-26-sample8-resistance`. Stronger fan. Outlet counter 142: 1A from its log, the others read out by the tester. Inlet: 141's log x 0.947, undercount corrected. Room smoke.

| Piece | When | Inlet, real | Outlet | 0.3 µm through | PF | Logs |
|---|---|---|---|---|---|---|
| 1A | 22:03-22:10 | 419,000/L | 368/L | 0.088% | 1,140 | 3.06 |
| 1B | 22:42-22:44 | 192,000 | 86 | 0.045% | 2,220 | 3.35 |
| 2A | 22:45-22:47 | 182,000 | 154 | 0.085% | 1,180 | 3.07 |
| 2B | 22:48-22:50 | 176,000 | 136 | 0.077% | 1,290 | 3.11 |

- Counting error 11-14% on each penetration (49-86 particles). 1B is the only one that differs from the rest by more than that.
- 2B's time: the tester gave 22:49-22:50 or 22:48-22:49; the fan ran 22:47:50-22:50:15.
- 142's own log has one or two readings in each window (160; 35; 175 and 150), in line with those read out; not added.
- 1A ran for 13 min in 262 µg/m³ of PM2.5, about 21 mg/m², against 1-2 for the others. No rise over its seven logged minutes (0.080-0.106%).
- The first two pieces' sweeps on the older fan would give 0.17% and 0.34% at 50 Pa, i.e. -ln P 12 and 21% below tonight's mean, while tonight's four have a spread (sd) of only 4%. **The older fan is taken at 26 Pa at 6 V, as it read in its only sweep (24 Dec), and the doses stand. The tester's idea that the pressure in those runs was higher (45 Pa for the loading piece, 65 for the IPA piece, would match) is withdrawn: he now thinks it is probably wrong (30 Dec) and will test it.** No pressure was recorded in the runs. Two more fresh pieces on 27 Dec (`../2026-12-27-abc-100pa`; a third is unexplained and left out) bring the spread to 7%, leaving these two 2.0 and 3.2 sd low, not explained.

## Burn 1: 1A in front, 1B behind, 100 Pa, 22:58:00-23:04:00 (`burn1.csv`, `burn_estimate.py`)

Incense at the blower inlet. 53 outlet readings read out by the tester between the two times, taken as evenly spaced (6.9 s). Fan on 22:57:05-23:04:12, 100-101 Pa throughout, so about 50 Pa and 10 cm/s through each layer.

- Outlet 0-99/L at first, 486-495 just before the end, 0 at the last reading; mean 129/L.
- Before the layers were swept, `burn_estimate.py` predicted 1.3-1.8% through 1A and 0.05% through 1B at 50 Pa. Superseded by the sweeps below.

### Each layer alone afterwards, 50 Pa, 23:06:35-23:11:25 (`after1.csv`, `after.py`)

| Piece | Inlet, real | Outlet | Before | After | Logs | QF kept |
|---|---|---|---|---|---|---|
| 1A (front) | 648,000/L | 6,230/L ± 1% | 0.088% | 0.96% | 3.06 to 2.02 | 66% |
| 1B (back) | 593,000 | 537 ± 6% | 0.045% | 0.091% | 3.35 to 3.04 | 91% ± 2 |

- Dose on 1A about 830 mg/m² (1,100 if ln P rose in a straight line with dose; the single-layer curve's shape is used instead).
- The slow single-layer curve keeps 54% at 830 mg/m² with its doses as they stand (6.0 cm/s at 6 V).
- 1B lost 9% of its QF. By 0.3 µm count only about 4.5 mg/m² got through 1A, which should have cost 1B about 1%. Its loss is what 48 mg/m² does to a front layer. Same as the BFE99 two- and five-layer tests. Explanation (the tester): particles under 0.3 µm, which the counter does not see.

## Stack 2 before its burn: 2A and 2B alone at 200 Pa, from 23:19:40 (`fresh200.csv`, `fresh200.py`)

About 31 cm/s. Inlet 141 and outlet 142 read out by the tester.

| Piece | Inlet, real | Outlet | 0.3 µm through | Logs | Old-fan speed curve, from its 50 Pa reading |
|---|---|---|---|---|---|
| 2A | 493,000/L | 3,170/L ± 2% | 0.64% | 2.19 | 0.63-0.72% |
| 2B | 481,000 | 3,040 ± 1% | 0.63% | 2.20 | 0.59-0.68% |

Together 0.0041% (4.39 logs) with 200 Pa across each. -ln P goes as pressure^-0.24 between 50 and 200 Pa, the same as the older fan's sweeps.

## Burn 2, part 1: 2A in front, 2B behind, 400 Pa (200 each, about 31 cm/s), 23:27:16-23:29:58 (`burn2.csv`, `after2a.csv`, `after2.py`)

22 outlet readings, 304 rising to 3,600/L. 400-402 Pa until the holder's two halves split at 23:29:58; the tester switched off. Then each layer alone at 200 Pa, 23:35:25-23:40:29:

| Piece | Before | After | Logs | QF kept |
|---|---|---|---|---|
| 2A (front) | 0.64% | 3.0% | 2.19 to 1.52 | 69% |
| 2B (back) | 0.63% | 0.72% | 2.20 to 2.14 | 97% |

- 2A's first inlet reading (623,971) was withdrawn by the tester; 617,548 and 606,551 used. Which piece came first was not said; taken as 2A.
- Dose on 2A 443 mg/m², just over half of stack 1's 830. About 9 mg/m² reached 2B by 0.3 µm count.
- Back layer against front, share of QF lost: 3% against 31% here, 9% against 34% in stack 1. So far the faster burn has not damaged the back layer more; the doses differ.

### The same two layers at 50 Pa, 23:43:20-23:47:25 (`after2a_50.csv`, `after2_50.py`), for a like-for-like comparison with stack 1

| | Speed while loading | Dose on front, mg/m² | Front, before to after | Front QF kept | Back, before to after | Back QF kept |
|---|---|---|---|---|---|---|
| Stack 1 | 10 cm/s | 830 | 0.088% to 0.96% | 66% | 0.045% to 0.091% | 91% |
| Stack 2 so far | 31 cm/s | 443 | 0.085% to 0.96% | 66% | 0.077% to 0.10% | 96% |

- QF kept is good to about 2 points, mostly from counting in the fresh readings.
- 2A has lost as much as 1A at just over half the dose. At 443 mg/m² 1A would have kept about 73%. If ln P is taken to rise in a straight line with dose, the doses are 1,100 and 558, the same ratio.
- 2B: 13 readings falling from 1,071 to 413-693; all used. One was read out as "A57", taken as 857.
- 2A's inlet: 560,427 and 555,701 (the tester).

## Burn 2, part 2: 2A and 2B again at 400 Pa, 23:50:44-23:52:38 (`burn2b.csv`, `burn2b_estimate.py`)

16 outlet readings, 6,619 rising to 19,681, then 3,208/L at the end; 400-401 Pa.

### Each layer alone afterwards, 23:55-00:02 (`after2b.csv`, `after2b.py`)

| Piece | Pressure | Before | After | Logs | QF kept |
|---|---|---|---|---|---|
| 2A (front) | 200 Pa | 0.64% | 4.9% | 2.19 to 1.31 | 60% |
| 2B (back) | 200 Pa | 0.63% | 0.98% | 2.20 to 2.01 | 91% |
| 2A (front) | 50 Pa | 0.085% | 2.3% | 3.07 to 1.63 | 53% |
| 2B (back) | 50 Pa | 0.077% | 0.18% | 3.11 to 2.74 | 88% |

- Part 2 added 985 mg/m² to 2A, 1,428 in total (1,544 by the straight-line method).
- 2A's second inlet at 200 Pa was read out as "683.36", taken as 683,360. 2A's inlets at 50 Pa: 647,733 and 659,063.
- Both layers keep more of their QF when measured at 200 Pa than at 50 Pa, by 3-7 points, so the comparison below uses 50 Pa only.

## Result: does damage depend on speed? (50 Pa sweeps, `qf_vs_dose.png`)

| | 10 cm/s | 31 cm/s |
|---|---|---|
| Front layer keeps, at 830 mg/m² | 66% | about 59% (between 66% at 443 and 53% at 1,428) |
| Back layer keeps, at 830 mg/m² on the front | 91% | about 93% (between 96% and 88%) |
| Back layer's loss as a share of the front's | 0.27 | 0.25 |

- Front layer: somewhat more damage per mg at three times the speed, about 7 points at 830 mg/m² (9 by the straight-line doses). QF kept is good to about 2 points; one stack each.
- Back layer: no sign that faster loading carries the damage deeper.
- Earlier sample 8 curve (`../2026-12-26-sample8-teda-p3`): at 443, 830 and 1,428 mg/m² it gives 65, 54 and 45% (26 Pa at 6 V), against 66, 66 and 53% measured here.
- How solid (`compare.py`): the front-layer gap at equal dose is 3-10 points if stack 1's dose is anywhere from 580 to 1,100 mg/m². Smoke going deeper into the layer at speed would by itself give about 3 points (slice model: early smoke does the most damage, so spreading it over more fibre costs more QF). Small and not firm on one stack each.
- Back layer at 830 mg/m² on the front: 9% of QF lost at 10 cm/s, 7% at 31 cm/s, each ± 2, although about five times as much 0.3 µm smoke by count got through to it at 31 cm/s (22 against 4.5 mg/m²). So the 0.3 µm count reaching it does not set its damage.
- Planned (the tester, 27 Dec): the same at about 1 cm/s, near the PAPR's own speed.
