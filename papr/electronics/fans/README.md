# Fans — what's in the house, what it draws, how common it is

## What has to be met

- **200 L/min** = 3.33 L/s = 7.1 CFM.
- **Runs off a phone power bank, maybe a tool battery.** That is the binding
  constraint, and it is much tighter than allowing a corded fallback.
  - Phone-bank capacities below assume a 3.7 V cell rating; all power budgets are before conversion losses.
  - 10 000 mAh bank ≈ 37 Wh → **9.25 W** for 4 h
  - 20 000 mAh bank ≈ 74 Wh → **18.5 W** for 4 h
  - 18 V 2.5 Ah tool battery ≈ 45 Wh → **11.25 W** for 4 h
  - 18 V 5.0 Ah tool battery ≈ 90 Wh → **22.5 W** for 4 h
- Near-universal, so nothing that has to be bought.

Mains-only devices are therefore out regardless of how well they perform: box
fan, bathroom extract fan, corded vacuum, leaf blower, space heater. Cordless
vac units are excluded by the sourcing rule. What survives is a short list.

For scale on the flow side: 200 L/min is 7.1 CFM, against ~60 CFM free
delivery from one 120 mm case fan and 50–79 m³/h (15–22 L/s) from a hair dryer.
**Nothing here is short of flow by a factor of 5–10.** Pressure and watt-hours
are the whole problem.

## Pressure, via ½ρv²

No manufacturer publishes static pressure for a household appliance, so the
pressure column is built from published exit air speeds and ½ρv² (ρ = 1.2, so
p = 0.6v²). What that gives is the **dynamic head of the discharge jet**, which
is a hard lower bound on the total pressure the fan is developing — no model
needed, the air is demonstrably moving that fast.

One device has both numbers, which calibrates the rest:

> **120 mm case fan** — 60 CFM through 0.0095 m² of annulus is 3.0 m/s, so
> ½ρv² = **5.3 Pa**. Its published shut-off is **23 Pa**
> ([Noctua NF-A12x25, 2.34 mm H₂O](https://noctua.at/en/nf-a12x25-pwm)).
> **Shut-off ≈ 4.3× the exit dynamic head.**

So read the table's pressure column as a floor, with the ceiling roughly 4–5×
higher. Don't treat either end as a spec.

## The table

| device | exit air speed | ½ρv² | fan power | ubiquity |
|---|---|---|---|---|
| **120 mm PC case fan** | 3.0 m/s (60 CFM / 0.0095 m²) | **5.3 Pa** *(shut-off 23 Pa, published)* | **1.7 W** | see below |
| 80 mm PC / PSU fan | 3.6 m/s (30 CFM / 0.0040 m²) | 7.7 Pa | ~1.5 W | see below |
| USB desk fan | [4.2 m/s at 1 ft](https://www.aliexpress.com/s/wiki-ssr/article/usb-fan-power-consumption) | 10.6 Pa | [1.6–5 W](https://www.titan-cd.com/en/product/TFD-14025L05Z_RB.html) | unsourced |
| **Hair dryer** — geometry | 9.1–14.4 m/s (50–79 m³/h through 44 mm) | **50–125 Pa** | see below | UK 60–70% |
| **Hair dryer** — quoted speeds | [18–25 m/s budget/mid](https://conason.com/what-is-the-difference-between-air-speed-m-s-and-air-volume-cfm/) | **194–375 Pa** | | |
| Hair dryer — professional | 35–42 m/s | 735–1058 Pa | | |
| Dyson Supersonic | [39 m/s (88 mph), 13 L/s](https://imabeautygeek.com/2016/04/28/dyson-supersonic-hairdryer-game-changing-blowdryer/) | 913 Pa | corded | low |
| Car cabin blower | — (153–537 CFM) | — | [47 W at speed 1, ~180 W high](https://www.quora.com/How-much-current-does-the-blower-fan-in-a-cars-heat-AC-unit-typically-draw) | 92% have a vehicle |
| *Bathroom extract fan* | *110 CFM at 25 Pa* | *—* | *23.5 W, mains AC* | *unsourced* |
| *20 in box fan* | *—* | *~25 Pa shut-off* | *~75 W, mains* | *87% use fans* |
| *Corded vacuum* | *61 CFM, 80.3 in H₂O* | *20 kPa* | *~1200 W, mains* | *86% own one* |

*Italics = mains-only, so out on the power constraint. Listed because they keep
coming up.*

### Hair dryer power

The appliance draws 70–200 W on cool, but most of that is burned in the nichrome
element, which acts as the **dropping resistor** for the motor — the motor is fed
through a bridge rectifier from a tap on the element
([iFixit teardown](https://www.ifixit.com/Guide/2-+Hair+dryer+-+How+does+it+work-/169680)).
The motor itself is an RS-365-class **12–24 V brushed DC unit at ~20 000 rpm**,
which can be run straight off a battery with the mains side discarded:

| condition | draw |
|---|---|
| no load, 12 V (published) | 350 mA = **4.2 W** |
| rated load, 12 V (published) | 3.6 A = **43 W** (for 6.08 W mechanical out — 14% efficient) |
| with its own impeller, 18 V, blanket roll (measured) | **~0.7 A ≈ 12.6 W** (earlier reading 0.6 A = 10.8 W) |

Vacuum-bag and vacuum-filter builds usually need only 10–15 V.

At 12.6 W, four hours needs ~50 Wh before conversion losses. That is more than a
37 Wh (10 000 mAh) phone bank holds (~2.9 h) or a 45 Wh 2.5 Ah tool pack (~3.6 h),
and within a 74 Wh bank or a 90 Wh 5 Ah tool pack.

Two practical catches: on dryers where the element *is* the dropper, cutting the
element stops the motor, so "cool mode" still dissipates real power in the
barrel; and on many models cool shot is a momentary button that won't latch for
four hours. Also brushed, so it sheds carbon — fine upstream, an argument for
fan-first.

## Ubiquity

Government or reputable-panel sources only. Market-research "X% of households
own Y" figures mostly trace back to vendor marketing and are marked as such.

| item | share | source | quality |
|---|---|---|---|
| Uses fans of some kind | 87%, avg 1 floor/table/window fan | [EIA RECS](https://www.eia.gov/todayinenergy/detail.php?id=31312) | government |
| Owns a vacuum, any type | ~86% (917/1070) | [YouGov, May 2025](https://yougov.com/en-us/articles/52206-how-americans-use-and-replace-their-vacuum-cleaners) | panel survey |
| Owns a desktop **or** laptop | 81% of households | [Census CIU 2021](https://www.census.gov/newsroom/press-releases/2024/computer-internet-use-2021.html) | government |
| Has any large-screen computer | 86.7% | [ACS 2024](https://digitunity.org/data-highlights-persistent-u-s-computer-ownership-gap-in-detail/) | government |
| Has a vehicle | 92% | [BTS / ACS 2023](https://www.bts.gov/browse-statistical-products-and-data/info-gallery/share-household-vehicles-available-1960-2023) | government |
| Uses a CPAP | ~8 M ≈ 6% of households | [cpap.com](https://www.cpap.com/blogs/sleep-apnea/sleep-apnea-statistics) | industry estimate |
| Owns a corded hair dryer | **UK 60–70%** | [IndexBox](https://www.indexbox.io/store/united-kingdom-kw-rechargeable-hair-dryer-840-market-analysis-forecast-size-trends-and-insights/) | **market research, not government** |

### Couldn't get

Said plainly rather than worked around:

- **Desktop PCs specifically.** The 81% bundles desktops with laptops, and only a
  desktop yields removable case fans. The split is behind Statista's paywall:
  [desktop/laptop ownership 2008–2019](https://www.statista.com/statistics/756054/united-states-adults-desktop-laptop-ownership/).
  The RECS 2020 housing-characteristics tables would also have it but the PDF
  returned as binary rather than text:
  [RECS 2020 characteristics](https://www.eia.gov/consumption/residential/data/2020/index.php?view=characteristics).
  **This is the biggest remaining gap** — it decides whether the PC-fan route
  clears the near-universal bar.
- **US hair dryer household penetration.** No government figure exists. Only
  usage stats (61% of women, 38% of men use one) and the UK market-research
  60–70%. If the real number is 60–70% in the US too, the hair dryer is *not*
  near-universal.
- **Air purifier, bathroom extract fan, USB desk fan penetration.** Nothing but
  dollar-value market reports.

## Where this leaves it

**Two tiers, a factor of ~20 apart in pressure, and both fit the power budget.**

- **PC / USB fans** — ~5–11 Pa dynamic head (23 Pa shut-off for the one
  published case), **1.7–5 W**. Trivially within a power bank; stack in series
  for more pressure. Unplugs with a screwdriver, brushless, long-lived.
- **Hair dryer motor on DC** — **50–375 Pa**, ~12.6 W measured at 18 V. An order of magnitude
  more pressure, at the edge of the power budget, and it means cutting apart a
  mains appliance.
- **DIY card blower on a 12 V motor**: designed but not built or tested. See
  [diy-blower.md](diy-blower.md).

Which one you need depends on the bank's Δp, and the geometry argues for the
cheap end: a 40 cm × 1 m roll has 1.26 m² of outer surface, so 200 L/min is a
face velocity of **2.6 mm/s** — very low, and therefore very low Δp. If the
prototype confirms the bank sits in the tens of Pa, PC fans in series do it at
under 5 W and the hair dryer is unnecessary.

**Three measurements would close this out**, all cheap:

1. Prototype bank Δp at 200 L/min — decides between the two tiers.
2. ~~Hair dryer motor current with its own impeller~~ — done: ~0.7 A at 18 V
   (≈12.6 W). Battery-viable on a 74 Wh bank or 5 Ah tool pack; short of four
   hours on a 37 Wh bank.
3. Shut-off pressure of a case fan stack and a hair dryer, on a water manometer
   (28 mm of water = 275 Pa). Turns the whole pressure column from a lower bound
   into a number.

## Discrepancies

- **Hair dryer air speed doesn't reconcile.** Volumetric specs (50–79 m³/h
  through a 44 mm barrel) give 9–14 m/s; manufacturers quote 18–25 m/s for the
  same class of dryer. That is a factor of ~2, i.e. a factor of ~4 in pressure.
  Most likely the quoted speeds are peak centreline with a concentrator nozzle
  fitted while the volumetric figures are for the bare barrel — in which case
  both are true and **they must not be combined**. Not resolved.
- **Rated-load figures for the RS-365 are quoted as "3.6 A, 6.08 W"**, which is
  43 W in for 6 W out. That is input current against mechanical output power, not
  an error, but it is why the motor's real draw is ambiguous.
