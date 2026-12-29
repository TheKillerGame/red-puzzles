# Bold words on all four pages: does the OCTETS trick repeat?

**Status:** No. Pages 1, 2 and 4 spell nothing this way, so OCTETS (page 3) is now a WEAK THEORY.
Script: `tools/bold_words.py data/english_words.txt` (109,691 English words taken from the vim spelling file).

## Bold words, checked on the sharpest copies
| Page | Bold words | First letters | Word? |
|---|---|---|---|
| 1 | Want, meet, then, within, malicious, magnificent, this, LIGHT, me | W M T W M M T L M | Impossible, no vowel |
| 2 | while, you, can, (a)round, bold, four, sure, Order, Your, you, you, receive | W Y C R B F S O Y Y Y R | No |
| 3 | everything, sincerly, thats, clever, together, others | E S T C T O | OCTETS |
| 4 | yours, together | Y T | No |

Page 2 leaves out single bold letters in the word list and the bold "red"s in the black box.
Page 4's red words (random, sincerly, yours, madman, together), with or without the underlined "flow", also give nothing.
Last letters, tried on every page, give no single word either.

## How special is OCTETS really?
Six random words of Red's own text have first letters that rearrange to **some** English word 1 time in 24.
So finding a word at all is ordinary. What is left is that the word fits a page of 8-bit groups. The earlier "1 in 4,600"
used a list of fitting words I picked after seeing OCTETS, so it overstates the case.

## Corrections to our notes
- Page 1: "red" and "?" in the title are normal weight. The older copy of the doc said bold; the current one no longer does.
- Page 4: "everything is intentional." and "and created beauty." look heavier than the lines around them. It looks like a different
  typeface, not bold: "oh, whats the point?" and the "lets be square" lines look the same. Not recorded before. Meaning unknown.
