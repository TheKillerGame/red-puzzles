# Status Board

One line per puzzle piece. **SOLVED** = verified · **OPEN** = being worked ·
**THEORY** = unproven idea · **DEAD** = tested, didn't work · **NOISE** = judged a distraction.
Update this whenever LOG.md records a change of status.

_Last updated: 2026-12-27_

## Page 1 — "Want to meet red? then" (posted 8/29/26)
| Piece | Status | Result / note |
|---|---|---|
| Letter scramble bold letters | SOLVED | UKHIYE (Zulu "key") |
| Black box cipher | SOLVED | Vigenère UKHIYE / ZULU → "Can you read this?" ×2 + JohnDerek94@proton.me |
| Lines & dots | SOLVED / NOISE | 8 dots, 9 crossings → "HI"; -2+2 = 0 |
| Hidden layer (levels) | SOLVED | Red John smiley, social handle, "I am malicious because I am magnificent" |
| Poem (Blake, *A Poison Tree*) | DEAD (edits) | Checked word for word 2026-12-15: no word changes, only edition-style spelling |
| "Burning symetry." | SOLVED (source) | The SYMETRY typo: a Tyger line under the poem, pointing to page 4. Missing M, E, E theory is weak |
| Title / unbolded "to" | OPEN | |

## Page 2 — "Get in while you still can" (TikTok 9/5, Reddit 9/12)
| Piece | Status | Result / note |
|---|---|---|
| Hidden letter scramble | SOLVED | Rows of 4, columns D-A-C-B → "I BET YOU THINK YOURE PRETTY CLEVER ILL SHOW YOU CLEVER" |
| Hidden layer (levels) | SOLVED | Smiley, Frankenstein quote, "solve me" ×99, TikTok handle near clock |
| Clock | OPEN | 42-letter ring, XI twice, X/Y swapped; YOURMOVE → TENTWEEK (likely chance) |
| Claims of Misdeed word list | OPEN | Bold letters MOERRCIILWT; Malicious ↔ Magnificent swap theories. First three bold words use positions 1-7 once each (THEORY); simple readings of the positions: DEAD |
| RED BOX binary | THEORY | BIP-39 "PUZZLE/LAWSUIT…" is weak (see doc-errata) |
| Step 3 "are you __% sure?" | OPEN | Probably tied to the page 3 pathway |
| Bottom phrase "If ___ is what you want ___ is what you shall receive" | THEORY | First blank = MONEY (from the email cipher). Second blank and the bolds are open |

## Page 3 — "Happy Anniversary" (posted 9/23/26)
| Piece | Status | Result / note |
|---|---|---|
| Typos | SOLVED | MEET (with the M from "13+") |
| "_ _ _" after "see, thats clever." | THEORY | HER |
| Coordinates | OPEN | Duval County Courthouse as given; may be a time or need an operation |
| Step 4 rings | OPEN | 8 shuffles of 1-10 + 1 short row missing 9; all seams at "5 \| 3" (see findings) |
| "949361391" | THEORY | = missing 9 + first number of each shuffle. Not an independent signal |
| Binary list | OPEN | Transcription verified. Bold bits = `_ * ,` (THEORY). Short word keys are impossible (needs 29+ characters for XOR, 17+ for add/subtract). Red's texts as long keys: DEAD. Groups are too balanced: may be hand-typed filler (THEORY) |
| Nouveau corners | OPEN | |
| Bold words (everything / sincerly / thats clever / together / others) | THEORY (weak) | First letters rearrange to OCTETS (8-bit groups), but the trick does not repeat on pages 1, 2 or 4. The 9-bit 4th group is the odd one out, maybe H |
| Hidden layer (levels) | OPEN | Step 4 box: nothing found (check works on page 2's box). White areas: our copies are flattened and can't show it, need a less processed copy |

## Page 4 (released shortly before 11/27/26; not on TikTok)
| Piece | Status | Result / note |
|---|---|---|
| Black boxes in the glyph cipher | THEORY (strong) | Cover-ups: each hides about one glyph. Could all be one common letter (counts fit), but that does not solve as a simple cipher, in written order or 1,640 rearrangements. Filling them from the crosshairs or 949361391 by simple rules: no signal |
| Glyph cipher | OPEN | Transcription confirmed; one symbol per letter unlikely. Blake texts and the Zodiac Z340/Z408 keys: DEAD. No key found on our copies of the pages or emails. Red's usual phrases: no convincing fit. Clock ring as key (2 letters per glyph): DEAD in natural orders. 1:1 substitution, 7x7 grid, column transposition, crosshair elimination, Step 4 orderings as keys: all DEAD so far |
| Shapes / flow | OPEN | Box 1 may be a legend: left star = square, bottom = triangle, right = circle (THEORY). Word, number and pointer readings DEAD. Polybius 9x5 / 5x9 with 949361391: DEAD (and that key is now in doubt) |
| Montesquieu portrait | OPEN | Separation of powers theme |
| *The Tyger* / *Crime and Punishment* excerpts | OPEN | Tyger spells "symmetry" correctly; "skies." may be a period |
| Hidden layer (levels) | DEAD (this copy) | Nothing in the 1066x1508 image; it is Discord-compressed |
| Number arcs between the hands ("random strings") | NOISE (likely) | All 837 digits read. Statistics say hand-typed filler; pad tests at chance level |
| Emphasised words (random, madman, yours, together, flow) | OPEN | "together" is also bold on page 3 |
| Two fonts | OPEN | Heavy font: all shapes-puzzle text plus "everything is intentional" and "and created beauty". Letter readings DEAD |

## Emails from Red (`data/red_emails.txt`)
| Piece | Status | Result / note |
|---|---|---|
| "Re: Hi" cipher | SOLVED | Vigenere MONEY → The Tyger, stanza 2 |
| "Light = 1" | THEORY | Crosshairs: light quadrant = 1 |
| "walnuts?" | THEORY | One-time pads hidden in walnuts; page 4's strings are not a real pad, so the pad (if any) is elsewhere |
| "R: E: D:" | OPEN | Acronym, labels or numbers 18-5-4 |
