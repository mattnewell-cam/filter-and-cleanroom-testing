# Resistance of BFE99 25 gsm, one layer: 100 L bag fill, 24 Dec 2026, 20:45-20:50

- Held at about 80 Pa across the filter for 3.5 min (`bag_fill.csv`, SDP810 at 10 Hz). `resistance.py` integrates the pressure, so it needn't be constant.
- Result: 7.9 Pa per cm/s with the 74 mm cup (43 cm², confirmed by the tester). Bag 73 x 85 cm flat (the tester), 100.6 L by our formula, so 7.8; the script uses 100 L.
- Sum runs from the bag being released (20:45:57) to the fan going off (20:50:47), with the bag's leak subtracted (the tester's method). The leak is set by the steady end, 34 Pa across the filter, which counts as zero net air.
- Bag pressure at the steady end is at least 46 Pa, more because the fan makes more pressure at lower flow; its value doesn't affect the result. How the leak rises with bag pressure (power 0.5 to 1) changes it by about 1-2%.
- After switch-off the reading went to -24 Pa, air going back out through the filter, so the sensor is across the filter.
- Effect on the earlier BFE99 results, which assume 4.25 Pa per cm/s (Liu 2020), using 6.1 in `../2026-12-23-bfe99-25gsm/face_velocity.py`:
  face velocities and mg/m² doses fall by 28-30% (piece 4 at 5 V: 3.0 to 2.1 cm/s; 1,471 to about 1,050 mg/m²). The fan's pressure barely changes, so kPa⁻¹ QFs fall only 1-4%, but belong to the lower velocities. Percentages of starting QF don't change.
  This uses the 7530 curve with no warm-up. About 17 Pa was read at 5 V on the warm fan on 24 Dec (setup not recorded) against 13 Pa modelled; if that was across the filter in the loading runs too, velocity was about 2.8 cm/s and dose only about 7% lower.

## Second fill: small bag, about 16-22 Pa, 21:19-21:23 (`bag_fill_small.csv`, `resistance_small.py`)

- Bag 47 x 49.7 cm flat (the tester). Our formula, V = (W²L/π - 0.112W³)/1000, gives 23.3 L.
- Same sum as the first fill, leak subtracted: 3,400 Pa s, so 6.2 Pa per cm/s. The steady end was only 3.3 Pa, so the leak term is about 3%.
- Sensor zero read +0.7 Pa just before and -0.6 just after: about ±4%.
- Disagrees with the first fill (7.8, 100.6 L by the same formula). Unexplained.

## Third fill: small bag, about 60 Pa, 21:34-21:35 (`bag_fill_small_fast.csv`, `resistance_small_fast.py`)

- 70 s, steady end 12.3 Pa, 3,270-3,290 Pa s net: 6.0 Pa per cm/s. Taken as the small bag from the total air; the tester didn't say which.
- Agrees with the second fill (6.2 at about 18 Pa), so pressure doesn't explain the first fill's 7.8. Use 6.1.
- The first fill's big bag leaked far more at the end (34 of 80 Pa). Air also escaping while it filled would push its result up; not tested.

## Fourth fill: big bag, about 50-73 Pa, 21:47-21:54 (`bag_fill_big_2.csv`, `resistance_big_2.py`)

- 446 s, steady end 51 of about 73 Pa, 23,000-24,100 Pa s net: about 10 Pa per cm/s. Taken as the big bag from the total air; the tester didn't say which. The tester called it "even worse".
- The bag was disturbed at 21:53:46; pressure jumped from 47 to about 60 Pa, then settled at 51.
- The two big-bag fills disagree with each other (7.8, 10) and leaked most at the end (34, 51 Pa); the two small-bag fills agree (6.0, 6.2) and leaked least (12, 3 Pa).
- If the layer is 6.1, the big bag lost 45 L in the first fill and 104 L in this one, 9 and 14 L/min on average, against 15 and 22 L/min at the end. So a leak through the whole fill could account for both. Not shown directly.
- Keep 6.1. **Reopened 28 Dec (the tester): dropping the two big-bag fills isn't well supported.** TEDA's resistance has since been found to rise with pressure (4.4 at 29 Pa to 7.2 at 397), and the same rise from 6.2 at 18 Pa would give 8.3 at 80 Pa, close to the first fill's 7.8. The small-bag 6.0 at 61 Pa doesn't fit that. So 6.1 is good near 18 Pa, where the BFE99 pieces were loaded (5 V); above that it could be up to about 8.

## Was dropping the 10 justified? Rechecked 1 Jan 2027

- **Dropping the 10 itself: yes.** Up to the moment the pressure starts to drop, that fill gives 8.1. The rest comes from the last 165 s, when up to 70% of the loose-bag flow was leaking out and the bag was knocked. The same bag at a slightly higher pressure gave 7.8.
- **Settling on 6.1: no.** Counted the same way, up to the drop, the two big-bag fills give 7.2 and 8.1. To get 6.1 from the fourth, at least 32 L would have to leak out before the bag began to tighten, about a third of the end leak, while it was still loose. Nobody tested that. The leak was a guess made that evening.
- So the resistance is somewhere around 6 to 8, not settled. At 8, the true speeds and doses would be 24% lower than the ones worked out with 6.1.
