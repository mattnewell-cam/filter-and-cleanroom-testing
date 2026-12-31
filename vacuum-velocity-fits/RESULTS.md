# Vacuum bag and filter velocity fits

Source: bench tests of vacuum bags and filters, read from the test sheet on 19 September 2026. Default response: 0.3 µm count-channel log10(PF). Row numbers below are rows of that sheet.

## Result

A rough typical exponent is **n ≈ 0.3–0.4** in **log10(PF) = A v^(-n)**. This is one power-law term in log-PF, equivalently PF = 10^(A v^(-n)); no offset, impaction term or fixed diffusion exponent. Individual filters differ substantially.

## Flow reconstruction

The requested earlier calibration is p [Pa] = 0.765 V² − 0.000383 Q², Q in L/min (from the 12 September analysis, pressure RMSE ≈ 27 Pa). No vacuum-test pressures are recorded. For each unchanged setup, assume p = R Q and estimate R ≥ 0 from its independent 100 L bag-fill timings, minimizing squared relative-log flow errors. Then Q = 2(0.765)V² / (R + sqrt(R² + 4(0.000383)(0.765)V²)). Keep timed Q = 6000/t wherever present. Convert to velocity using v [cm/s] = Q×1000/(60×exposed area [cm²]).

Missing flows are therefore model estimates conditional on linear system resistance, not direct p–V inversions. The velocity exponent is fitted by unweighted least squares in log10(PF), leaving n free. The per-setup Q = k V^m fits are a separate sensitivity check based only on that setup’s timings.

## Pressure correction

The initial sheet fill incorrectly used the pointwise fan equation for pressures at measured flows, even though missing flows had been inferred under p = R Q. Corrected: every fixed-area setup uses its existing fitted R consistently, p = R Q = k v, with k = 0.06 × area × R per layer (divide by the recorded number of layers). Measured timings remain the flow source. This enforces the assumed linearity; it does not independently validate the absolute resistance. The expanding Arome whole bags are excluded from this correction.

For LGLR, k = 5.109 Pa/(cm/s), giving pressures 12.1, 20.0, 36.3, 45.3 and 58.0 Pa at 5, 7, 10, 13 and 16 V. The old 7-to-10 V calculation raised the voltage term from 37.5 to 76.5 Pa but raised the subtracted flow term from 16.4 to 53.9 Pa, nearly cancelling the increase. The original calibration covered Q/V = 3.16–26.09 L/min/V; LGLR is at 29.56 at 7 V and 37.5 at 10 V. Thus its normalized operating points extrapolate the assumed curve even though absolute Q is not large. At 10 V the subtracted term is 70% of the voltage term.

The old pooled fit had about 27 Pa pressure RMSE and systematic setup disagreement. Holding its voltage coefficient at 0.765 but refitting both R and the Q² coefficient to the three LGLR timed points gives b = 0.000169 and k = 7.46 Pa/(cm/s). This sensitivity shows that 5.1–5.5 is not a measured resistance and the imported curve is not uniquely supported by these timings. The sheet correction preserves the existing full-series fitted resistance instead of claiming a newly validated motor model. Velocities and log-PF fits are unchanged.

## Fits

A uses velocity in cm/s. All setups now have recorded areas. N counts finite 0.3 µm PF observations used.

| Setup | Rows | N | x units | A | n, 0.3 µm | RMSE, log10 PF | n with empirical Q(V) | n, 0.5 µm |
|---|---|---:|---|---:|---:|---:|---:|---:|
| HepaFlo | 4, 5, 6, 7 | 4 | cm/s | 3.771 | 0.339 | 0.045 | 0.374 | 0.355 |
| Miele | 10, 11, 12 | 3 | cm/s | 14.4 | 0.481 | 0.072 | 0.537 | 0.377 |
| Arome disc | 15, 16, 17, 18 | 4 | cm/s | 2.044 | 0.307 | 0.032 | 0.348 | 0.262 |
| Arome whole bag | 20, 21, 22 | 3 | cm/s | 2.041 | 0.254 | 0.051 | 0.254 | 0.305 |
| Arome two bags | 25, 26, 27 | 3 | cm/s | 3.354 | 0.261 | 0.199 | 0.261 | 0.216 |
| Kenmore | 30, 31, 32, 33 | 4 | cm/s | 2.989 | 0.350 | 0.107 | 0.407 | 0.306 |
| SEBO | 35, 36, 37 | 3 | cm/s | 4.051 | 0.164 | 0.139 | 0.164 | 0.008 |
| Vacmaster dry | 39, 40, 42 | 3 | cm/s | 0.1576 | 0.081 | 0.003 | 0.062 | -0.029 |
| Vacmaster wet/dry | 44, 45, 46, 47, 48 | 5 | cm/s | 3.973 | 0.149 | 0.110 | 0.109 | 0.102 |
| LGLR reverse | 50, 51, 52, 53, 54 | 5 | cm/s | 5.331 | 0.618 | 0.097 | 0.559 | 0.408 |

Updated with the added Kenmore voltages (rows 32–33: 7 and 5.5 V), Vacmaster wet/dry area (3526.4 cm²), LGLR area (880 cm²), and corrected SEBO area (568 cm² for all three points). Kenmore now uses all four points: n = 0.350, down from the previous two-point estimate 0.670. Its inferred velocities are 5.57 and 3.46 cm/s for the added voltage points. The added cartridge areas convert flow to media velocity without changing the cartridge exponents.

SEBO now includes all three observations (rows 35–37), with timed velocities 7.655, 7.655 and 3.386 cm/s. Its two observations at 16 V differ by 0.341 log10(PF) at 0.3 µm and have different external aerosol counts. The fit includes both without silently rejecting either; fitting only the matching-external-count rows 36–37 gives n = 0.238. Only two distinct velocities are available. Miele zero downstream readings (including rows 9 and 13) are censored/undefined PF, not finite observations; row 13 still supplies an independent flow anchor. LGLR is explicitly the reverse-orientation series and is grouped by its contiguous rows 50–54. The two-bag Arome amplitude is for both layers combined.

The whole-bag Arome flows exceed the old model’s nonnegative-pressure range at some voltages; no flow inference is needed there because every used PF observation has a timed flow. Those measured flows are retained.

## Newly recorded motor data do not transfer cleanly

The current Motor characterisation tab is different evidence from the earlier pooled fit. Fitting p = a V² − b Q² to its timed/closed-end observations gives a = 0.4284 and b = 0.0006275 (pressure RMSE 3.96 Pa), predicting only 183 L/min at zero pressure and 7 V. Several vacuum runs independently time 240–400 L/min at 7 V. This quadratic model cannot describe all these setups; it was not used to overwrite those measurements or silently fill the high-flow cases. Extrapolating this curve beyond its measured flows is unsupported.

The motor tab also calculates restricted/closed pressures against the open-end 20.71 cm zero despite separately recorded 20.85 cm zeros. Recomputing each group against its own zero changes pressures by 1.284 Pa and does not resolve the flow inconsistency. Source sheet unchanged.

## Missing-flow estimates from the earlier calibration

| Setup | Sheet row | V | Inferred Q, L/min | Inferred v, cm/s |
|---|---:|---:|---:|---:|
| HepaFlo | 6 | 7 | 35.9 | 5.29 |
| HepaFlo | 7 | 5.5 | 22.3 | 3.28 |
| Miele | 11 | 20 | 291.0 | 42.88 |
| Miele | 12 | 13 | 130.6 | 19.24 |
| Arome disc | 17 | 7 | 30.7 | 4.52 |
| Arome disc | 18 | 5.5 | 19.0 | 2.80 |
| Kenmore | 32 | 7 | 37.8 | 5.57 |
| Kenmore | 33 | 5.5 | 23.4 | 3.46 |
| Vacmaster dry | 39 | 13 | 543.0 | 2.57 |
| Vacmaster wet/dry | 46 | 16 | 653.8 | 3.09 |
| Vacmaster wet/dry | 47 | 20 | 832.0 | 3.93 |
| Vacmaster wet/dry | 48 | 23 | 965.8 | 4.56 |
| LGLR reverse | 53 | 13 | 468.2 | 8.87 |
| LGLR reverse | 54 | 16 | 599.8 | 11.36 |
