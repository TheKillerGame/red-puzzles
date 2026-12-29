# Can the crosshairs or 949361391 name the 9 hidden glyphs? No signal

Script: `tools/hidden_glyphs.py`

## Lining things up
- Crosshairs and digits are **not the same clue twice**: crosshairs 4 and 8 are identical (top half dark), but digits 4 and 8 are 3 and 9.
- **9 again:** crosshairs, line ends and the one gap split the 58 glyphs into 9 groups: 4, 13, 8, 4, 8, 5, 4, 4, 8.
  But the boxes don't go one per group (1, 2, 0, 1, 1, 2, 1, 1, 0). So "box N belongs to group N" fails.

## Filling the boxes
Rules: hidden glyph = Nth before/after the box, Nth of the message, line or group, Nth kind in order of appearance, Nth most
common. N from the digits (both directions) or from the crosshairs as 4-bit numbers (all 24 quadrant orders, light=1 or
dark=1, or just counting). Score: how much the filled message repeats itself (real messages repeat more).

| Clue | Rules | Best score | Scrambled clues do as well |
|---|---|---|---|
| 949361391 | 25 | 7 | 55% of the time |
| Crosshairs | 1,132 | 13 | 14% of the time |

Random fills average 4.0. Neither result stands out: DEAD for these rules.

**Limits:** the test is modest. On real English, the true letters beat 95% of random fills only 42% of the time, and
picking the best of many rules makes it harder still. A right rule could have been missed.
