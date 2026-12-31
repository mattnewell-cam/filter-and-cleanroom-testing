# How much pressure central AC can give a sealed room (28 Dec 2026)

Question: with every other vent sealed, what pressure can most US homes get at the
cleanroom's vent? One house tested gave about 40 Pa, against an expected couple of hundred. This is a model to compare house tests with.

## Result
Pa at the open vent, other vents taped, about 22 cfm through it (a taped test bedroom at 10 Pa). Homes with a ducted system they control.

| Blower setting | p10 | p25 | median | p75 | p90 |
|---|---|---|---|---|---|
| Fan-only ("on") | 28 | 55 | 118 | 196 | 259 |
| Cooling speed | 56 | 102 | 173 | 243 | 304 |
| Fan-only, vents closed but not taped | 18 | 33 | 63 | 107 | 152 |
| Cooling speed, vents closed but not taped | 37 | 63 | 102 | 150 | 199 |

- `predictions.csv`: median and 10-90% range by year built, motor type and setting. This is the table to hold test results against.
- Filter area relative to a 200 Pa supply (area ~ p^-0.7, 10 Pa kept for the room): fan-only 1.5x at the median, 2.7x at p25, 5.2x at p10;
  cooling speed 1.1x, 1.7x, 2.7x.
- What sets it: supply duct leakage first, then whether fan-only uses a weak tap. Constant-torque motors on fan-only have a median of 64 Pa
  (Trane S8X1 tap 1: 38; Goodman F01: 84; Carrier: 137). PSC gives 150-161 on either setting.
- Leakage is the largest uncertainty: x0.7 gives medians of 163 / 216 Pa, x1.5 gives 74 / 119 (fan-only / cooling). `checks.py` has the rest.

## Against the test house
**Conditions: about 40 Pa on cooling, every vent they could see taped.** Whether the filter was on the vent is not recorded.
Cooling rules out the weak fan-only tap as the cause. `test_house.py`, for a 1,000-2,000 ft2 home built before 2000 on cooling:

| Vents missed (left open) | Median Pa | Chance of 45 Pa or less | Same, with 150 cfm escaping at the filter |
|---|---|---|---|
| 0 | 158 | 7% | 37% |
| 1 | 107 | 13% | 59% |
| 2 | 74 | 24% | 81% |
| 3 | 53 | 40% | 94% |
| 4 | 40 | 58% | 99% |

- With no vents missed and a tight filter, the simulated homes that read 30-50 Pa have a median supply leakage of 533 CFM25, against 203 for all such homes.
- The building is divided into two units. If one system feeds both, open vents in the other unit would explain the reading. Not checked.
- Effect on the national figures if that house's reading is all duct leakage: leakage x1.24, medians 96 (fan-only) and 144 Pa (cooling), p25 45 / 83, p10 22 / 45.
  With 150 cfm escaping at the filter: 115 / 166, almost no change. This assumes the stock's median leakage was known to a log-sd of 0.35 (my judgement).
  The Result table and `predictions.csv` are without this update.

## Method
`network.py`, `blowers.py`, `us_homes.py`. Each simulated home is drawn from RECS 2020 (house type x year built x blower age x area), given a motor type by
blower age, a size by floor area, a real blower table (96 units), an upstream loss (return + filter + coil, median 162 Pa at normal flow, 101 homes) and a
supply duct leakage. The solver finds the pressure where blower output equals leakage plus the room's flow.

Check: `validate_lbnl54005.py` fits the blower on the no-leak runs of a Berkeley lab rig with ten closed registers and predicts the leaky runs:
194 Pa against 185 measured, 124 against 157, 101 against 114. It ran 11-21% low in the two cases with leaks at the vents.
**No published test tapes all vents but one, so the national figures are untested.**

## Assumed, not sourced
- Constant-torque units split equally between Carrier, Goodman and Trane tables. No low-flow test of a production constant-torque motor was found.
- A quarter of constant-airflow motors cut back at about 200 Pa (Lennox documents this, no share known).
- Half of PSC systems use a lower tap for fan-only. Taped vents leak 1 CFM25 each. Leakage exponent 0.6 holds above 50 Pa.
- Motor shares by age are modelled, and leakage by year built is partly judgement (`sources/stock.md` sec 1, `sources/ducts.md` sec 4).

## Not modelled
- Duct leaks to the attic or crawlspace pull the rest of the house below outdoor pressure, which comes off the room's margin over outdoors.
- Cooling speed with the compressor running at this airflow would ice the coil. Cooling-speed figures need the blower on that speed with the outdoor unit off.
- Homes without ducted systems (22.5M of 123.5M).

`sources/`: `blowers.md`, `ducts.md`, `stock.md` and their CSVs, with page references.
