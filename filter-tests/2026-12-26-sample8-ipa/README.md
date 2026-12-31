# Sample 8 (TEDA TDKHP3), IPA discharge — before/after

Fresh piece of sample 8, swept over fan voltage before the IPA discharge. 26 Dec 2026.
Counter 141 at the outlet (raw readings multiplied by 0.947 to match 142), 142 at the inlet.
Inlet steady at 602,600/L displayed over the run = 813,600/L real after the undercount
correction (`2026-12-26-undercount`). Outlet counts are low enough that the correction is
under 0.5% and is not applied.

`before.csv` holds every reading: the USB log of counter 141 (one a minute) and the
screen photos (one every 8 s). `fit.py` reads it.

## Before IPA

| volts | face velocity | n | outlet /L | 0.3 µm through | logs |
|---|---|---|---|---|---|
| 6 | 6.0 cm/s | 2 | 934 | 0.115% | 2.94 |
| 9 | 11.8 cm/s | 6 | 3,301 | 0.406% | 2.39 |
| 12 | 18.9 cm/s | 8 | 6,597 | 0.811% | 2.09 |

**log PF ∝ v^-0.30**, fitted on the 6 and 12 V points. It predicts 9 V at 2.40 logs against 2.39 measured.

Velocity: the old fan's pressures (26, 57 and 95 Pa, warm sweep of 24 Dec, not measured in this run) over the
resistance measured at those pressures (4.4, 4.8 and 5.1 Pa per cm/s, `../2026-12-26-sample8-resistance`).
Earlier versions assumed 3.5 cm/s at 6 V.

Extrapolating one layer to the PAPR duty point of 200 L/min, well outside the measured
range:

| area | face velocity | logs | Pa fresh |
|---|---|---|---|
| 0.2 m² | 1.67 cm/s | 4.3 | 7 |
| 0.3 m² | 1.11 cm/s | 4.9 | 5 |
| 0.4 m² | 0.83 cm/s | 5.3 | 4 |

Against the requirement (3 logs, at most 80 Pa after 1,000 h) one layer has 1.3 to 2.3 logs of margin
fresh. Loading is what spends it, and this piece is unloaded. The extrapolation also
assumes the electret contribution keeps growing as velocity falls, which it cannot do
indefinitely.

The 6 V figure of 0.115% through is about twice the 0.058% measured on the fresh piece in
`2026-12-26-sample8-teda-p3`. Pieces from one sheet differ by up to about 20% in quality
factor, which covers a gap this size.

## After IPA

Same piece, discharged with isopropyl alcohol, read 17:41-17:43. Outlet from six screen
photos (counter 141), inlet from the USB log of 142. The room had been let down to a lower
smoke level, so the inlet is 287,000/L displayed = 327,400 real against 813,600 before;
penetration is a ratio, so that does not matter. The outlet counts are high enough here
that the undercount correction is applied to both sides (+7.4% on the outlet, +14% on the
inlet). `after.csv`, `after.py`.

| | outlet /L | 0.3 µm through | logs |
|---|---|---|---|
| 6 V, discharged | 175,800 | **53.7%** | 0.27 |

Only one plateau was photographed; 9 and 12 V were not repeated after the discharge.

**The charge is doing about 91% of the work.** 2.94 logs before, 0.27 after, so the piece
keeps 9% of its quality factor. The same test on BFE99 25 g/m² on 24 Dec
(`../2026-12-24-bfe99-small-holder`) left 40% through at 5 V against 2.25% charged — 0.40
logs out of 1.65, so BFE99 kept 24%.

Sample 8 is the heavier medium (30 against 25 g/m²) and much the better one charged, but
discharged it is the *worse* of the two: 53.7% through at 6.0 cm/s against BFE99's 40% at
3.0 cm/s. Its fibres must be coarser, with the charge making up the difference. That is
the figure that matters for long storage and for oily loading, both of which spend
charge: sample 8 has less to fall back on. Its floor is 54% through, and the heaviest
incense dose so far (5,266 mg/m², `../2026-12-26-sample8-teda-p3`) had only taken it to
21%, so loading had not come close to stripping the charge the way IPA does.

The velocities are not identical between the two media (6.0 against about 3.0 cm/s), so treat the 9% against 24% as the
comparison, not the 53.7% against 40%.
