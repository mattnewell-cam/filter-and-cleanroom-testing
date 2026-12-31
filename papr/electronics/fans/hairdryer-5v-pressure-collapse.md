# Hair dryer motor: 450 Pa on mains vs 1.3 Pa on 5V

**Status: unresolved.** Neither the supply-limit story nor a proper motor model closes
the gap. Needs measurement, not more theory.

## Observation

| Supply | Δp |
|---|---|
| Mains (as-built dryer) | ~450 Pa |
| 5V 2A USB plug | 1.3 Pa |

Ratio 346×.

## What the affinity laws say

Δp ∝ ω², shaft power ∝ ω³, so Δp ∝ P_shaft^(2/3).

346× pressure → 18.6× speed → **6400× shaft power**.

That cannot come from a ~1–4× difference in electrical input. So the question is where
the input power went, not how the fan behaved.

## Motor power on mains — earlier guess of ~40W is probably too high

Hair dryer fans are brushed PMDC, driven off a tap on the heater element with a diode
for rectification. Typical frames are RS-365 / RS-385 class. Published no-load figures:
RS-365 is 140 mA @ 12V / 12,800 rpm, 200 mA @ 24V / 25,800 rpm; RS-385 is 140 mA @ 12V /
9,100 rpm.

Modelling an RS-365 at 12V loaded to ~10,000 rpm gives ~0.9 A, ~7 W shaft, ~10 W
electrical. Could be a larger frame; call it **10–30 W electrical on mains**, not 40.

This makes the observation worse, not better: mains input and 5V×2A input are then
roughly the *same wattage*, and yet 346× the pressure. Whatever is happening is not a
power-budget difference.

## The supply-current story was wrong

Original suspicion was that the 5V/2A plug current-limits or folds back. Working the
PMDC equations at 5V with a ω² fan load (R≈3.3Ω, k≈0.008 V·s/rad, 0.7V brush drop):

- Predicted running speed ~4,000 rpm
- Predicted running current **~0.28 A**
- Predicted input ~1.4 W

Nowhere near 2 A. Once spinning, the motor never asks for the plug's limit, so the plug
is not the constraint. Standstill is the only place it bites: inrush is (5 − 0.7)/3.3 ≈
1.3 A, still under 2 A for this frame, so it should have started.

## But the motor model doesn't fit either

That same model predicts ~4,000 rpm → Δp = 450/(2.5²) ≈ **70 Pa** at 5V.

Measured: 1.3 Pa. **The model over-predicts by ~50×.** Assuming a 24V motor instead of
12V narrows it to maybe 10×, not 50×.

So voltage mismatch alone — brush drop eating a fifth of a 5V supply, I²R, constant
friction torque taking a fixed bite out of a smaller torque budget — is real and is
directionally right, but it does not account for the size of what was seen.

## Candidate explanations for the residual ~50×

1. **The motor barely turned.** Stiction, cogging, or it was spinning at a few hundred
   rpm rather than thousands. Not recorded at the time.
2. **The two readings aren't the same quantity.** 450 Pa needs to be a dead-head static
   reading in the same geometry as the 1.3 Pa. If one was velocity/total pressure at the
   nozzle it's not comparable. (Note ½ρv² at ~25 m/s nozzle exit ≈ 375 Pa — suspiciously
   near 450.)
3. **1.3 Pa is at the manometer noise floor.** Low confidence in the number itself.
4. **Off-design fan behaviour.** At ~1/3 to 1/6 design speed the blade Reynolds number
   drops and incidence goes wrong, so the affinity laws over-predict. Real, but this is
   worth a factor of a few at most, not 50.
5. **Motor parameters wrong.** Frame, voltage rating, and winding resistance are all
   assumed, not measured.

## Next measurements

- USB power meter inline on the 5V run: actual volts and amps at the motor.
- Tachometer or audio-spectrum RPM on both runs. This is the single number that settles it.
- Winding resistance across the motor terminals, unplugged, rotating the shaft to
  average commutator position.
- Re-take both pressure readings in identical dead-head geometry with the same manometer.

## Voltage: what these motors actually tolerate

Brushed PMDC motors have no fixed operating voltage. Speed is set by voltage — feed it
more, it spins faster, roughly linearly — and the "rated" figure is just the nominal
design point.

The tolerated range is wide. Real Mabuchi datasheets: RS-385SH is 12V nominal, 6-24V
operating range; RS-385PA is 12V nominal, 12-32V. So roughly 0.5x to 2x nominal, and
running a 12V-nominal motor at 24V is inside spec.

The "DC 12V-24V 17V 18V" strings on Amazon listings are keyword soup covering several
variants in one page. Not datasheets. Don't read structure into them.

## What voltage hair dryers actually use

No standard. The motor sits on a tap partway along the heater element, and where that
tap goes is a per-model design choice. Reported values scatter across roughly 12-40V:
one teardown measures 12-17 VDC at ~20,000 rpm, a hair dryer patent gives ~28-38V as
typical, and forum reports include units needing ~40V and others ~15V for the same speed.

**So don't try to sort it into a bin. Just run it at 20V.** That fails safely both ways:
a 12V-nominal motor is spec'd to at least 24V, and a 30V-nominal motor simply runs at
~65% speed (~40% of the pressure). Meter the current, feel the can after a minute.

If you do want the number: pull the motor and ramp a bench supply until it sounds like
it did on mains. Failing that, winding resistance across the terminals unplugged is a
crude proxy (~2-4 ohm suggests the low end, ~6-12 ohm the high end). The frame code on
the can tells you the frame, not the voltage - the same RS-365 ships from 3V to 48V.

## Sources

- [RS-365S hair dryer motor, DC 12–24V, 17V rated](https://www.amazon.com/Pangyoo-PYouo-DC-12V-24V-RS-365S-Magnetic/dp/B0BFMLJSKJ)
- [RS-385SA, DC 18–36V, 24V](https://www.amazon.com/RS-385SA-2176-18V-36V-27-5mm-Electric-Cleaner/dp/B0DJ5G2G5K)
- [RS-365 24V brushed motor for hair dryer — no-load figures](https://leisonmotor.en.made-in-china.com/product/HShmNnBOALpb/China-RS-365-Micro-Brush-24V-DC-Motor-for-Hair-Dryer.html)
- [RS-385 12V, no-load figures](https://leisonmotor.en.made-in-china.com/product/ZXKEsvQBlzRb/China-RS-385-12V-Micro-DC-Motor-6000-Rpm-for-Hair-Dryer.html)
- [Teardown discussion — element as dropper, diode rectification](https://forum.allaboutcircuits.com/threads/turning-a-hairdryer-into-a-cool-blower.163013/)
- [Affinity law validity limits](https://www.novantaims.com/technology-blog/affinity-laws-and-other-considerations-fan-application/)
- [Mabuchi RS-385SH datasheet - 12V nominal, 6-24V range](https://datasheet4u.com/datasheet/MABUCHI/RS-385SH-1236558)
- [Mabuchi RS-385PA/SA datasheet - 12V nominal, 12-32V range](https://www.mavin.com/pdf/Mabuchi%20Motor%20RS-385SA.pdf)
- [iFixit hair dryer teardown - 12-17 VDC, ~20,000 rpm](https://www.ifixit.com/Guide/2-+Hair+dryer+-+How+does+it+work-/169680)
- [Hair dryer patent US9603430 - "about 28 to 38V" typical](https://patents.justia.com/patent/9603430)

## The AINA (Dyson-style) dryer is a different class

The AINA feels far stronger on pressure than the Remington. It is, by about 16x, and the
reason is tip speed - not the in-handle layout.

Replacement motors of that class spec as **99W +/-10%, 28.8mm impeller, 110,000 rpm**.

| | rpm | impeller r | tip speed |
|---|---|---|---|
| Remington | ~20,000 | ~20mm | ~42 m/s |
| AINA | 110,000 | 14.4mm | ~166 m/s |

Delta-p goes as (omega*r)^2, so 4x the tip speed on a *smaller* impeller gives ~16x the
pressure capability.

The layout is a consequence, not a cause. A motor spinning at 110k rpm has to be narrow
(rotor tip speed and bearing limits), and being narrow it fits in the handle. The slim
body is the price of the speed, not the source of the performance.

**Blocker: it can't be battery-driven as-is.** These BLDCs run on a 255-340V DC bus from
a controller fed AC110/220V. There is no low-voltage rail to tap. Low-voltage equivalents
exist as separate parts (12V/90,000 rpm, 24V/110,000 rpm, 99W) and a 24V one would run
off an 18V pack - but that is a different motor, not the one in the AINA.

Sources: [110,000 rpm 99W BLDC hair dryer motor, 28.8mm impeller](https://www.amazon.com/Brushless-Precision-Aluminum-Impeller-Electric/dp/B0DB21VDWR) -
[AINA product listing](https://www.amazon.com/AINA-Hair-Dryer-Blow-Lightweight/dp/B0CRBL2KXV) -
[12V/24V high-speed BLDC replacement motors](https://www.amazon.com/Motor-RPM-24V-110000-Ducted/dp/B0GDXV9CC9)
