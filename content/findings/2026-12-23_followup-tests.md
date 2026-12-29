# After MONEY: what else opens? Four tests, all negative

Scripts: `tools/leverage_tests.py`, `tools/p1_transpose.py`.

| Test | Result | Control |
|---|---|---|
| Page 1 letter block (137 letters) as Vigenere, any key of 1-12 letters | Never better than the same letters shuffled. DEAD | The same attack finds MONEY from the email cipher by itself |
| Page 1 letter block as a rearranged message (3 column methods, widths 2-15; also reversed, and without the 6 bold letters) | Same as shuffled letters. DEAD | The same attack solves page 2's scramble by itself |
| Page 4 glyphs as a substitution of The Tyger (full), A Poison Tree, the Crime and Punishment passage, or page 4's own lines; also after a Vigenere with MONEY, UKHIYE, ZULU, RED, LIGHT, WALNUTS, TYGER, HER; also reversed | Best window has 39% contradictions; shuffled glyphs reach 35%. DEAD | shuffled glyphs |
| Page 4 number arcs as one-time pads for the 98 ring digits (01=A..26=Z, all positions, both directions) | 22 of 49 valid letters; shuffled rings get 21-25. DEAD on the unverified arc reading | 20 shuffled rings |

## Page 1's letter block looks like hand-typed filler
Its letter mix first looked like English (index of coincidence 0.052), but the detail doesn't fit: only 2 N, 3 R and
1 M where English would have about 9, 8 and 3, and 11 U where it would have 4. A rearranged message keeps its
letters, so this isn't one. The block's job was most likely just to carry the bold UKHIYE.

## Not ruled out
- The arcs with a better reading: one missed or extra digit shifts everything after it.
- Glyphs with several symbols per letter, combined with an unknown key.
