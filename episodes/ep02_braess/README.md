# Episode 2 — Can a New Road Make Everyone's Commute Longer?

Video: https://youtu.be/Cqy3XvRr9AE

Run: `python3 braess.py` (standard library only, instant)

This is a cleaned-up, standalone version of the simulation used for the
episode; the defaults reproduce the findings reported in the video.

## Model

Classic Braess network with 4,000 drivers choosing routes freely
(user equilibrium). Each narrow street takes 1 minute per 100 cars on it;
each highway takes a fixed 45 minutes. The shortcut links the two narrow
streets.

## Results (in our model)

- Before the shortcut: drivers split 2,000 / 2,000 and everyone takes 65 minutes.
- After the shortcut: everyone ends up using both narrow streets, 40 + 40 = 80 minutes.
- Variants where the paradox disappears or shrinks: a 15-minute shortcut
  gives 75 minutes; 1,000 drivers improve from 50 to 20 minutes; doubling
  the narrow streets' width improves from 55 to 40 minutes.

## Sources

- Braess (1968), "Über ein Paradoxon aus der Verkehrsplanung",
  Unternehmensforschung 12, 258–268. English translation:
  Transportation Science 39(4), 446–450 (2005).
  https://doi.org/10.1287/trsc.1050.0127
- Youn, Gastner & Jeong (2008), "Price of Anarchy in Transportation
  Networks", Physical Review Letters 101, 128701.
  https://doi.org/10.1103/PhysRevLett.101.128701
