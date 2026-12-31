# Pieces A, B and C at 100 Pa, 27 Dec 2026, 01:24-01:34

One at a time, read out by the tester (`readings.csv`); pressure from the log (`pressure.csv`). Three fresh pieces of sample 8 (the tester).

```
A: 100.3 Pa, inlet 283473/L, outlet 226/L +-9%, through 0.080%, 3.10 logs, QF 71.1 /kPa
B: 99.5 Pa, inlet 273463/L, outlet 562/L +-5%, through 0.205%, 2.69 logs, QF 62.2 /kPa
C: 99.2 Pa, inlet 268368/L, outlet 1787/L +-2%, through 0.666%, 2.18 logs, QF 50.5 /kPa
```

- C is dictated as "now let's proceed"; taken as "now let's do C". The tester called its readings weird.
- An inlet of 267,776 before B was scratched by the tester and isn't used. The fan also ran 01:28:00-01:28:45 at 99 Pa with no outlet readings given.
- For comparison, tonight's four fresh sample 8 pieces (0.045-0.088% at 50 Pa) would give about 0.15-0.26% at 100 Pa, by -ln P ~ pressure^-0.245.

**C is unexplained: after smoke it let through less, 0.395% (`../2026-12-27-sample8-slow`). The tester says no air got round it. The spread below without C: mean 7.46, sd 0.54 (7%); the first two old-fan pieces are then 2.0 and 3.2 sd low.**

## Piece-to-piece spread (with C, superseded)

At 50 Pa by -ln P ~ pressure^-0.245 (modelled, measured at 100 Pa): A 8.46, B 7.33, C 5.94, i.e. 0.021, 0.065 and 0.263% through. The speed test's four, measured at 50 Pa: 7.04, 7.71, 7.08, 7.16. All seven: mean 7.25, sd 0.76 (10%), against 4% for those four alone.

The first two pieces on the old fan, if 6 V was 26 Pa, are 6.36 and 5.70, either side of C. So pieces simply differing can explain them. The higher-pressure idea (45 Pa at 6 V) is withdrawn (the tester, 30 Dec); the bag fills at 6 V will test it.
