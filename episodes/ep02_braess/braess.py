"""Episode 2 - Braess's paradox: can a new road make everyone's commute longer?

Standalone, standard library only. Run: python3 braess.py

Model (same as the episode):
- 4,000 drivers travel from Start to End through a 4-node network.
  Start -> A is a narrow street: travel time = cars_on_it / 100 minutes
  (1 minute per 100 cars). B -> End is a narrow street with the same rule.
  Start -> B and A -> End are highways: a fixed 45 minutes each.
- Without the shortcut there are two routes:
    upper: Start -> A (narrow), A -> End (highway)
    lower: Start -> B (highway), B -> End (narrow)
- The new shortcut connects A -> B and takes `shortcut` minutes.
  That opens a third route: Start -> A (narrow), A -> B (shortcut),
  B -> End (narrow).
- Drivers choose freely, so the outcome is the user equilibrium: no driver
  can do better by switching routes. By symmetry the non-shortcut drivers
  split evenly between the upper and lower routes, so the equilibrium is
  found by moving drivers onto the shortcut route until either everyone
  uses it or its travel time catches up with the other routes.

All numbers below are computed, not hard-coded.
"""

DRIVERS = 4000
HIGHWAY = 45.0  # minutes, fixed


def equilibrium(drivers=DRIVERS, shortcut=None, narrow_divisor=100.0):
    """Return (flows, route_times, average_time).

    Narrow-street travel time = flow / narrow_divisor minutes, so the
    baseline is narrow_divisor=100 (1 minute per 100 cars) and doubling
    the narrow streets' width is narrow_divisor=200.
    """
    scale = narrow_divisor

    def t_side(cross):
        rest = (drivers - cross) / 2.0
        return (rest + cross) / scale + HIGHWAY

    if shortcut is None:
        cross = 0.0
    else:
        lo, hi = 0.0, float(drivers)
        for _ in range(200):
            mid = (lo + hi) / 2.0
            rest = (drivers - mid) / 2.0
            t_cross = (rest + mid) / scale * 2 + shortcut
            if t_cross < t_side(mid):
                lo = mid
            else:
                hi = mid
        cross = (lo + hi) / 2.0
        if drivers / scale * 2 + shortcut < drivers / scale + HIGHWAY:
            cross = float(drivers)
    rest = (drivers - cross) / 2.0
    flows = (rest, rest, cross)
    narrow = (rest + cross) / scale
    times = [narrow + HIGHWAY, HIGHWAY + narrow]
    if shortcut is not None:
        times.append(narrow * 2 + shortcut)
    avg = sum(f * t for f, t in zip(flows, times)) / drivers
    return flows, times, avg


def show(label, **kw):
    flows, times, avg = equilibrium(**kw)
    names = ["upper", "lower", "cross"]
    used = ", ".join(f"{names[i]} {flows[i]:.0f} cars / {times[i]:.1f} min"
                     for i in range(len(flows)) if flows[i] > 0.5)
    print(f"{label}: average {avg:.1f} min  ({used})")
    return avg


if __name__ == "__main__":
    print("Braess network, 4,000 drivers, free route choice (user equilibrium)\n")
    before = show("Before the shortcut      ", shortcut=None)
    after = show("After a ~0 min shortcut  ", shortcut=0.0)
    print(f"-> Everyone is worse off: {before:.0f} -> {after:.0f} minutes.\n")
    show("Variant: 15 min shortcut ", shortcut=15.0)
    show("Variant: only 1,000 cars ", drivers=1000, shortcut=0.0)
    b = show("Variant wide, before     ", shortcut=None, narrow_divisor=200.0)
    a = show("Variant wide, after      ", shortcut=0.0, narrow_divisor=200.0)
    print(f"-> Doubling the narrow streets' width helps: {b:.0f} -> {a:.0f} minutes.")
