# What property of oily smoke sets electret damage? 25 Dec 2026

`size_model.py`, `check.py`. Damage per particle taken as d^m: 0 count, 1 diameter, 2 area, 3 volume.

## Conclusion

- Best physical case for a wetting oil: volume (mass), because a droplet spreads and the fibre area it disables is volume / film thickness. Inferred, not shown by our data. Oil that stays as beads: closer to area.
- One charge removed per particle: ruled out on numbers. At the two-layer front dose (41% of QF lost) there are roughly 50-5,000 fibre charges per particle (fibre charge 5-50 uC/m2, smoke CMD 0.13-0.25 um). A Boltzmann-charged 0.1-0.3 um particle carries about 1 or fewer.
- Projected area of all the particles is about 0.5-1.3% of the fibre surface at that dose, so unspread droplets cover too little unless each acts well beyond its footprint.
- Spread evenly, the oil would be about 1.4-2.2 nm thick by count, or 13 nm using the counter's PM2.5 (the two disagree, unresolved). Otani 1993's 0.1 um DOS: neutral-particle gain all gone at ~3 nm.
- A film a few nm thick on a ~3 um fibre is too thin to shield as a passive dielectric. So charge probably moves or is cancelled through the oil (ions in it, or oil freeing trapped charge). Inferred, no source measured this.

## Literature

- DEHS degrades cabin-filter electrets, glycerol at 0.7-1.4 g/m2 does nothing, though its permittivity is 42.5 against 5.1. IGF 19145 N attributes it to wetting: DEHS wraps the fibre, glycerol sits on the side. Shimokawa 2023: an oil-repellent finish that keeps smoke as beads gives 2.5x the capacity.
- Against: CFD of 1 um neutral droplets (Soft Matter 2025, 21, 198, 10.1039/d4sm01105h, read in full) finds conductivity and permittivity matter most and wetting negligible. It assumes the droplet does not alter the fibre's own charge, and compares wetting only for water at 65 and 108 degrees. One droplet size, so no size law.
- Walsh & Stenhouse 1998, solid stearic acid, 0.61/1.03/1.40 um: damage per particle about d^1.5 (three points read off a figure, scattered). Solids, not oil.
- No paper found that varies droplet size alone for an oil at fixed mass.
- Incense: MMAD 262 +/- 49 nm (Yang 2007, abstract). With an assumed GSD of 1.6-1.8 that is a count median of about 0.09-0.13 um. Our counter's 0.5/0.3 um ratio (0.32) would need about 0.25 um and GSD 1.8. Not reconciled.

## Our layers can't separate the four

Penetration below 0.3 um is extrapolated, not measured. Layer 2 QF kept, ranges over smoke size and extrapolation:

| Test | Measured | Count | Diameter | Area | Volume |
|---|---|---|---|---|---|
| Five layers, 9 min | 91% | 93-98 | 93-97 | 94-97 | 94-97 |
| Five layers, 27 min | 76% | 63-78 | 64-76 | 65-76 | 67-78 |
| Two layers | 82% | 89-96 | 90-96 | 91-95 | 92-96 |

- Reason: estimated penetration changes little across the sizes that hold most of the smoke, so all four measures fall by a similar fraction per layer.
- Diffusion raises capture of the smallest particles, so it cuts the count reaching layer 2.
- None explains the two-layer test. Unresolved.
- Assumed: 3 um fibre, 25 g/m2 (37 m2 fibre per m2).
