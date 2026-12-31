# Overpressure needed against wind for a time-averaged PF of 1000

Question: how much positive pressure does a sealed room or house need so that wind-driven
infiltration averages at most 0.1% of the filtered supply (PF 1000 from infiltration alone), given
real US wind: gusty, direction-dependent, and only pushing on one side?

No measured dataset answers this (see "Measured data"). This directory derives it from 5 years
(2019–2023) of hourly airport wind and temperature for the airports of the 60 largest US metros
(57% of the US population), with a building-pressure model whose parameters come from the
sources below. `go run .` reproduces everything in `out/`; `fetch_data.sh` downloads the data.

## Calculator

[Cleanroom PF Calculator](https://mattnewell-cam.github.io/cleanroom-pf-calculator/) (repo
[cleanroom-pf-calculator](https://github.com/mattnewell-cam/cleanroom-pf-calculator)) is the model as a tool. To update it: `go run ./cmd/build ../../../cleanroom-pf-calculator` (the argument is the directory), then commit and push that repo. A Metric | Imperial toggle (saved in localStorage `units`) shows fan flow and CADR in CFM and volume in ft³; pressure stays in Pa. Inputs: metro or census region, season, room or whole house, surroundings, which way the
room's outside wall faces (or average / worst), share of the room's leaks in the outside wall, one
measured leakage point, room volume, purifier CADR, deposition rate, and up to four
(overpressure, filter efficiency) options. Output: time-averaged infiltration fraction f, total PF
= (1 + f + (CADR + kV)/Q) / (P_filter + f), and which option wins.

Data: `go run . -export calculator/model.json` (log10 f for 60 metros × 5 seasons × 4
surroundings × leak shares 0.01/0.02/0.05/0.1/0.15/0.2/0.3/0.4/0.5/0.7/0.9/0.95/0.99 × 8 orientations ×
20 overpressures, and the house case), then `go run ./cmd/build` packs it (uint16, base64) into
`calculator/page.html` → `calculator/index.html` (not kept here; the built page and its data are in that repo). The page interpolates log f linearly in
logit(leak share) (f ∝ share near 0 and ∝ 1 − share near 1) and log-log in overpressure, and
averages over metros by population.

Infiltration against leak share φ (at fixed calm overpressure) peaks at a middle share and falls
toward both ends. Exterior inflow starts once (wall − house) > Pm(1−φ)^(−1/n), and its size scales
with φ. House-side inflow (leeward wall pulling the room down) starts once (house − wall) >
Pm·φ^(−1/n), and its size scales with 1−φ. At the extremes the model's f → 0, so the real floor there
is set by effects it leaves out: pressure differences inside the house, Cp varying along the wall,
and gusts faster than the room's ~1 s response. Checked against the Go output for Chicago (room, suburban, φ 0.5): PF-1000
overpressure 5.2 vs 5.16 Pa; infiltration at 5 and 10 Pa within 2%.

Example, Midwest, whole year, 5 Pa with a 99.9% filter (A) vs 10 Pa with 99.7% (B):

| Case | A | B | Better |
|---|---|---|---|
| Room, typical suburb, door taped (φ 0.5), direction unknown | 453 | 325 | A, 1.4× |
| Same, worst direction | 271 | 311 | B, 1.15× |
| Same, no close neighbours | 192 | 290 | B, 1.5× |
| Same, door not taped (φ 0.25) | 255 | 294 | B, 1.15× |
| Whole house, typical suburb | 53 | 159 | B, 3× |

### Fan curves (21 Nov 2026, `fan.go`)

The room mode has three fans. The fan draws outdoor air through the room's outside wall, so it
pushes against w = room − wall pressure.
- **Constant flow:** a vacuum cleaner or any fan far stronger than the room needs.
- **Centrifugal:** straight-line curve P = P0(1 − Q/Q0), P0 = 300 Pa.
- **Axial:** sagging curve P = P0(1 − Q/Q0)², P0 = 40 Pa.

Sizing rule: in calm weather the fan delivers P0/2, and the filter (Δp linear in flow) takes
P0/2 − Pm. The axial fan therefore holds at most ~19 Pa; the export marks grid points ≥ 0.95·P0/2 as
unreachable. At its operating point the flow sensitivity is s = Pm·|dw/du|. For centrifugal,
s = P0/Pm − 1 (59 at 5 Pa). For axial, s ≈ 36.6/Pm − 1 (6.3 at 5 Pa, 1.4 at 15 Pa). Room tables
are built per leak share and overpressure for the curve fans. The constant-flow table reproduces
the earlier model exactly (`go test`). Page data: `calculator/data/<season>-<shelter>.json`,
fetched on demand, layout [station][fan][leak share][orientation][overpressure].

### Adding leaks to the outside wall (21 Nov 2026)

With the fan flow Q fixed, adding outside-wall leakage C_e never helps. Wind starts pushing air in
through the wall once (wall − house) > (Q/C_i)^(1/n), which does not depend on C_e. Above that,
more C_e lets more in. On the leeward side the house-side inflow starts once
(house − wall) > (Q/C_e)^(1/n), which falls as C_e rises. It helps only if the fan holds the calm
overpressure (a pressure-limited fan with spare flow) and the outside-wall share is already above
the peak. Even then, spending the same extra flow on more pressure in the original room is better.
Chicago, suburban, year, direction unknown, 5 Pa start (from `calculator/model.json`):

| Start share | Outside leaks | Same flow: Pm, infiltration change | Hold 5 Pa: flow, infiltration change |
|---|---|---|---|
| 5% | ×2 | 4.6 Pa, ×1.9 | ×1.05, ×1.6 |
| 20% | ×2 | 3.8 Pa, ×1.6 | ×1.2, ×0.77 |
| 50% | ×2 | 2.7 Pa, ×3.6 | ×1.5, ×0.45 |
| 50% | ×4 | 1.2 Pa, ×17 | ×2.5, ×0.40 |
| 80% | ×2 | 2.0 Pa, ×9.5 | ×1.8, ×1.04 |

Same 1.5× flow spent on pressure instead (50% share, 9.3 Pa): infiltration 1.13e-3 → 8.3e-5 (×0.07),
against ×0.45 from doubling the outside leaks.

## Result

`Pm` = overpressure of the room (or house) against outdoors measured in calm weather, with the fan
flow held fixed. Values are the Pm at which time-averaged infiltration falls to 0.1% of supply,
across the 60 metros, population-weighted. "Avg orientation" averages over 8 facade
orientations for a room (4 house rotations for a house); "worst" is the worst orientation at each metro.

| Case | p10 | median | p90 | median, worst orientation |
|---|---|---|---|---|
| **Sealed room, typical suburb**, half its leakage on the exterior wall (`room_sub`) | 3.4 | **4.6** | 6.4 | 6.5 |
| Room, only ¼ of leakage exterior (`room_sub_phi25`) | 5.1 | 6.8 | 9.9 | 10.1 |
| Room, ¾ of leakage exterior (`room_sub_phi75`) | 2.7 | 3.5 | 5.1 | 4.1 |
| Room, suburban terrain but no close neighbours (`room_subiso`) | 5.2 | 6.9 | 9.8 | 9.9 |
| Room, rural open country (`room_exposed`) | 10.2 | 13.4 | 19.1 | 19.2 |
| Room, neighbours at full house height (`room_sheltered`) | 2.5 | 3.4 | 4.7 | 4.6 |
| Room, gust rms ×2 / ×0.5 (`room_sub_rms2x`, `_rmshalf`) | 5.2 / 2.7 | 6.9 / 3.8 | 9.7 / 5.3 | |
| Room, ground / upper floor of a 2-storey house | | 4.7 / 4.5 | | |
| **Whole house, typical suburb** (`house_sub`) | 9.8 | **12.8** | 18.4 | |
| Whole house, no close neighbours (`house_subiso`) | 15.1 | 19.9 | 28.4 | |
| Whole house, rural (`house_exposed`) | 29.2 | 38.4 | 54.3 | |
| Whole house, neighbours at full height (`house_sheltered`) | 6.9 | 9.1 | 12.8 | |

All values in Pa. Windiest metros for `room_sub`: San Francisco 7.7, Albuquerque 7.5, Oklahoma City 7.3,
Omaha 6.9, New York 6.4. Calmest: San Diego 2.2, Tampa 2.7. Full per-metro, per-orientation
tables are in `out/<scenario>.csv` (PF at each Pm, and Pm for PF 100 and PF 1000).

Season (`out/season_*`): the windiest season (spring, or winter) raises the room median to
5.3 Pa and the house median to 15 Pa; summer drops them to 3.2 and 9.2 Pa.

Population-weighted PF (inverse of population-weighted mean infiltration fraction) against Pm:

| Pm (Pa) | 2 | 3 | 5 | 10 | 15 | 25 |
|---|---|---|---|---|---|---|
| room_sub | 76 | 204 | 890 | 12,800 | 100,000 | 2.4M |
| room_subiso | 33 | 76 | 262 | 2,240 | 11,900 | 166,000 |
| house_sub | 11 | 23 | 65 | 332 | 1,060 | 6,740 |
| house_subiso | 7 | 13 | 30 | 119 | 312 | 1,350 |
| house_exposed | 3 | 5 | 10 | 31 | 67 | 208 |

PF here counts infiltration only. Recirculating filtration and deposition inside the room
multiply it by (Q_supply + CADR + k_dep·V)/Q_supply.

## Why these are far below ½ρv² of the airport wind

The simple estimate (≈25 Pa for a 14 mph wind) is the stagnation pressure of the 10 m airport wind.
Three things cut it:

1. **Wind at the house is slower.** ASHRAE's boundary-layer formula takes a 10 m airport wind to
   0.64× at 6 m in suburban terrain (0.41× the dynamic pressure).
2. **The wall sees a fraction of the dynamic pressure, relative to the house interior.**
   With TN44 coefficients, windward wall minus house interior is 0.90 q (exposed),
   0.56 q (neighbours at half height), 0.38 q (neighbours at full height).
3. **A room with a fixed-flow fan rises with its outside wall.** If a fraction φ of the room's
   leakage is on the exterior wall and the rest goes to the house, inflow through the wall starts
   only when (wall − house) exceeds Pm·(1−φ)^(−1/n). For φ = 0.5, n = 0.65 that is **2.9 Pm**. A room
   whose leakage is all on one wall (φ → 1) follows that wall and wind has no first-order effect;
   an interior room with no outside wall (φ → 0) sees only the house's internal pressure swings.
   A whole house gets much less of this benefit (each wall is ~15% of the leakage, factor 1.3),
   which is why houses need ~3× the room overpressure.

So in a typical suburb, a 14 mph (6.3 m/s) airport wind gives q ≈ 9.6 Pa at the house and a
windward wall–interior difference of ≈ 5.4 Pa; a φ = 0.5 room at 3 Pa doesn't let any in until
that difference exceeds 8.7 Pa. Inflow comes from the gusty tail of the windier hours.

## Model

Per hourly record (2-minute mean wind at 10 m, direction, temperature; binned 0.5 m/s × 10° × 5 K):

- Wind at building height H = 6 m: `U_H = U_met (270/10)^0.14 (H/δ)^a`, a/δ = 0.22/370 m suburban,
  0.14/270 m open ([ASHRAE Fundamentals 2017 ch.24](https://handbook.ashrae.org/Handbooks/F17/SI/f17_ch24/f17_ch24_si.aspx), Eq. 4, Table 1).
  q = ½ρU_H². ASOS reports a 2-minute mean at the observation time, which is an unbiased sample of
  the hourly mean ([ASOS guide](https://www.weather.gov/media/asos/aum-toc.pdf) pp. 14–16;
  [Masters et al. 2010](https://www.itl.nist.gov/div898/winds/masters/masters_et_al_papersbams2942.1.pdf)).
- House: square plan, leakage 60% walls (split evenly over 4 walls, half low, half high), 25%
  ceiling/attic, 15% floor. ASHRAE ch.16's split is walls 35%, ceiling 18%, windows/doors 15%,
  ducts 18%, fireplace 12%, vents 5%.
- Mean wall Cp at 0/45/90/135/180°: AIVC TN44 Tables 3.5, low-rise 1:1, referenced to wind at
  building height ([TN44](https://aivc.org/sites/default/files/members_area/medias/pdf/Technotes/TN44%20NUMERICAL%20DATA%20FOR%20AIR%20INFILTRATION.PDF), pp. 82–87):
  exposed 0.7/0.35/−0.5/−0.4/−0.2; semi-sheltered (`suburban`) 0.4/0.1/−0.3/−0.35/−0.2;
  sheltered 0.2/0.05/−0.25/−0.3/−0.25. Roof/attic −0.6/−0.6/−0.5/−0.4 (assumed). Floor: no wind load.
  Linear interpolation in angle.
- Gusts: each wall (and the roof) gets an independent Gaussian fluctuation with rms Cp′ × q.
  Windward rms 0.5 and leeward 0.2 in suburban terrain at I_u ≈ 0.28, windward 0.25 at I_u 0.11
  ([An & Jung 2023](https://par.nsf.gov/servlets/purl/10492024), TTU model, mean eave-height q;
  values read off figures, ±0.03). Used: `subiso` 0.5/0.45/0.35/0.25/0.2; `exposed`
  0.4/0.35/0.3/0.25/0.2; `suburban` 0.35/0.3/0.25/0.2/0.2; `sheltered` 0.25/0.2/0.2/0.2/0.2.
  **The reductions for the sheltered classes are assumed, not sourced** (no open source found for
  rms Cp′ on houses within arrays); the ×2 and ×0.5 runs bracket this. Suburban turbulence intensity
  at house height is ≈ 0.3 ([ASCE 7-02](https://law.resource.org/pub/us/cfr/ibr/003/asce.7.2002.pdf) Table 6-2).
- Flow through every leak Q = C·Δp^n, n = 0.65 (US houses 0.646 ± 0.057,
  [Chan et al. 2013](https://eta-publications.lbl.gov/sites/default/files/chan_analysis_of_air_leakage.pdf)).
  Quasi-steady: slits follow the steady curve at 0.5–2.5 Hz
  ([Sharples & Thompson 1996](https://www.aivc.org/sites/default/files/members_area/medias/pdf/Conf/1996/Sharples.pdf)),
  and ~92–97% of wind-speed variance is below 1 Hz (EN 1991-1-4 spectrum, agent calc).
- Stack: indoor 21 °C (24 °C cap with AC), gradient ρgΔT/T_in. Room exterior leaks at ±1 m from
  the room's mid-height. Stack changes the room result by <0.3 Pa.
- **Room mode:** unpressurised house solved for its internal pressure p_h; room on one wall with
  fraction φ of its leakage on that wall and the rest to the house; fixed supply
  Q = C_room·Pm^n. The (wall − house) difference is Gaussian, with sd from secant slopes (±2σ) of
  p_h against each wall's fluctuation; room balance solved exactly for each value (lookup table).
  House air counted as outdoor concentration (r_h = 1, conservative). Checked against a full
  Monte Carlo solve (`go run . -check`): within ~30% in every case that matters.
- **House mode:** fixed supply Q = C_house·Pm^n; house pressure solved on mean pressures,
  fluctuations linearised. Within ~20% of Monte Carlo where infiltration is above 1e-3.
- Room leakage split: one Sacramento house's bedrooms had exterior leakage 27–42 L/s at 50 Pa,
  and with the door shut the door path was 2–6× the exterior leakage
  ([Rudd et al. 2009](https://buildingscience.com/sites/default/files/migrate/pdf/CP-0909_ASHRAE_Calibrated_Multizone_Airflow.pdf),
  agent calc). So φ ≈ 0.15–0.35 with an unsealed door; φ = 0.5 assumes the door is taped.

## Measured data

No source has measured PF 1000 in a pressurised building under real wind, or ingress into a
pressurised house or room with an outdoor tracer and measured wind. What exists:

- [Heitbrink et al. 2000](https://stacks.cdc.gov/view/cdc/220426) (NIOSH): box at 27.5 Pa,
  three 1.6 cm holes facing a 15–35 km/h tunnel wind. Penetration ≤ 0.003 (filters included) until
  >20 km/h (q = 18.5 Pa, 0.7 Pm), then rising linearly to ≈0.05 at 35 km/h (q ≈ 57 Pa). Onset came below
  the predicted q = Pm because wind speed varied 10–20%. The box's other leaks are not described,
  so this can't calibrate φ, but it is consistent with this model for windward Cp ≈ 1.0 and the
  remaining leaks at Cp ≈ −0.5. Basis of NIOSH's "cab pressure must exceed wind velocity pressure".
- [Organiscak & Cecala, NIOSH RI 9677 (2008)](https://stacks.cdc.gov/view/cdc/5298): test cab at
  7–92 Pa against a 10 mph wind; wind "had the least impact", limited by filter penetration 0.007.
- [Sullivan et al. 2017, BNL](https://www.osti.gov/biblio/1362296): nuclear control room at
  62–75 Pa had unfiltered in-leakage 0.5–0.8% of supply (PF 120–200) measured with background PFT tracer;
  the [NRC](https://www.nrc.gov/docs/ML0316/ML031620248.pdf) attributes such in-leakage to ducts
  under suction crossing the envelope, not to wind. Leaks on the suction side of the fan bypass any
  overpressure.
- [Turk et al. (LBL)](https://escholarship.org/uc/item/3qv1q7jw): basements at 1.5–3 Pa beyond the
  stack effect cut radon entry but not to zero, attributed to transient ΔT and wind.
- [Cristy & Chester, ORNL-5519 (1981)](https://info.ornl.gov/sites/publications/Files/Pub57053.pdf):
  vacuum-cleaner-pressurised room, 4 h PF 74 against 57 for the same room sealed but unpressurised, wind ≈1.4 m/s.
- Design rules are just ½ρv²: [UFC 4-024-01](https://www.wbdg.org/FFC/DOD/UFC/ufc_4_024_01_2008.pdf)
  75 Pa for 25 mph; [NIOSH IC 9531](https://stacks.cdc.gov/view/cdc/55656) 12/25/62/125 Pa for
  10/14/23/32 mph.

## Not modelled

- Fan curve and intake position. A fan whose flow drops when room pressure rises does worse; a
  window-mounted intake on the same wall as the room's leaks does better (wind raises intake pressure).
- Fluctuations faster than the room can follow (room pressure time constant ≈ 0.4–1 s), which
  cross the leaks even when φ → 1; ≲8% of variance.
- Spatial Cp variation along one wall, corner rooms (two exterior walls), door openings, airlocks.
- Airport exposure: coastal airports (LGA, BOS, SFO) are windier than inland suburbs, so those
  metros are probably overstated.
- Non-Gaussian tails (windward positive skew; side-wall suction peaks). Partly covered by the rms ×2 run.
