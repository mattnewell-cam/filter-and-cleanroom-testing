# Salt loading, continuous inlet and outlet logging: 26 Dec 2026, 17:53-18:54

**Doses redone 26 Dec at 6.0 cm/s, from the measured resistance (`../2026-12-26-sample8-resistance`): 1.71 times the figures in this file, which use the earlier 3.5 cm/s. Window B is 2,409 mg/m², window C 6,155, the end 6,178. The scripts and graphs use the new speed.**

Nebuliser into a box, 0.3 µm counts at the inlet (counter 142) and outlet (counter 141, x 0.947 to match 142) logged all the time, instead of separate loading and sweeps. `temtop_141.csv`, `temtop_142.csv`: the USB logs from 17:44. `photos.csv`: ten screen photos of the outlet counter, 17:57:59-18:01:39. `analyse.py` does the numbers, `plot.py` makes `salt_run.png`.

Sample 8 (TEDA TDKHP3) at 6 V (the tester). The speed, 3.5 cm/s, is the assumption carried from `../2026-12-26-sample8-teda-p3` and enters only the dose.

## The inlet counter saturates

Inlet display peaks at 1.87M/L (18:38), as the incense runs did (1.94M). Past that, with the real concentration still rising, the display falls and the size channels merge. Every nebuliser burst went through it (grey circles in the top panel). The two branches separate cleanly on the size ratios, none in between except the rows crossing the peak:

| inlet rows | 0.3 µm displayed | 0.5 / 0.3 | 1.0 / 0.3 | PM2.5 shown |
|---|---|---|---|---|
| settled salt aerosol, normal branch (18:22-18:26, 18:41-18:54) | 660,000-1,070,000 | 0.57-0.61 | 0.090-0.102 | 770-2,460 µg/m³ |
| saturated (18:07-18:10, 18:28-18:34) | 360,000-790,000 | 0.86 | 0.65-0.68 | 42-215 µg/m³ |

An inlet row counts as usable here when 1.0/0.3 is at most 0.115 and the display is at most 1.1M/L. For those the incense undercount correction is applied (real = displayed / (1 - 4.30e-7 x displayed), `../2026-12-26-undercount`). Whether it carries over to salt is not shown independently; the same display peak is the only evidence, and the correction is 1.4-1.9x over the usable range. **Inlet counts in the saturated rows say only that the real concentration is far above 9M/L.**

The outlet counter never gets near this (peak 155,000/L, correction 7%).

## Penetration, 0.3 µm

Outlet reading divided by the usable inlet 20 s earlier (shifting by 0 or 40 s moves the means by under 5%):

| window | outlet readings | outlet /L | inlet real /L | through | logs |
|---|---|---|---|---|---|
| A 17:57-17:59, before the first big burst | 9 (2 USB, 7 photos) | 328 | 500,000 | 0.066% | 3.18 |
| B 18:23-18:26, after three bursts | 3 | 751 | 1,095,000 | 0.069% | 3.16 |
| C 18:42-18:51, after the fourth | 10 | 1,274 | 1,128,000 | 0.113% | 2.95 |
| D 18:52-18:54 | 2 | 913 | 1,031,000 | 0.089% | 3.05 |

- A to B: outlet scales with the inlet (x2.3 against x2.2), so no change through bursts 1-3.
- B to C: at the same inlet (1.10M against 1.13M real) the outlet rises x1.7 (751 to 1,274). Each reading carries about 15% counting noise, so B (3 readings) is +-11% and C (10 readings) +-5%: the rise is real, but **the outlet count cannot tell filter damage from a floor** that grows as salt coats the outlet side. It is not a bypass leak, which would pass every size alike: at 1 µm the outlet reads 6.6/L (10 readings) against 74,000/L displayed at the inlet, 0.009%, where 0.3 µm gives 0.11%.
- Within C the ratio drifts from 0.089% to 0.126% while the inlet falls, and the last two readings drop to 0.08-0.09%; both are within the counting noise.
- Log PF at the end is 93% of the start (2.95 against 3.18), if A and C are the same piece at the same speed.

## Dose

Outlet count / penetration x 3.5 cm/s (assumed) x K, integrated over the outlet log (17:57:47 to 18:54:48), with the penetration following the measured windows: ln P linear in dose between A, B and C, flat at C afterwards (`dose_curve.py`; same method as `../2026-12-26-sample8-teda-p3/loading.py`). K = 814 µg/m³ per million/L real 0.3 µm count: the counter's PM2.5 over the corrected count at the settled minutes, 18:43-18:54 (sd 14); incense was 555-721.

| segment | outlet peak /L | dose, mg/m² PM2.5 | cumulative |
|---|---|---|---|
| burst 1, 17:59:50-18:06:50 | 44,900 | 324 | 324 |
| burst 2, 18:06:50-18:14:00 | 84,400 | 784 | 1,108 |
| burst 3, 18:14:00-18:23:00 | 66,000 | 294 | 1,402 |
| burst 4, 18:23:00-18:42:00 | 155,000 | 2,178 | 3,580 |
| 18:42-18:54 | 1,400 | 24 | **3,604** |

Window B sits at 1,405 mg/m², window C at 3,590. **Uncertainty is about 6%.** Letting P rise linearly with dose instead of exponentially changes C by 1%. The counting noise in the three penetrations (A 14%, B 11%, C 5%) moves C by -2.5/+3.0%, -4.9/+5.6% and -1.6/+1.7% respectively, 5.7% in quadrature (3,385-3,795; B 1,290-1,521). Moving all three together, which overstates it, gives 3,280-3,975. K is not in that: its spread over the settled minutes is 2%, and its basis (the counter's PM2.5) is the same as for the incense doses.

At the 18:32 outlet peak this puts the inlet at about 162 million/L (P = 0.096% there on the curve), 132 mg/m³ of PM2.5; nothing independent checks that, because the inlet counter is saturated then.

**Not in the dose:** the burst at 17:54-17:56, because the outlet counter was not logging then (its first row is 17:57:47). Whether the filter was in during it is not known. The inlet logger has a gap 17:58:23-18:05:23, so window A uses the two rows either side of it.

## Against incense (sample 8, 6 V)

Incense: penetration x5.5 (0.058% to 0.32%) after 71 mg/m², and x360 after 3,072 mg/m². Salt: no change through the first 1,400 mg/m², and x1.7 after 3,600 (QF kept 99% and 93%). Incense had cut sample 8's QF to 22% by 2,599 mg/m². Doses use each aerosol's own K, so they are not on exactly the same mass basis, but K would have to be off by two orders of magnitude to close the gap.

`qf_vs_dose.png` (`plot_qf.py`): the standard graph, salt next to the BFE99 and sample 8 incense curves. QF kept = ln P / ln P(window A) at the same pressure drop. Salt points: A 100%, B 99% at 1,405 mg/m², C 93% at 3,590 mg/m².
