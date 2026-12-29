# Pages 2 and 3: hidden-layer check on the larger copies

Copies: `p2_F4EB010E_1968x2560.webp`, `p3_25159EC4_1976x2560.webp` (TikTok WebP), plus the ~790x1024 ones.
Tool: `python tools/ghost_check.py IMG` lists faint marks at least 20 px away from visible ink.

## Test on page 2, where we know the answer
| Known hidden item | Shows in this copy? |
|---|---|
| "are you smart enough?" in the red box | **Yes, as a blocky ghost** (9,185 faint px at the right place). Not readable, but detectable |
| Smiley, "Beware; for I am fearless", letter scramble, "solve me" block | **No.** The white areas where they sit are pure 255 |

So this copy can reveal hidden text in **black boxes**, but not on **white**.

## Page 3
- **Step 4 black box: nothing hidden found.** Largest stray mark is 64 px (page 2's hidden line: 9,185).
  A hidden line like page 2's should have left a ghost. Limits: fainter text, or text under the
  digits, cube or watermark, could still be missed. Marks beside the cube and digits are compression noise.
- **White areas: still unknown.** Nothing shows, but page 2's hidden smiley doesn't show either.
- **One stray grey dot** above the H of "Happy" (about 817, 202 in the large copy). It is in every copy checked,
  so it isn't compression. Probably a leftover from drawing. No meaning claimed.

## Correction
`from-doc/p3_step4-rings_crop_levels-annotated.png` does not show hidden lines in page 3. It is
**page 2's clock laid under the Step 4 rings** (Roman numerals, letter ring and red hands): a solver's overlay.

## What would settle it
A copy of page 3 whose background is not flattened to pure white, like the one ShadowUnknown used for page 2 (background 84).
