# Episode 3 — Can a Pillar Near an Exit Help a Crowd Get Out Faster?

Video: https://youtu.be/9WutEJCuFSo

Run: `python3 exit_obstacle.py` (standard library only, ~25 seconds)

This is a cleaned-up, standalone version of the simulation used for the
episode; the defaults reproduce the findings reported in the video,
though exact values may differ slightly from the on-screen numbers.

**Safety note: keep exits clear.** This is a toy model, not advice to
block or change any real exit. Real exits are designed by engineers and
governed by safety codes.

## Model

Simplified social-force model: 160 agents (discs of radius 0.25 m) in a
14 m × 10 m room evacuate through a 0.9 m exit. Each agent is driven
toward the exit at a desired speed of 2.2 m/s (a hurried crowd) and
repels nearby agents and walls. We compare no obstacle against a round
pillar (radius 0.35 m) placed 0.6–3.2 m in front of the exit, plus an
off-center placement. The random seed is fixed, so runs are reproducible.

## Results (in our model)

- No obstacle: last person out at about 32 s.
- Pillar 0.6 m from the exit: much worse — the pillar chokes the exit
  (only about 134 of 160 people are out after 50 s).
- Pillar at 1.0–3.2 m, centered or off-center: roughly the same as no
  obstacle (about 30–34 s). Our model shows no large improvement,
  matching the mixed evidence in human studies discussed in the video.

## Sources

- Helbing, Farkas & Vicsek (2000), "Simulating dynamical features of
  escape panic", *Nature* 407, 487–490.
  https://doi.org/10.1038/35035023
- Garcimartín et al. (2018), "Redefining the role of obstacles in
  pedestrian evacuation", *New Journal of Physics* 20, 123025.
  https://doi.org/10.1088/1367-2630/aaf5d9
- Zuriguel et al. (2011), "Silo clogging reduction by the presence of an
  obstacle", *Physical Review Letters* 107, 278001.
  https://doi.org/10.1103/PhysRevLett.107.278001
