# Page 4 glyphs rearranged: no order reads

Assumes: all 9 boxes = one letter, one glyph per letter, crosshairs left out. Scripts: `tools/glyph_orders.py`, `tools/glyph_orders_check.py`

1,640 orders, each solved automatically: columns and zigzags of every width 2-29 (written in and read out, both directions), every column
order for widths 3-5 (includes page 2's rows of 4, D-A-C-B), rail fence, flipped lines and groups, all line orders, groups sorted by
crosshair value or 949361391, every Nth glyph.

| | Best score, first pass | Best after longer solving |
|---|---|---|
| Real glyphs, 1,640 orders | -120.6 | -118.5 |
| Shuffled, 4 sets of 1,640 | -123.3 to -124.7 | -123.0 to -126.7 (3 sets) |
| Planted English, right order, solved | -94 to -123 | |

## The one that stood out was a fluke
Rows of 5 with columns in the order 3-1-0-2-4 (counted from 0), read backwards: `ODINWHISKENNUECTETHEXAMBLAKEYREVILWARAST...`
It beat every shuffle, and the solver always lands on it. But it isn't readable, and my English scores came from the team doc (full of
BLAKE, KEY). **Rescored with Frankenstein as the English sample** it is ordinary: -135.7 and -131.5 in two runs; 176 of 932 shuffles beat the
first, the best shuffle got -124.9. Don't chase "BLAKE" or "KEY" in it.

## How sure
Even in the right order the solver only cracks about half of planted messages (20 of 40). So this makes these orders unlikely, not
impossible. It says nothing about several glyphs per letter, or boxes hiding different letters.
