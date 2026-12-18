"""Would traffic jams disappear if everyone drove at the same speed?

Episode 1 of Sim the Obvious:
https://youtu.be/kpJ1BY_0SLs

Intelligent Driver Model (IDM) on a 1 km single-lane ring road, with a
0.9 s driver reaction delay (acceleration is computed from the state
0.9 s ago). Experiments from the video:

1. Perfect robots: identical cars, no delay, no disturbance.
2. One gentle brake tap at several densities (density sweep).
3. One "absorber" car behind the braking car that cruises at a steady
   speed and lets its gap absorb the wave.

Standard library only. Run:  python3 traffic.py
"""

import math
import statistics
from collections import deque

RING_M = 1000.0
CAR_LEN_M = 5.0
V0 = 8.5        # desired speed, m/s (~31 km/h)
ACCEL = 1.0     # comfortable acceleration, m/s^2
BRAKE = 1.5     # comfortable deceleration, m/s^2
S0 = 2.0        # minimum gap, m
HEADWAY = 1.0   # desired time headway, s
DELAY_S = 0.9   # reaction delay, s
DT = 0.05


def idm_accel(v, gap, dv, headway=HEADWAY):
    """IDM acceleration. dv = own speed - leader speed."""
    s_star = S0 + max(0.0, v * headway + v * dv / (2 * math.sqrt(ACCEL * BRAKE)))
    return ACCEL * (1 - (v / V0) ** 4 - (s_star / max(gap, 0.1)) ** 2)


def run(n_cars, seconds=300, delay=DELAY_S, brake_tap=False,
        absorber=False, settle_s=60, tap_decel=-1.5):
    """Simulate the ring. Returns (mean speed, min speed, speed stdev)
    in km/h, measured after the settling period. With brake_tap, car 0
    brakes for 3 s once settled. With absorber, the car behind it
    cruises at a steady speed and lets its gap absorb the wave."""
    spacing = RING_M / n_cars
    x = [i * spacing for i in range(n_cars)]
    v = [V0 * 0.9] * n_cars
    delay_steps = int(delay / DT)
    history = deque([(list(x), list(v))] * (delay_steps + 1),
                    maxlen=delay_steps + 1)
    speeds = []
    steps = int(seconds / DT)
    for step in range(steps):
        t = step * DT
        x_old, v_old = history[0]
        acc = []
        for i in range(n_cars):
            leader = (i + 1) % n_cars
            gap = (x_old[leader] - x_old[i]) % RING_M - CAR_LEN_M
            dv = v_old[i] - v_old[leader]
            a = idm_accel(v_old[i], gap, dv)
            if absorber and i == n_cars - 1:
                # Absorber: cruise at a steady speed, letting its gap
                # grow and shrink to swallow the wave. Only brake
                # firmly if the gap gets truly small.
                cruise = 0.5 * (7.3 - v_old[i])
                a = cruise if gap > 8 else min(a, cruise)
            acc.append(a)
        if brake_tap and settle_s <= t < settle_s + 3:
            acc[0] = min(acc[0], tap_decel)
        for i in range(n_cars):
            v[i] = max(0.0, v[i] + acc[i] * DT)
            x[i] = (x[i] + v[i] * DT) % RING_M
        history.append((list(x), list(v)))
        if t >= settle_s + 8:
            speeds.extend(v)
    kmh = [s * 3.6 for s in speeds]
    return statistics.mean(kmh), min(kmh), statistics.pstdev(kmh)


def main():
    print("IDM ring road, 1 km, reaction delay 0.9 s\n")

    mean, slowest, sd = run(50, delay=0.0)
    print(f"Perfect robots, 50 cars, no delay: mean {mean:.1f} km/h, "
          f"speed stdev {sd:.2f} km/h (perfectly steady)")

    print("\nOne 3-second brake tap, slowest speed reached afterwards:")
    for n in (30, 40, 45, 50, 55):
        mean, slowest, sd = run(n, brake_tap=True)
        print(f"  {n} cars/km: mean {mean:5.1f} km/h, slowest {slowest:5.1f} km/h")

    print("\nOne absorber car at 50 cars/km (residual wave size):")
    _, _, sd_plain = run(50, brake_tap=True)
    _, _, sd_abs = run(50, brake_tap=True, absorber=True)
    print(f"  speed stdev without absorber: {sd_plain:.2f} km/h")
    print(f"  speed stdev with absorber:    {sd_abs:.2f} km/h")


if __name__ == "__main__":
    main()
