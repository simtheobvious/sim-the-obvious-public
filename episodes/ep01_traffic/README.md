# Episode 1 — Would Traffic Jams Disappear If Everyone Drove at the Same Speed?

Video: https://youtu.be/kpJ1BY_0SLs

Run: `python3 traffic.py` (standard library only, ~20 seconds)

This is a cleaned-up, standalone version of the simulation used for the
episode; the defaults reproduce the findings reported in the video,
though exact values may differ slightly from the on-screen numbers.

## Model

Intelligent Driver Model (IDM) on a 1 km single-lane ring road. Every car
is identical; drivers react with a 0.9 s delay (acceleration is computed
from the state 0.9 s ago).

Key parameters: desired speed 8.5 m/s (~31 km/h), comfortable acceleration
1.0 m/s², comfortable deceleration 1.5 m/s², minimum gap 2 m, desired time
headway 1.0 s, car length 5 m.

Experiments:

1. **Perfect robots** — 50 cars, no delay, no disturbance.
2. **One brake tap** — one car brakes for 3 s; repeated at densities of
   30, 40, 45, 50, and 55 cars/km.
3. **Absorber car** — the car behind the braking car cruises at a steady
   speed and lets its gap grow and shrink to swallow the wave.

## Results (in our model)

- Perfect robots hold a perfectly steady speed (~27 km/h at 50 cars/km,
  speed standard deviation 0).
- Below the critical density the brake wave decays; at 50 cars/km it
  amplifies into a full stop-and-go jam. The critical density in this
  model sits between 45 and 50 cars/km.
- One absorber car at 50 cars/km cuts the residual wave (speed standard
  deviation) from about 5.9 km/h to about 0.3 km/h.

## Sources

- Sugiyama et al. (2008), "Traffic jams without bottlenecks",
  *New Journal of Physics* 10, 033001.
  https://iopscience.iop.org/article/10.1088/1367-2630/10/3/033001
- Stern et al. (2018), "Dissipation of stop-and-go waves via control of
  autonomous vehicles: Field experiments",
  *Transportation Research Part C* 89, 205–221.
  https://doi.org/10.1109/TITS.2020.3003097
- Gunter et al. (2021), "Are commercially implemented adaptive cruise
  control systems string stable?",
  *IEEE Transactions on Intelligent Transportation Systems* 22(11),
  6992–7003. https://doi.org/10.1109/TITS.2020.3003097
