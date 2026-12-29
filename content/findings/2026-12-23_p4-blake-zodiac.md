# Page 4 glyphs vs Blake's poems and the real Zodiac alphabets: no match

## Blake (assumes one glyph = one letter)
Text: Project Gutenberg 574, 1934, 21160, 45315 (Songs of Innocence and of Experience, Thel, Marriage of Heaven and Hell and
others), 74,170 letters. The glyph pattern was slid along every position, boxes as unknowns. Score = glyphs that contradict the text (0 = perfect).
| Test | Best |
|---|---|
| 58 glyphs, as written / backwards | 18 / 18 (shuffled glyphs: 17-18) |
| 49 visible glyphs, crosshairs as letters, first letters of words | 15-17, not separately baselined |
| Text first enciphered with MONEY, UKHIYE, ZULU, RED, TYGER, LIGHT | 18 |
| 265 reading orders (7x7 Z340-style steps, columns) | 15 (shuffled: 12, 14, 14, 14) |
| Control: a hidden real Blake passage | 0, found exactly |

DEAD for these books and orders. Not covered: Blake's other works, or ciphers with several glyphs per letter.

## Zodiac
Keys: Z340 from the team's doc (`images/reference/z340_key_from-doc.png`), Z408 from arXiv 2403.17350 figure 4.

**The symbols do overlap.** □ △ ⊡ ꟼ are in both Zodiac alphabets. Several others look like Zodiac symbols plus a dot or line:
| Red | □ | △ | ⊡ | ꟼ | ↄ | ᴗ | ◬ | ◭ | Ⲙ | Ⱥ | Ā | ↥ | ∠ | ▽ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Z340 | B | N | U | C | E | S | L | P | O | D | O | L | I | O |
| Z408 | Y | I | S | E | V | I | S | A | H | W | P | R | T | B |

First four exact, the rest look-alikes (judgement calls). No counterpart: double hooks, ◮ ➤ ↔ ◩ ◨.

**But the letters don't read** (`_` = box, `.` = no letter):
- Z340: `EB_.S.O_PLL.BN_U.LBLEUOEO_OU.PECO_.DE_..L_IL_.._NC..OL..B.`
- Z408: `VY_.I.P_ARS.YI_S.SYRVSBVP_HS.AVEP_.WV_..S_TS_.._IE..BR..Y.`
- 1,767 reading orders: nothing readable. On a quarter of them, scrambled keys score as well 38/40 and 39/40 times.
- Four exact letters fixed, solver fills the rest: -66.7 (Z340), -63.9 (Z408). Random letters instead: -55.7 to -68.9. No signal.

So Red seems to have borrowed the Zodiac look, not the Zodiac key. THEORY. Look-alikes and order are guesses, so this isn't proof.

Script: `tools/zodiac_glyphs.py`. The Blake matching ran in the browser and is not saved as a script.
