# Pages 3 and 4: hidden-layer check, plus transcription corrections

## 1. Hidden-layer check: inconclusive (the copies can't show it)
Ran brightness stretches (near-white 238–255, dark 0–12) and histogram equalization
on the doc's copies of pages 2, 3 and 4. Outputs: `images/page2/adjusted/`, `images/page3/adjusted/`, `images/page4/adjusted/`.

**Control failed:** page 2 has a known hidden layer (smiley, letter scramble,
"solve me" block), and **none of it shows** in the doc's copy, which has a pure-white
background. ShadowUnknown measured a gray (84) background on their copy. The doc's copy
is a different, flattened file, and the hidden layer didn't survive.

So for pages 3 and 4, **nothing showed, but that proves nothing.** It needs the
original files. Page 3's black Step 4 box is also uniform at the dark end (0–12).

**Next:** get the original page 3 and page 4 files from Red's posts and run
`tools/levels.py --auto` on them. This is the cheapest test still open on both pages.

## 2. Corrections to the master doc (checked against the page images)
| Where | Doc says | Image shows |
|---|---|---|
| Page 3 pathway | "why dont we **just** join together?" | "And in the end, why dont we join **together**?" (no "just"; *together* bold) |
| Page 4, Tyger excerpt | Implied source of the SYMETRY typo | Spells **symmetry** correctly. The SYMETRY typo doesn't come from page 4's Tyger. SOLVED: it is page 1's "Burning symetry." line under the poem (see `2026-12-15_p1-poem-check.md`) |
| Page 4, Tyger excerpt | — | "or skies." may end in a period where Blake has a comma. Too small to be sure. Check an original |

## 3. Page 3 bold words (not recorded in the doc)
**everything** (is intenttional) · **sincerly**, *red* · see, **thats clever.** · join **together**?

- "red" in the signature is red, italic and underlined.
- The coordinates, "heres a pattern. g =1", "+, 2", "1+1 2+2" and "are you __ sure? /" have no bold.

In page order the bold words read "everything / sincerly / thats clever / together".
Pages 1 and 2 used bolding to carry hidden data (UKHIYE; "ROUND BOLD"), so this is
worth a look. "sincerly" is also one of the MEET typos, and "together" ends the
line that tells us to "join".
