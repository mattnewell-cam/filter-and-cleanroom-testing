# DIY blower: card impeller in a cardboard scroll

Designed 24 Oct 2026. Not built or tested.

## Why

The duty is 180 L/min at 100 Pa. A blower that meets it at 12 V widens the range of usable power sources. Two hairdryer motors
with their own fans, fitted from bench tests, give at 12 V and 180 L/min:

| Motor | Fit (Pa; V in volts, Q in L/min) | Shut-off | At 180 L/min |
|---|---|---|---|
| First | 0.765·V² − 0.000383·Q² | 110 Pa | 98 Pa |
| Second (all runs from 20 Oct) | 0.94·(V − 1.86)² − 0.00089·Q² | 97 Pa | 68 Pa |

So the first motor is about at the duty on 12 V and the second is well short.

## Design

- **Impeller:** open-fronted, radial-blade centrifugal, cut from cereal-box card. 8 flat
  blades from hub to rim, blade height ≈ 0.3·D₂, 2 mm tip gap.
- **Housing:** a "pan" shape. Front and back plates are round corrugated cardboard with a
  duct handle. A cereal-box drum wall carries straight on as a tangential rectangular
  duct, plus a short inner duct wall from the tongue. The filter bag ties onto the duct.
  Rotation is anticlockwise seen from the front.
- **Sizes**, picked by the motor's loaded speed:

  | Size | Impeller | Loaded speed | Duct width |
  |---|---|---|---|
  | S | 40 mm | ≥ 12.5k rpm | 25 mm |
  | M | 50 mm | 8.5–12.5k rpm | 30 mm |
  | L | 64 mm | 6.3–8.5k rpm | 32 mm |
  | XL | 80 mm | 4.9–6.3k rpm | 34 mm |

  Drum diameter = impeller + ~15 mm. Plate margin 8 mm. The duct runs 50 mm past the drum.

## Predicted performance

Reference build: size M on a Mabuchi FK-280SA at 12 V, into a 100 Pa filter.

- About 386 L/min nominal and 281 L/min pessimistic, at about 5.4 W. About 460 Pa when blocked.
- All 400 Monte Carlo builds gave over 180 L/min.
- The loss-coefficient sets are engineering judgement, not measured.

## Next

Bench build and test: a 4-point fan curve, plus motor speed, current and heat. Refit the
coefficients to those measurements before doing more theory.
