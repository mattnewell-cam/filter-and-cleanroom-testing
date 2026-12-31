# BFE99 25 gsm, five layers: how fast does the damage fall off with depth? 25 Dec 2026, from 00:22

Plan: pretest layers 3-5 at 5 V; stack at 11 V (est. 2.1 cm/s); 9 min burn, sweep at 5 V, restack, 9 min more, sweep again. No control piece; layer 5 checks for drift.

## Pretests at 5 V (`pretest.csv`, `pretest.py`, `temtop_141.csv`)

Outlet from the tester's photos, inlet from 141's log x 0.947. Pieces are 3, 4, 5 and 5b (the tester; 5b is a second piece tried because 5 read high).

| Piece | Time | 0.3 µm | 0.5 µm |
|---|---|---|---|
| 3 | 00:22:55-00:23:53 | 1.7% | 0.97% |
| 4 | 00:26:20-00:27:00 | 2.4% | 1.4% |
| 5 | 00:30:13 | 4.1% | 2.3% |
| 5b | 00:32:10-00:32:33 | 4.0% | 2.35% |

- Earlier fresh pieces: 2.0-2.6%. 5 and 5b are high; the inlet fell slightly (302k to 275k/L), so it isn't the smoke.
- Not a leak past the filter: a leak would put 0.5 µm at 3.1-3.2%. Faster air predicts 2.3%, as measured. A piece with weaker charge gives nearly the same ratio (smoke-damaged piece: 9.4% and 5.9%), so the ratio can't separate those two.
- As faster air, 4.1% is what about 7 V would give (interpolated between 5 and 10 V). Over-warming the fan adds only about 15% pressure at 5 V (19.1 against 16.6 Pa), so is not enough alone.
- Pressure sensor read zero during the pretests. Cause settled by the second pretests below.

## Second pretests (`pretest_2.csv`, `pretest_2.py`), inlet from 141's log to 00:52

New pieces 3 and 4, then the original 3 again (order from the tester; the original 4 had been cut by the wide holder).

| Piece | 0.3 µm | 0.5 µm | -ln P against old 3 |
|---|---|---|---|
| new 3 | 3.1% | 1.8% | 11% lower |
| new 4 | 4.5% | 2.9% | 20% lower |
| old 3 again | 2.1% (1.7% at 00:23) | 1.2% | |

- Old 3 still reads normally on the same rig minutes after the new pieces read high, so the rig isn't the cause: the pieces differ. This answers the open cause above for the later pieces, and most likely for 5 and 5b.
- The tester: the pieces are cut from a strip about 7 in long of the 2.6 m wide sheet; he suspects uneven corona charging. Not tested; lighter fabric is the other candidate.
- Old 3's own repeat differed by 5% in -ln P, so that is about the repeatability.
- The wide holder's cap can slide 2 mm sideways and come off the 60 mm ledge (its rim is only 1.4 mm outside it), which cut some pieces.

Two more pieces at 00:59 and 01:01, taken as layers 1 and 2 in photo order (labels not stated): 3.7% and 3.0% at 0.3 µm, 2.2% and 1.95% at 0.5 µm. Old 3 without its first photo, which was still falling (the tester): 1.97%.

New 5 at 01:09: mean 4,832/L at 0.3 µm, about 2.4% using an inlet of about 210,000/L extrapolated from 141's 00:46-01:01 log. **Provisional:** `pretest_2.py` holds the inlet at its last logged value until the next USB export. Layers for the stack: new 1, 2, 3, 4, 5.

## First burn: 11 V, 01:16:30 to about 01:25:30 (the tester), then each layer at 5 V (`after_1.csv`, `after.py`)

| Layer | Before | After | QF kept, 0.3 µm | QF kept, 0.5 µm |
|---|---|---|---|---|
| 1 | 3.7% | 10.5% | 68% | 71% |
| 2 | 3.0% | 4.1% | 91% | 96% |
| 3 | 3.1% | 3.2% | 99% | 100% |
| 4 | 4.5% | 4.5% | 100% | 104% |
| 5 | 2.4% | 2.2% | 103% | 101% |

- Photo order taken as layers 1-5. New 5's before-value now uses 141's log (2.45%). Repeatability is about 3-5%, so layers 3-5 show no measurable loss.
- Less damage than the two-layer test (front 57-62%, back 81%), so a smaller dose or fabric that degrades differently; the dose wasn't measured.
- Loss in layer 2 / layer 1 = 0.28, against 0.46 in the two-layer test. Fits the tester's point that more gets through as the front layer degrades.
- The tester saw fewer outlet particles than the ~1 per 2 min predicted for the fresh stack; no sign of a leak.
- Inlet for layer 1 was about 550,000/L, just above the 500,000 trust limit.

## Second burn: 11 V, 01:47:30 to 02:05:30 (the tester), 27 min in total (`after_2.csv`)

| Layer | Before | 9 min | 27 min | QF kept, 9 min | QF kept, 27 min | 27 min, 0.5 µm |
|---|---|---|---|---|---|---|
| 1 | 3.7% | 10.5% | 25.4% | 68% | 42% | 43% |
| 2 | 3.0% | 4.1% | 6.8% | 91% | 76% | 78% |
| 3 | 3.1% | 3.2% | 3.6% | 99% | 96% | 98% |
| 4 | 4.5% | 4.5% | 4.3% | 100% | 101% | 104% |
| 5 | 2.4% | 2.2% | 2.0% | 103% | 106% | 104% |

- Layer 1 at 27 min is a single photo. Inlet 290,000-356,000/L, below the trust limit.
- Layers 4 and 5 read 1-6% better than at the start, so the rig probably drifted that way (slower air would do it; not checked). Dividing by their mean, 1.036, gives 40, 74, 92% for layers 1-3.
- Layer 2's QF loss as a share of layer 1's: 28% at 9 min, 40% at 27 min (46% in the two-layer test). It rises as layer 1 degrades, as the tester expected.
- Whole stack: sum of ln P 17.1 before, 14.4 after, so 84% kept (81% drift-corrected). Nine layers of the same fabric with layers 6-9 unchanged: about 90%.
- Dose not measured (no counter on the smoke at the fan inlet); estimated at the end of this file.

## Same five layers again, 11:36-11:42, no smoke logged in between (`after_3.csv`): time dependence?

About 9.5 h after `after_2.csv`. 5 V assumed and layers 1-5 in photo order.

| Layer | 0.3 µm last night | 0.3 µm now | QF now / last night, 0.3 µm | 0.5 µm |
|---|---|---|---|---|
| 1 | 25.4% | 33.5% | 80% | 89% |
| 2 | 6.8% | 7.0% | 99% | 103% |
| 3 | 3.6% | 3.5% | 101% | 102% |
| 4 | 4.3% | 3.9% | 103% | 106% |
| 5 | 2.0% | 2.1% | 98% | 101% |

- Layers 2-5: no change, within the 3-5% repeatability.
- Layer 1: 20% lower at 0.3 µm. It is one photo on each occasion, and it was the first layer measured, so an unsettled reading is not ruled out. Not established as a real change.
- Inlet 482,000-529,000/L after the 0.947 factor, around the 500,000 trust limit. An undercount there would raise every layer, and layers 2-5 did not rise.
- Smoke is coarser this time: 1 µm is about 3.8% of the 0.3 µm count, against 2.2% last night.

## Does the 0.3 µm count reaching a layer explain its damage? (`model.py`, `plot.py`, `qf_kept_by_layer.png`)

One curve of QF kept against dose for every layer, fitted to the single piece (sample 4). Layer 1's dose is back-fitted from its own measured loss, so layer 1 is not a test. Deeper layers get what the ones in front let through at 0.3 µm, updated as they degrade. Range covers two curve shapes and, at 27 min, either matching layer 1 or 3x the 9 min dose.

| Layer | 9 min model | 9 min measured | 27 min model | 27 min measured (drift-corrected) |
|---|---|---|---|---|
| 2 | 96-97% | 91% | 76-84% | 76% (74%) |
| 3 | 99.9% | 99% | 98.5-99% | 96% (92%) |

- Two-layer test, same model: back layer 94-95%, measured 82% (5 V).
- Every miss is in the same direction: more damage than the count predicts. Largest in the two-layer test; the five-layer misses are close to the 3-5% repeatability.
- Share of the front dose layer 2 would need: 19-22% at 9 min, 16-20% at 27 min, against 7% and 15-17% by count. So the needed share does not visibly rise; the rise in layer 2's loss relative to layer 1's is at least partly layer 1's loss levelling off.
- Assumes the poorer fabric follows sample 4's curve.

- Percentage of starting QF against minutes, by layer: `plot_time.py`, `qf_vs_time.png`.

## Estimated dose, mg of PM2.5 per m² at the front layer (`plot_dose.py`, `qf_vs_dose.png`; asked for by the tester 26 Dec)

| Smoke so far | From minutes x burn rate | From layer 1's loss | Used (mean) |
|---|---|---|---|
| 9 min | 390 | 353 | 370 |
| 27 min | 1,171 | 1,369 | 1,270 |

- Burn rate: 43 mg/m² a minute, the average of the 17 single-piece bursts (sample 4: 62; sample 8: 32; single bursts 23-89). With those two averages the range is 290-560 and 860-1,670. Assumes the smoke caught per minute doesn't depend on air speed (stack about 2.1 cm/s, single pieces 2.9-3.5).
- Layer 1's loss: the dose at which sample 4 had kept the same share of QF (68.4 and 41.5%). So layer 1 agreeing with the single-piece curve is partly built in; layers 2-5 are not used.
- **Undercount calibration, 26 Dec (`../2026-12-26-undercount`), now in `after.py` and `plot_dose.py`:** QF kept, layers 1-5, 73, 96, 102, 104, 106% at 9 min and 44, 78, 97, 103, 107% at 27 min (tables above are uncorrected). Estimated dose 463 (399-526) and 1,698 (1,577-1,818) mg/m². Layers 4 and 5 now read 3-7% better than at the start both times, so that offset is in the before-readings, not a drift between 9 and 27 min.
