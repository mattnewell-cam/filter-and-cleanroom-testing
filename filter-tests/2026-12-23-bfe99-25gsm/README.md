# BFE99 25 gsm meltblown, single layer: the tester's tests, 23 Dec 2026

- `readings.csv`: every photo in time order (photo 126 is the first taken, 1 the last), with test, inlet/outlet and fan voltage. Times are from the counter's screen.
- `summary.csv`: averages per voltage; penetration uses the inlet interpolated in time between the inlet readings either side (none after ambient, so that uses the one before).
- `raw/`: Haiku's transcriptions, checked against the photos by eye; corrections are in `group.py` (`FIX`). `photos/` is local only, not in git.
- `volts_from`: `photo` = supply photographed; `sequence` = inferred from the 3, 4, 5, 6, 8, 10, 12 V order; `stated` = as the tester stated.
- Flow and pressure were not measured. `face_velocity.py` estimates them from the measured GDSTIME 7530 curve (12.1 V, scaled Q ~ V, P ~ V²), the 74 mm holder (43 cm²) and 4.25 Pa per cm/s for the layer, which is a published 25 g/m² meltblown (22.45 Pa at 5.33 cm/s, 60.7 Pa at 14.16 cm/s, [Liu 2020](https://pmc.ncbi.nlm.nih.gov/articles/PMC7662889/)), not this sample. Dust loading ignored.
  Face velocity at 3, 4, 5, 6, 8, 10, 12 V: 1.1, 1.9, 2.9, 4.2, 7.2, 11, 15 cm/s. At 10 V: 28 L/min, 47 Pa (9 cm/s if the layer is 5.3 Pa per cm/s (a seller's upper limit)).
- In the charged sweep voltage always rose with time, so any loss of charge from incense is mixed in with the velocity effect.
