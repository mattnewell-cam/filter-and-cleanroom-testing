# How far the Temtop reads low at high counts: 26 Dec 2026, 16:15-16:51

- The tester's test: counter 142 uncovered next to counter 141 behind PTFE with a small hole, incense raised then lowered, both logging every minute. First run 16:15-16:28 (`pairs.csv`, bare display up to 1.36 million/L), second 16:36-16:51 with much heavier smoke (`pairs2.csv`; the hole's covering was off by 16:51:24, when both read 1.21 million).
- The logs from 16:10 to 16:14 are left out: the covered count jumped between 0 and 8,800/L with a steady 675,000/L outside, so the hole was still being set up.
- **Correction in use (0.3 µm): real = displayed / (1 - 0.43 x displayed in millions).** `fit.py`: uncovered/covered ratio 22.8 ± 0.3, 0.430 ± 0.008, scatter 2.2%, 21 pairs, bare display 0.26-1.85 million. Real / displayed: 1.09 at 200,000, 1.27 at 500,000, 1.52 at 800,000, 1.75 at 1 million, 2.4 at 1.36 million, 3.2 at 1.6 million, 4.9 at 1.85 million.
- The first run alone (0.415, ratio 22.3) predicted the second run's readings at 1.17-1.85 million to within 4%.
- The other usual form, displayed = real x exp(-tau x real), is ruled out: 8.4% scatter over both runs.
- Two pairs not fitted, 16:37:24 (+35%) and 16:47:24 (-19%): each is the first minute after the smoke fell more than tenfold. They are off in opposite directions; cause not known. With them in, 0.462 and 7.6% scatter.
- **Past about 1.9 million displayed the reading falls as smoke rises.** 16:41-16:46: covered counter 1.34 to 1.84 million (70-200 million/L real if the correction holds that far), bare counter 1.94 down to 1.52 million. So 1.5-1.9 million can mean 3-5 million or over 100 million. The 1 µm channel tells them apart: 32-56% of the 0.3 µm count past the peak, under 3% in ordinary incense readings of 1.2-1.6 million.
- 0.5 µm: real = displayed x exp(0.306 x displayed 0.3 µm count in millions), up to a constant (0.297 ± 0.035 with both runs).
- Checks on other data: QF against dose for BFE99 got smoother at all three voltages; in the sweep after sample 8's burst 8, ln P rose 0.31 ± 0.09 per million/L of displayed inlet, against about 0.42 expected; after burst 9 the inlet count fell at half the rate of its PM2.5, as expected.
- Assumes 141 loses particles the same way as 142.
- `plot.py`, `real_vs_displayed.png`.
- `plot_all.py`, `real_vs_displayed_all.png`: every reading, log scale. For 16:41-16:46 the covered count times 22.8 with no correction is already 31-42 million/L; 72-203 million corrected.
