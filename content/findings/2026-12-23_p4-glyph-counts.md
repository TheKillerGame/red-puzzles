# Page 4: is one glyph used more than the rest? Only the black box

Script: `tools/glyph_counts.py`

## Counts (49 visible glyphs, 21 kinds)
ↄ 5, ⧓ 5, □ 4, ◬ 4, Ā 3, ↥ 3, ⊡ 3, ↔ 3, then six kinds twice and seven kinds once. **Black box: 9.**

- No visible glyph leads. In 49 letters of English the top letter averages 7.4; a top of 5 or less happens 5.9% of the time.
- Count the boxes as one letter and the picture turns normal: top 9 of 58 (English averages 8.6), evenness 7.3% instead of 0.5%.
  Still many kinds (22; only 1.5% of English has that many). When a letter appears 9 times in 58, it is E 54% of the time.
- So "the boxes cover one common letter, maybe E" fits the counts. THEORY.

## Does it read, with one glyph per letter, in the order written? UNLIKELY
Automatic solver, box = one unknown letter (any letter, not only E):
| | Score (higher is better) |
|---|---|
| Real glyphs, 2 runs | -140.4, -135.8 (gibberish) |
| Shuffled, 8 runs | -150.8 to -135.8 |
| Real English controls, 8 | -131.8 to -107.9; 5 of 8 solved almost fully |

Much stronger than the earlier test with the boxes as gaps (2 of 6). The real glyphs score no better than shuffled ones and
below every control. Not proof: 3 of 8 controls failed, and other reading orders were not tried.
