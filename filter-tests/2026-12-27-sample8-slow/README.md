# Sample 8 loaded with incense at about 1 cm/s, 27 Dec 2026, burn from 01:38:00

The tester's aim: does slow loading, near the PAPR's own speed, spare the layer behind compared with 10 and 31 cm/s (`../2026-12-26-sample8-speed`)?

- Pieces: taken as A, B and C stacked, all fresh, swept at 100 Pa just before (`../2026-12-27-abc-100pa`). Number of layers and order not stated.
- Pressure across the stack: about 15 Pa set by the tester, 13.8 mean over 01:38. Per layer 4.7 Pa: 1.6 cm/s by the power law fitted from 29 Pa up, 1.1 if the resistance stays at its 29 Pa value (4.4 Pa per cm/s). Both are extrapolated below 29 Pa.
- No outlet readings. Dose will come from burn time, room readings as a weak check, and the front piece's loss of QF (the tester).
- Time to 830 mg/m² depends on how much of the stick's smoke goes into the blower, not on air speed (the tester queried the first estimate, 31-57 min, which assumed the same concentration as before). If all of it goes in, slower air only means thicker smoke. Stack 1 at 10 cm/s took 136 mg/m² a minute and stack 2's first burn at 31 cm/s took 164, so 5-6 min; stack 2's second burn took 518, so under 2 min. Smoke escaping past the inlet makes it longer: the flow is only about 3 L/min here, against about 26 and 80.

## After the burn (`after.csv`, `pressure.csv`)

Burned until 01:44 (the tester); fan off 01:44:35. Stack pressure 13.7 Pa rising to 14.2, about 4%. No outlet readings.

First piece alone at 100 Pa, 01:46:10-01:48:30, taken as A in front: 0.080% to **0.239%** through, **85% of QF kept** (if it were B, 98%; C, 120%, so not C). Second inlet was read out as "finishing outlet", taken as the inlet.

- For the same 6 min of burning, the front layer at 10 cm/s kept 66% (swept at 50 Pa); at 31 cm/s, 66% after 2.7 min and 53% after 4.6. Sweeping at 200 Pa instead of 50 gave 3-7 points more, so 100 Pa may flatter this one by a few.
- 85% is what about 170 mg/m² did at 10 cm/s (sample 8 curve, scaled to stack 1's 66% at 830).
- This piece alone can't say whether less smoke went in or slow smoke does less harm. The room's real count rose by about 610,000/L (268,000 to 879,000), against about 470,000 over stack 1's 6 min (176,000 to 648,000), so more smoke probably escaped here. The 5-6 min estimate for 830 mg/m² assumed none did.

## Second burn and the sweep of all three layers (`after.csv`, `after.py`)

Stack back on at 15 Pa, fan on 01:51:40-02:00:05 (from the pressure log; the tester gave no times). Then each layer alone at 100 Pa, taken in the order A, B, C (the tester named only C, the last).

| Layer | Fresh | After burn 1 | After burn 2 | QF kept |
|---|---|---|---|---|
| A (front) | 0.080% | 0.239% | 0.403% | 77% (85% after burn 1) |
| B | 0.205% | not swept | 0.314% | 93% |
| C | 0.666% | not swept | 0.395% | 110%, not possible |

Each +-1.4 points or less.

- **C is unexplained.** It let less through after the smoke. No order of the three pieces makes all of them come out at or below 100%. So C gives no result.
  - Not air getting round it: the tester says none did in any run.
  - Not fresh smoke being easier to catch (the tester's idea, he doubted it too): that would need -ln P at least 11% higher in fresh smoke. 2A and 2B went from 50 Pa in smoke at least 40 min old to 200 Pa in smoke 17 min old and followed the usual pressure curve (exponents -0.244 and -0.250, against -0.24 to -0.26), so any such effect is about 1-2%.
  - Not a mix-up with A, which read the same (0.403%): the tester confirms the last run was C.
  - Weak clue: C's outlet count fell 15% during its fresh run with the inlet steady (2.8 standard errors, but one of seven runs looked at), so it may already have been improving. Cause unknown.
  - Also possible: something wrong in C's fresh run other than a leak; its fresh reading is 2.8 sd below the other six fresh pieces.
- **Layer behind:** B lost 7% while A lost 23%, a ratio of 0.31. At 10 cm/s it was 9% and 34% (0.27); at 31 cm/s 4% and 34%, then 12% and 47% (0.11, 0.25). No sign that slow air spares the layer behind, against the diffusion argument. One stack per speed; the faster ones were swept at 50 Pa.
- A's 77% is what about 260 mg/m² did at 10 cm/s (same scaling as above).
