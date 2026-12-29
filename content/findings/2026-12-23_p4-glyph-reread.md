# Page 4 glyphs re-read: the typed copy is right, and the black boxes are cover-ups

Image: `images/page4/original/p4_IMG_4818.jpg`. Zooms: `images/page4/crops/glyphs_line*_x5.png`. Read by eye.

## 1. The transcription holds up
All 67 positions match the master doc's typed version: same symbols, same order, 21 kinds among the 49 visible glyphs.
The typed characters only look different. So earlier negative tests were run on the right sequence and still stand.

What the symbols really look like:
| Typed | Drawn |
|---|---|
| ↄ / ᴗ | same cup with a dot, open left / open up (rotated) |
| ⧓ / ᴥ | crossed double hook with two dots / the same, flipped |
| Ā | A-frame with a flat top and a dot |
| ◭ / ◬ | half-shaded triangle without / with a dot |
| ◮ | triangle with a small shaded triangle inside |
| ➤ | right-pointing triangle against a bar, dot inside |
| ↥ | up arrow on a base line |
| ▽ | down triangle with a dot |
| Ⲙ / Ⱥ | zigzag with a strike / A with a strike and a centre line |

Many kinds are one base shape plus a dot, shading or a turn. That looks like a system. THEORY.

## 2. NEW: the black boxes hide glyphs
- All 9 are the same exact size, **26x26 pixels** with flat edges. Everything else on these lines is hand-drawn.
- They sit **on top of** the drawing: 6 of 9 meet a neighbour's ink at the edge and cut it off (triangle corners, an arrow tip).
- Where a box has a glyph on both sides (6 boxes), those two glyphs are 1.8-2.1 normal steps apart: room for **exactly one** hidden glyph.

So the boxes are probably not a symbol. The message is 58 glyphs with 9 blacked out. The covered ink can't be recovered
from this image: the boxes are flat black.

**THEORY:** 9 boxes, 9 crosshairs and the 9-digit Step 4 number 949361391 may belong together (each crosshair or digit
naming one hidden glyph). Untested.

## 3. Is it one symbol per letter? Unlikely
- 21 kinds in 49 glyphs: only 2.3% of 49-letter English samples have that many different letters.
- Symbols repeat too evenly: only 0.5% of English samples are this even (index of coincidence 0.0425).
- Automatic solver with the boxes as unknowns: best score -56.1, shuffled glyphs score -55.5 and -56.8. No signal.
  Weak test: on real English with the same 9 gaps it only solved 2 of 6.

Better fits: several symbols per letter, or shape + dot + shading each meaning something.

Scripts: `tools/glyph_measure.py`, `tools/glyph_solve.py`.
