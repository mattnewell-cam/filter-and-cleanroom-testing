# Filter and cleanroom testing

Home bench tests of filter media, and design notes and models for a DIY powered respirator (PAPR) and a pressurised clean room
made from household things. Work in progress: each folder says what was measured, what was assumed and what is unsettled.

| Folder | What it is |
|---|---|
| [`filter-tests/`](filter-tests/README.md) | Electret meltblown and ePTFE, Dec 2026: how much 0.3 µm smoke gets through, fresh and after incense, salt, room air and alcohol. **Start with its README: how to run a test and work it out.** `calc.py` there does each calculation. |
| [`pressure-logger/`](pressure-logger/pressure.py) | Pressure sensor (Sensirion SDP810 on an Arduino Uno): board code, live page and logger. |
| [`papr/`](papr/electronics/fans/README.md) | Household [fans](papr/electronics/fans/README.md), [batteries](papr/electronics/batteries/README.md) and [hoses](papr/plumbing-and-hood/plumbing_options.md), a [card blower design](papr/electronics/fans/diy-blower.md), and printable adapters and filter holders in `papr/electronics/fans/cad/`. |
| [`vacuum-velocity-fits/`](vacuum-velocity-fits/RESULTS.md) | How vacuum bags and filters perform against air speed. |
| [`cleanroom/hvac-pressure/`](cleanroom/hvac-pressure/README.md) | How much pressure US central air conditioning can give one sealed room (model). |
| [`cleanroom/wind-pressure/`](cleanroom/wind-pressure/README.md) | How much pressure a room or house needs against wind (model on five years of airport weather). |
| `cleanroom/particle-logs/` | Particle counter logs from bedroom clean-room tests, Nov-Dec 2026: 0.3, 0.5 and 1 µm per litre, PM2.5, PM10. |
| `cleanroom/cad/`, `cad/` | Printable core for a blanket-roll filter, and plain rings. |

Related repos:
[papr-filter](https://github.com/mattnewell-cam/papr-filter) (household materials as filters, and a build planner),
[wind-infiltration](https://github.com/mattnewell-cam/wind-infiltration) (wind simulations of 45 US homes),
[cleanroom-pf-calculator](https://github.com/mattnewell-cam/cleanroom-pf-calculator),
[cleanroom-electret-sizer](https://github.com/mattnewell-cam/cleanroom-electret-sizer),
[why-deeper-filters-last](https://github.com/mattnewell-cam/why-deeper-filters-last).

These are home tests with low-cost particle counters, not certified results. Nothing here is an approved respirator.
