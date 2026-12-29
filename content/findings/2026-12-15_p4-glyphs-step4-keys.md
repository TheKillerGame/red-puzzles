# Page 4 glyphs: Step 4 orderings as transposition keys — no signal

**Status:** DEAD (for the simple versions below). Run `python tools/glyph_transpose.py`.

## Idea
The Step 4 rings hold 8 orderings of 1-10 plus one short ordering (1-10 minus 9).
Orderings of 1-10 are exactly what a 10-column transposition key looks like, so they
might rearrange the page 4 glyphs.

## Test
We can't read the glyphs, so "does it make English?" isn't usable. Instead:
a correct transposition puts symbols back beside their real neighbours, which
**raises the number of repeated pairs and triples** (as in English TH, HE, THE).
Each ordering's score was compared with **20,000 random keys** of the same length.

Combinations, **72 in total**:
- Glyphs: 49 (boxes and crosshairs removed) and 58 (boxes kept as one symbol)
- Methods: columnar write-rows/read-columns, its inverse, permuting inside blocks of
  10 (or 9), and its inverse
- Keys: the 8 full orderings (10 columns) and the short one ranked to 1-9 (9 columns)

## Result
Best: shuffle 7, columnar, 58 glyphs: score 8 against a random average of 4.8.
That looks good (z = +3.4) until you count the tests. A random key scores 8 or more
**1.2%** of the time, so across 72 tests there's about a **58%** chance that at
least one looks this good by luck. Random keys also reached 10. **No ordering stands
out.**

## Limits (why this isn't a final "no")
- 49–58 symbols is short, so this test only catches a fairly strong effect.
- The glyph transcription is "not exact 1:1" (doc's own warning). Merged or split glyphs
  would blur the test. Re-transcribe from an original if one turns up.
- Not tested: the orderings as a **substitution** (number → glyph), as reading orders for
  the 7x7 grid, or combined with the crosshair bits.

## Also today: binary list split at the bold groups
Blocks of 10 / 9 / 7 / 5 groups (81 / 72 / 56 / 40 bits), each run through the full
`binary_attack.py` battery on its own: **nothing readable**. Oddity noted: block 1 is
exactly 81 bits (9×9) because it holds the one 9-bit group.
