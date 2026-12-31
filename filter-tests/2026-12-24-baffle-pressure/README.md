# Pressure against fan voltage, double baffle on then off: 24 Dec 2026, 20:05-20:10

- SDP810 at 10 Hz over USB, `pressure_2026-12-24_200439.csv`; averages per step in `steps.csv`, graph from `plot.py`.
- 2 to 15 V in 1 V steps (the tester), on first, then off. The tube was in the wrong port, so the log is negative; the real pressure is positive and is plotted that way (the tester). Zero before and after: -0.02 Pa.
- Tapping point, fan and filter in the holder not recorded.
- The two sweeps can't be compared: the fan was still warming up in the first (baffle on). Baffle off read higher up to 13 V (5.4-5.9 Pa at 7-9 V) and lower at 14-15 V.
- Check at 20:16-20:18 (`..._warm-check.csv`), baffle back on: 12 V climbed from 88 to 100 Pa over 75 s and was still rising; then 5 V read 19.0 Pa, against 13.7 cold with the baffle on and 17.6 with it off. So warm-up caused the low readings, not the baffle. The baffle's own effect is still unmeasured; it needs on/off readings close together on a warm fan.
- Warm-up changes pressure at a set voltage by up to about 40% at 5 V, so voltage alone doesn't fix the flow in the filter tests.
