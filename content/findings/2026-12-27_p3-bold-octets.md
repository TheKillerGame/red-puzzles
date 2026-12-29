# Page 3: the bold symbols, and the bold words that rearrange to OCTETS

**Update, same day:** the trick does not repeat on the other pages and the odds below overstate it, see `2026-12-27_bold-words-all-pages.md`.

**Status:** bold bits VERIFIED. OCTETS is a WEAK THEORY. The symbols as instructions: DEAD in the simple forms tried.

## 1. The bold bits are confirmed
Measured on the 1976x2560 copy. Exactly 22 bits are bold: all 8 of group 11, all 8 of group 21, and the first 6 of group 29.
The last two bits of group 29 are normal weight. That still reads `_ * ,`.

## 2. Correction: "others" is bold too
"were looking forward to meeting those / who are different from the **others**" (Step 4 box). Our notes had missed it.

## 3. First letters of the bold words = OCTETS (THEORY)
Bold words: **e**verything, **s**incerly, **t**hats, **c**lever, **t**ogether, **o**thers. E S T C T O rearranges to **OCTETS**.
An octet is a group of 8 bits, and this page has a list of 8-bit groups.

For: it uses every bold word once, it fits the page, and pages 1 and 2 also hid things in bold letters.
Against: the letters need rearranging, it was noticed after the fact, and it only tells us what the list already looks like.
Chance: six words of Red's own text give OCTETS 1 time in about 85,000, or any of 47 fitting words I listed 1 time in about 4,600.
The real odds are less impressive, because other lengths and word choices would also have caught our eye.

## 4. The odd one out (THEORY, weak)
Every group is an octet except the 4th, `101001000`, which has 9 bits. The page asks for "those who are different from the **others**".
Without its first bit it is `01001000`, the letter **H**. Other bits could be dropped instead, so H is only one possible reading.

## 5. What did not work (`tools/binary_bold.py`)
- Octets read in 66 one-byte character sets: random bytes did as well 222 of 300 times.
- The blocks between the bold rows (10, 9, 7, 5 groups) joined, multiplied, added, subtracted or XORed: 22 of 300 random lists as good, unreadable.
- The 22 bold bits as two 11-bit BIP-39 words (the page 2 RED BOX idea): 761 and 684, about GAME and FEW. No meaning seen. As 5-bit or 7-bit letters: nothing.

## 6. Small observation
The lines beside the list hold `+`, `-` and `/`, each used once or more. Multiply is the one missing, and `*` is one of the three bold symbols.
`_` and `,` are on the page as well. It fits, but gives no answer yet.
