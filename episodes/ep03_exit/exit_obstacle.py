"""Can a pillar near an exit help a crowd get out faster?

Episode 3 of Sim the Obvious:
https://youtu.be/9WutEJCuFSo

Simplified social-force model: 160 agents (discs) in a room evacuate
through a 0.9 m exit. We compare no obstacle against a round pillar
placed at several distances in front of the exit, including an
asymmetric (off-center) placement.

Safety note: keep exits clear. This is a toy model, not advice to
block or change any real exit.

Standard library only. Run:  python3 exit_obstacle.py
"""

import math
import random

AGENTS = 160
ROOM_W = 14.0       # room width (x), exit in the right wall
ROOM_H = 10.0       # room height (y)
EXIT_W = 0.9        # exit width, m
RADIUS = 0.25       # agent radius, m
DESIRED_SPEED = 2.2 # m/s (hurried crowd)
TAU = 0.5           # relaxation time, s
DT = 0.03
MAX_TIME = 60.0
SEED = 20261218


def simulate(obstacle=None, seed=SEED):
    """obstacle = (distance_from_exit, lateral_offset, radius) or None.
    Returns (time last agent exits, number who got out)."""
    rng = random.Random(seed)
    exit_x, exit_y = ROOM_W, ROOM_H / 2
    agents = []
    while len(agents) < AGENTS:
        x = rng.uniform(1.0, ROOM_W - 4.0)
        y = rng.uniform(0.6, ROOM_H - 0.6)
        if all((x - a[0]) ** 2 + (y - a[1]) ** 2 > (2 * RADIUS) ** 2
               for a in agents):
            agents.append([x, y, 0.0, 0.0])  # x, y, vx, vy

    obs = None
    if obstacle is not None:
        dist, offset, obs_r = obstacle
        obs = (exit_x - dist, exit_y + offset, obs_r)

    t = 0.0
    out = 0
    last_out = None
    while t < MAX_TIME and agents:
        # Build spatial grid (1 m cells) for neighbor lookup.
        grid = {}
        for idx, a in enumerate(agents):
            grid.setdefault((int(a[0]), int(a[1])), []).append(idx)
        neighbors = []
        for a in agents:
            cx, cy = int(a[0]), int(a[1])
            near = []
            for gx in (cx - 1, cx, cx + 1):
                for gy in (cy - 1, cy, cy + 1):
                    near.extend(grid.get((gx, gy), ()))
            neighbors.append(near)
        forces = []
        for i, (x, y, vx, vy) in enumerate(agents):
            # Desired direction: toward the exit (aim slightly beyond it).
            dx, dy = exit_x + 1.0 - x, exit_y - y
            norm = math.hypot(dx, dy) or 1.0
            fx = (DESIRED_SPEED * dx / norm - vx) / TAU
            fy = (DESIRED_SPEED * dy / norm - vy) / TAU
            # Repulsion from nearby agents (spatial grid lookup).
            for j in neighbors[i]:
                ox, oy = agents[j][0], agents[j][1]
                ddx, ddy = x - ox, y - oy
                d = math.hypot(ddx, ddy)
                if d < 1.0 and d > 1e-9:
                    overlap = 2 * RADIUS - d
                    strength = 8.0 * math.exp(overlap / 0.08) if overlap > -0.3 else 0.0
                    if overlap > 0:
                        strength += 120.0 * overlap
                    fx += strength * ddx / d
                    fy += strength * ddy / d
            # Walls (right wall has the exit gap).
            if x < RADIUS + 0.3:
                fx += 30.0 * math.exp((RADIUS - x) / 0.08)
            if y < RADIUS + 0.3:
                fy += 30.0 * math.exp((RADIUS - y) / 0.08)
            if y > ROOM_H - RADIUS - 0.3:
                fy -= 30.0 * math.exp((y - (ROOM_H - RADIUS)) / 0.08)
            near_exit = abs(y - exit_y) < EXIT_W / 2
            if x > ROOM_W - RADIUS - 0.3 and not near_exit:
                fx -= 30.0 * math.exp((x - (ROOM_W - RADIUS)) / 0.08)
            # Obstacle pillar.
            if obs is not None:
                ox, oy, obs_r = obs
                ddx, ddy = x - ox, y - oy
                d = math.hypot(ddx, ddy) or 1e-9
                overlap = obs_r + RADIUS - d
                if overlap > -0.3:
                    strength = 8.0 * math.exp(overlap / 0.08)
                    if overlap > 0:
                        strength += 120.0 * overlap
                    fx += strength * ddx / d
                    fy += strength * ddy / d
            forces.append((fx, fy))

        remaining = []
        for (x, y, vx, vy), (fx, fy) in zip(agents, forces):
            vx += fx * DT
            vy += fy * DT
            speed = math.hypot(vx, vy)
            max_speed = DESIRED_SPEED * 1.6
            if speed > max_speed:
                vx *= max_speed / speed
                vy *= max_speed / speed
            x += vx * DT
            y += vy * DT
            y = min(max(y, RADIUS), ROOM_H - RADIUS)
            if x >= ROOM_W + 0.2:
                out += 1
                last_out = t
            else:
                remaining.append([x, y, vx, vy])
        agents = remaining
        t += DT
    return last_out, out


def main():
    print(f"{AGENTS} agents, {EXIT_W} m exit, simplified social-force model\n")
    last, out = simulate(None)
    print(f"No obstacle:            last person out at {last:.1f} s ({out} out)")
    for dist in (0.6, 1.0, 1.6, 2.2, 3.2):
        last, out = simulate((dist, 0.0, 0.35))
        when = f"{last:.1f} s" if last else "did not finish"
        print(f"Pillar {dist:.1f} m from exit: last person out at {when} ({out} out)")
    last, out = simulate((1.6, 0.4, 0.35))
    print(f"Pillar 1.6 m, off-center: last person out at {last:.1f} s ({out} out)")


if __name__ == "__main__":
    main()
