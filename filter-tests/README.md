# Filter media tests: how to run one and work it out

Everything measured on candidate filter media since 23 Dec 2026, one folder per test, each with its data, scripts and a
`README.md` of results and doubts. `SAMPLES.md` lists the media. `build_sheet.py` puts all of it in one Excel workbook, where
through, PF, logs, QF, QF kept and speed are live formulas.

**Aim:** compare electret meltblown and ePTFE as the filter for a powered respirator (PAPR). It must hold 3 logs at 200 L/min and at
most 80 Pa after 1,000 h of outdoor air. Everything is at 0.3 µm unless it says otherwise.

## What you need

- Two Temtop Airing 2000 particle counters, a fan with a variable supply, a holder (74 mm, 43 cm²; or 60 mm, 28.3 cm²),
  incense for smoke, a bin bag for flow.
- Pressure across the filter: Sensirion SDP810 on an Arduino Uno. Board code, live page and logger are in
  `../pressure-logger/` (`uv run pressure.py`, then http://127.0.0.1:8810).
- [uv](https://docs.astral.sh/uv/) for the scripts. `calc.py` needs nothing else. The tests' own scripts are run from inside
  their folder:

```
uv run --no-project python calc.py check
cd 2026-12-27-sample8-long-run
uv run --no-project --with numpy --with scipy --with matplotlib --with pandas python after_2.py
```

## A sweep: how much gets through one piece

1. Smoke in the room, mixed and settled, about 200,000-600,000/L at the inlet.
2. One piece in the holder. Set the pressure, normally **100 Pa** (50, 100 and 200 have been used). Fan voltage alone does not
   fix the flow: one fan gave 13.7 Pa cold and 19.0 warm at 5 V.
3. Read the inlet, then the outlet for about 2 minutes (10 or more readings, one every 8 s or so), then the inlet again.
4. Do an unloaded control piece the same night. Sweeps on different nights have differed by 5% in QF.

`python calc.py sweep --inlet ... --outlet ... --pa 100` does the following:

| Step | Formula |
|---|---|
| Match the two counters | inlet reading x 0.947 (counter 141 to 142; check yours side by side in the same smoke). 1 if one counter did both |
| Correct for undercounting | real = shown / (1 - 4.30e-7 x shown), on inlet and outlet, after matching (`2026-12-26-undercount`) |
| Through | mean real outlet / mean real inlet |
| PF, logs | 1 / through, log10(PF) |
| QF, kPa⁻¹ | -ln(through) / pressure in Pa x 1000. Always quote the pressure or speed with it |
| QF kept | logs now / logs fresh, same piece, same pressure. If the pressures differ slightly, x (pressure now / pressure fresh)^0.245 |

- One particle shows as 30/L for about 4 s. So the number counted is about the sum of the outlet readings / 30, and the
  counting error is 1 / √ of that. A mean of 300/L over 12 readings is 120 particles, ±9%.
- A run of zeros: the counter samples about 0.5 L/min, so 2 min of zeros is no particles in 1 L (under 3 at 95%).
- **Take the inlet from the 0.3 µm count, never from PM2.5.** PM2.5 per count varies from about 430 to 770 µg/m³ per million/L
  between smokes.
- Above about 1.1 million/L shown, or once the 1 µm count passes 12% of the 0.3 µm count, don't use the inlet. Past about
  1.9 million the reading falls as smoke rises.
- The counter's own log is a 4 s snapshot each minute, about 1/15 of the air it samples.

## Air speed

The speed through one layer comes from its pressure: `python calc.py speed --medium teda --pa 100`.

- **TEDA P3:** pressure = 2.68 x speed^1.24 (Pa, cm/s), seven bag fills, 29-397 Pa.
- **BFE99:** 6.1 Pa per cm/s. **Not settled:** four fills gave 6.0, 6.2, 7.8 and about 10.
- In a stack, divide the pressure by the number of layers first.
- Runs with no pressure recorded (BFE99 at 3, 5, 10 V; TEDA at 6 V) take it from the old fan's warm sweep of 24 Dec
  (`2026-12-24-baffle-pressure/steps.csv`, "baffle off"): 5.4 Pa at 3 V, 17.6 at 5 V, 25.9 at 6 V, 69 at 10 V. Not measured
  in the runs; bag fills to check it are planned.

**Measuring a new medium:** time a bag filling with the pressure logged. Resistance (Pa per cm/s) = holder area x ∫pressure dt /
bag volume. Bag volume in litres = (W²L/π - 0.112W³)/1000, flat size in cm between the seams, W the shorter side; the usual bag
is 47 x 49.7 cm, 23.3 L. `calc.py bag` does this without taking off the bag's leak. `2026-12-26-sample8-resistance/fills.py`
takes the leak off (1-7% there).

## Dose

Always mg of PM2.5 per m² reaching the front layer.

- **Room air:** PM2.5 (µg/m³) x speed (cm/s) x 0.036 x hours. `calc.py room`.
- **Incense or salt at the fan inlet:** the inlet is far too thick to count, so work back from the outlet. Dose = ∫real outlet
  count dt / mean through x speed x PM2.5 per count. Mean through is (after - before) / ln(after / before), from the sweeps
  either side. `calc.py burst`. PM2.5 per million/L of real count was 609 for the TEDA incense and 814 for salt; measure it for each
  smoke from settled minutes below 500,000/L.
- **Room smoke taken in while sweeping counts too.** Add it.
- **Two layers loaded together:** `2026-12-26-sample8-speed/after.py` and `after2b.py`.
- **In PAPR hours:** dose / (PM2.5 x speed x 0.036). 708 mg/m² is 1,970 h at 1 cm/s in air at 10 µg/m³.
- In outdoor air the counter's PM2.5 read about twice the city's official monitors (28-30 Dec), so true doses there may be
  half.

## Reading the results

- Compare QF kept, or logs, not percentages through. The same loss of charge moves the percentage far more at high speed.
- Logs fall with pressure as pressure^-0.24 for TEDA and pressure^-0.31 for BFE99 (18 Pa up). The exponent shrinks as charge is
  lost and is about 0 after isopropyl alcohol. `2026-12-28-logpf-vs-speed`.
- Pieces cut from one sheet differ: TEDA by about 7% in QF, so compare a piece with itself.
- A layer behind loses more than the 0.3 µm count reaching it explains, because of particles under 0.3 µm, which the counter
  doesn't see.
- Isopropyl alcohol removes the charge, so it shows what the fibres alone do.

## Adding a test

1. New folder `YYYY-MM-DD-name/` with the readings as a CSV, any counter or pressure log, a script, and a short `README.md`
   saying what was assumed.
2. Add it to `build_sheet.py`, which rebuilds the whole workbook:
   `uv run --no-project --with openpyxl --with numpy --with scipy --with matplotlib python build_sheet.py out.xlsx check`.
   `check` compares it with `2026-12-28-logpf-vs-speed/sweeps.csv`.
3. Charts: same marker for the same material (BFE99 square, TEDA circle), colour for the test.

## Not settled

- The old fan's pressure in the 3-12 V runs, and BFE99's resistance.
- PTFE: no particles got through in about 2 min at 15 V, at least 6 logs with the inlet estimated, not measured.
- C in `2026-12-27-sample8-slow` read better after smoke than fresh.
- Nothing measured below 6 cm/s for TEDA. The PAPR runs at about 1-2.
- P100 pads with incense, paper towel with the speed measured: still to do.
