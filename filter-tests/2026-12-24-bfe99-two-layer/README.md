# BFE99 25 gsm, two layers: does the front layer protect the back one? 24 Dec 2026, from 18:19

Plan: fresh pieces A (front) and B (back) swept alone; stack read at 7 V (about 3 cm/s, matching one layer at 5 V, estimated) and 10 V; burn at 7 V, about 450 mg/m², bare counter at the outlet; stack read again; A and B swept alone again. Single-layer comparison: `../2026-12-24-bfe99-direct-incense/` (sample 4).

## Fresh pieces, one layer each (`fresh.csv`, `fresh.py`)

- From the tester's photos, bare counter at the outlet. Order A then B, and 3, 5, 10 V, are inferred from the sequence and counts.
- Inlet from counter 141's own log (`temtop_141_24dec.csv`, USB export 18:27): 454,000/L at 18:18:49 falling to 427,000 at 18:26:44, PTFE off. Multiplied by 0.947 to match counter 142 at the outlet: side-by-side at 18:18:32, 142 (left) 432,162/L and 293.7 µg/m³, 141 (right) 456,356 and 304.9 (photo slightly blurred). The 23 Dec ratio, 0.926, would raise every figure by 2%.
- 18:26:25 (B, 5 V) was photographed mid-change; read as about 9,025.

| V | A | B | A x B |
|---|---|---|---|
| 3 | 0.16% | 0.17% | 0.0003% |
| 5 | 2.6% | 2.2% | 0.06% |
| 10 | 9.2% | 8.4% | 0.8% |

Sample 4 fresh: 0.156, 2.04, 8.99%.

- Counter: one particle counted reads as 30/L, averaged over 4 s (the tester). At 200/L, 10 photos at least 4 s apart give about ±12%.

## Fresh stack at 7 V (`stack.csv`)

- 0.053% through (9 outlet photos, mean 200/L, about 60 particles counted, so ±13%). A x B at 5 V predicts 0.058%. Fresh layers multiply, within error.
- Inlet 396,089/L at 18:35:44, taken as counter 141 (x 0.947) because its PM2.5 (258) follows on from 141's log and the outlet counter read 0.0 ten seconds earlier. If it was 142, 0.051%.
- Face velocity match between 7 V stacked and 5 V single is estimated from the fan curve; pressure not reported.

## Burn at 7 V and stack afterwards (`burn.csv`, `stack.csv`, `burn.py`)

- Burn photographed 18:50:43 to 18:57:54 (431 s), outlet mean 60,000/L.
- Stack at 7 V after the burn: 0.51% (6 photos, 19:04, mean 2,329/L, ±5% counting), 9.5x the fresh 0.053%. Inlet from 141's log (USB export 19:05), about 483,000/L x 0.947.
- 141's log read 400,529/L at 18:34:56, which confirms the fresh-stack inlet photo was counter 141.
- Inlet PM2.5 per count was 520-540 µg/m³ per M/L after the burn, against 645-660 before it. With PM2.5/671 as the inlet, the after-burn figure would be 0.61%.
- Dose on the front layer: about 200-260 mg/m² (conversion 520-671), below the 450 planned. Assumes ln(penetration) rose linearly with dose; excludes smoke after the last photo.
- If the stack is A x B and B were still at its fresh 2.2%, A would have to be at 23%. Sample 4 was only at 17.5% (5 V) after 1,471 mg/m². So B appears to have been damaged too, unless air is leaking round the stack. A and B measured alone will settle it.

## A and B alone after the burn (`after.csv`, `after.py`)

Photos 19:10-19:17; first sweep taken as A, second as B. Inlet from 141's log (USB export 19:18) x 0.947. QF kept = ln(P after)/ln(P fresh).

| V | A fresh | A after | A QF kept | B fresh | B after | B QF kept |
|---|---|---|---|---|---|---|
| 3 | 0.16% | 2.6% | 57% | 0.17% | 0.59% | 81% |
| 5 | 2.6% | 11.8% | 59% | 2.2% | 4.4% | 81% |
| 10 | 9.2% | 23% | 62% | 8.5% | 13.7% | 81% |

- A x B at 5 V = 0.52%; stack at 7 V measured 0.51%. Loaded layers still multiply, so no sign of a leak round the stack.
- Dose sample 4 needed for the same QF loss at 5 V: about 670 mg/m² for A, about 240 for B. B took about a third of A's damage-equivalent dose, while A let through only 2.6-11.8% of the 0.3 µm count.
- The tester's model (each layer degrades by the particles reaching it) gives B at most 0.118 x 670 = 80 mg/m², a QF loss of about 6%. Measured loss 19%. Something not in the 0.3 µm count must reach B; particles below 0.3 µm or vapour are untested candidates.
- The outlet-count dose (200-260 mg/m² forced to the measured end point, 410-470 at sample 4's rate) is below A's 670 equivalent: either this smoke did more damage per mg or the dose is underestimated.

- Velocities and mg/m² here assume 4.25 Pa per cm/s. The layer measured about 6.1 (`../2026-12-24-bfe99-resistance/`), which lowers both by about 29%.
