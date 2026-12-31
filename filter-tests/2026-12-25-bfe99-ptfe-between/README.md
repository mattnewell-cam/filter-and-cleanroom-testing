# BFE99 25 gsm, two layers with PTFE between: particles or vapour? Burn 24 Dec 2026, readings 23:57-00:03

Follows `../2026-12-24-bfe99-two-layer/`, where the back layer kept only 81% of its QF, against at most ~6% loss expected from the 0.3 µm count reaching it. Stack: fresh meltblown, PTFE, fresh meltblown. Planned at 12 V for about 9 min (burn due to end 23:48:30); actual voltage, time and PTFE grade not confirmed.

Readings (`after.csv`, `after.py`): counter at the outlet from the tester's photos, inlet from 141's log (USB export 00:03) x 0.947. Front = first sweep, back = second, and 3, 5, 10 V, are inferred from order and counts.

| V | Front after | Back after | Earlier fresh pieces (3) |
|---|---|---|---|
| 3 | 2.1% | 0.14% | 0.16-0.17% |
| 5 | 9.4% | 2.0% | 2.0-2.6% |
| 10 | 21% | 8.6% | 8.5-9.2% |

- QF kept: front about 60-64%, back about 100% (100-107% against individual fresh pieces).
- No fresh sweep of tonight's two pieces was in the photos, so "kept" is against the three earlier fresh pieces.
- Last test, no PTFE: front kept 57-62%, back 81%. The front layer took similar damage this time, so the smoke dose was similar.
- Conclusion: the back layer's damage came from something the PTFE stops, so particles rather than vapour. As the 0.3 µm count was too low to explain it, particles below 0.3 µm are the likely cause; not measured directly.
- No outlet or pressure readings from the burn; the pressure sensor read zero throughout.
