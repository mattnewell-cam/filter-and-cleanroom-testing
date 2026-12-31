# PM2.5 against 0.3 µm count, counter 141, fresh incense: 24-26 Dec 2026

`plot.py`, `temtop_141.csv` (its 1 min log), `pm25_vs_count.png`. 88 settled minutes above 100,000/L from 24 Dec 18:00, all before the filter; minutes where count or PM2.5 moved 10% or more are left out, because PM2.5 lags the count.

- Within one smoke PM2.5 is close to proportional to the count. Between smokes the ratio runs from about 430 to 770 µg/m³ per million/L, rising with coarseness (0.5 µm count over 0.3 µm count).
- Below 500,000/L, incense coarser than 30% and not 26 Dec: ratio ~ coarseness^1.45, scatter 2.7%.
- Undercounting above 500,000/L: no sign of it to about 630,000/L. The 26 Dec ratio is 10% above that fit below 500,000/L (10 min) and 9% above it over 500,000/L (3 min); 25 Dec over 500,000/L is 2% above (18 min). So the higher ratio in sample 8's second sweep (about 765 against 682) goes with coarser smoke, 42-43% against 40%.
- A 0.3 µm undercount would also raise the measured coarseness, so an undercount of a few percent can't be ruled out.
- Left off the graph: the 10 V degradation run (night of 23-24 Dec: different setup, aged room smoke rather than fresh incense (the tester), 141 after the filter, about 215-275) and the 24 Dec daytime bursts (141 after the filter).
- PM2.5 per count did fall through the 23-24 Dec run, as the tester suspected: after the filter 271 at 04:00 to 242 at 11:00 (-11%), 0.5/0.3 µm 22.2% to 19.3%. Before the filter (142) 517 at 09:00 to 417 at 11:00; earlier values are inflated by saturation, and part of the 09:00 figure may be.
- The filter accounts for more of that run's low ratio than ageing: at 11:00 the same smoke read 417 before it and 242 after.
- So PM2.5 only gives the count if the ratio comes from the same smoke.

## Above 600,000/L (`plot_full.py`, `pm25_vs_count_full.png`)

Adds the bare counter's photos from 24 Dec (to 858,000/L) and counter 142 before the filter on the night of 23-24 Dec (to 1.92 million/L). The first graph missed these: it used only 141's log, and its settled-minute rule dropped most of the few high minutes.

- Nothing sudden at 600,000/L. Fresh incense stays near the 682 line to 858,000/L (about 510-700 µg/m³ per million/L above 600,000/L).
- PM2.5 climbs steeply from about 1.3 million/L; the count stops at about 1.9 million/L.
- Which one is wrong, from the same smoke after the filter, where 141 was well within range:

| Before the filter | Count, before / after | PM2.5, before / after |
|---|---|---|
| 40,000/L (11:30) | 4.2 | 8.0 |
| 0.78 million/L (11:00) | 4.0 | 6.9 |
| 1.1 million/L (09:00) | 3.7 | 7.6 |
| 1.5 million/L (06:00) | 3.7 | 10.6 |
| 1.7 million/L (04:00) | 3.8 | 15.0 |

- Read alone, that says the count holds to about 1.7 million/L and PM2.5 over-reads from somewhere above 1.1 million/L. It assumes the filter stayed steady from 04:00 to 11:30, and it has nothing between 40,000 and 780,000/L, so it doesn't test the step at 600,000/L. Part of the PM2.5 rise could be real large particles, which the filter catches better.
- At the ceiling both are wrong: by the ratios just before the heavy smoke (10.8 and 466 µg/m³ per million/L at 00:10), the count was about 20% low and PM2.5 about 3 times too high at 00:40.

### The count does read low above about 600,000/L (`../2026-12-24-bfe99-direct-incense/undercount.py`)

First said on 24 Dec; an earlier version of this note wrongly withdrew it. Fresh incense, same counter as overnight (142: 141's log matches the PTFE-covered counter's burst 8 photos), true count over displayed at 606,000-858,000/L:

| Check | True / displayed |
|---|---|
| BFE99 sweeps: factor that makes QF fall smoothly over all 11 sweeps | 1.25 (about 1.07-1.47) |
| PTFE-covered counter side by side, at 606,000 and 752,000/L, against 400,000-482,000/L | 1.19, 1.13 |
| What the PM2.5 rule applies (PM2.5 / 555) | 1.00 at 606,000, rising to 1.26 at 858,000; mean 1.14 |

- With displayed counts the filter appears to improve at 10 V after burst 4 (13.7% to 12.7% through), which isn't credible.
- So working back from PM2.5 above 500,000/L (the tester's rule) is about the right size there. **Keep it for the BFE99 sweeps.**
- 504,000-539,000/L: the PTFE-covered counter puts the count about 4% low. The tester has seen it run low at 500,000-600,000/L.
- **Not reconciled** with the overnight table: a counter that is 13-25% low at 600,000-860,000/L should be much further out at 1.6 million/L, and the overnight ratio shows no such change. Either the filter's penetration drifted that night, or the daytime checks overstate it.
- The coarseness test above ("no sign of it to about 630,000/L") is weak evidence: it has 3 settled minutes above 580,000/L.
