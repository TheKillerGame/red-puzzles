# Step 4 (page 3): "949361391" comes from where the rows start

**Status:** verified (run `python tools/step4.py`)

## What the doc does
It splits the 89 numbers into rows of 10 from the first number. Each row is then
missing one digit, which gives 9 4 9 3 6 1 3 9 1.

## What's actually there
At **offset 9** (first row = the first 9 numbers):

```
3 1 6 8 4 10 2 5 7            <- short row, missing only 9
4 9 2 7 1 8 5 10 3 6          <- every number 1-10 once
9 4 1 8 2 7 10 5 3 6          <- "
3 8 1 6 9 4 10 2 7 5          <- "
6 1 9 3 8 10 4 2 7 5          <- "
1 6 9 3 8 10 2 4 7 5          <- "
3 9 1 6 8 4 10 2 7 5          <- "
9 1 3 8 6 10 4 2 5 7          <- "
1 9 3 6 8 10 4 2 7 5          <- "
```

Offset 9 gives 8 perfect rows. No other offset gives more than 6.

At offset 0, the 10th number of each row belongs to the next row. That's why each
row's "replacement" equals the next row's missing digit (the doc's "diagonal pattern").

## So
- The string is **9 shuffles of 1-10, with one 9 missing**. Put another way: 90
  numbers with one gone (89 = 90 - 1), and the gap sits where the first row would hold a 9.
- 949361391 only exists if you start at the first number. The doc also says the
  three rings show the same string from **different start positions**, so that
  start isn't special.
- Anything built on 949361391 (shade-to-digit map, Polybius tries in The Shapes)
  is **unsupported** unless something independent marks that start.

## What to look at instead
- The **order** of each shuffle (8 full rows + 1 short). Possible readings: column
  orders for a transposition, or reading orders for a 10-item list.
- **Where the missing 9 sits**: between which numbers on the ring, and does each ring's
  start point land on it?
- The three rings' start positions and directions, read from the image.

---

## Update (same day): where the ring start arrows sit

Checked against `images/from-doc/p3_step4-rings_crop_annotated.jpg`, with zoomed
crops in `images/page3/crops/p3_step4_arrow_*_x3.png`. The red arrows are the
team's marks, not Red's.

**All three arrows sit on the same spot: the seam where the 89-number string ends
and starts over.**

```
... 8 10 4 2 7 5 | 3 1 6 8 4 10 2 5 7 | 4 9 2 7 1 8 5 10 3 6 | ...
   end of shuffle 8   short row (no 9)     shuffle 1
               ^ arrow
```

- Outer ring: seam at about 3 o'clock, next to the TikTok icon.
- Middle ring: seam at about 6 o'clock.
- Inner ring: seam at about 7-8 o'clock.
- All three appear to read **counterclockwise** (upward on the right side,
  left-to-right along the bottom). Confirm on a full-size original.

### What this means
1. The arrows mark exactly where the 9 is missing. From the arrow you get the short row
   (3 1 6 8 4 10 2 5 7), then 8 full shuffles of 1-10, and the last shuffle ends right
   back at the arrow. The 9 that would finish the short row belongs either at the
   arrow itself (between 5 and 3) or 9 numbers after it (between 7 and 4).
2. So the arrows mark a real starting point, which answers my earlier objection
   ("the start is arbitrary"). But "949361391" still isn't a hidden string. It breaks down as:
   - **9** = the number missing from the short row
   - **4 9 3 6 1 3 9 1** = the **first number of each full shuffle**

   Rows of 10 counted from the arrow straddle the shuffles. Each row picks up the
   first number of the next shuffle and loses it from its own.
3. If Red chose the first number of each shuffle on purpose, 949361391 could still
   matter. But it isn't separate from the shuffles: it's just their first numbers.
   The base data is **8 orderings of 1-10 + 1 ordering of 1-10 minus 9**.

### Leads this opens
- **Seam angles as clock hands.** Three seams at roughly 3, 6 and 7-8 o'clock, and
  page 2 has a clock with odd hands. Measure the angles precisely on an original.
- **Why the rings are offset.** They hold the same string, so the offset between
  ring seams may be the real data.
- **The orderings themselves.** Use each shuffle as a column order (10-column
  transposition) on the page 3 binary or the page 4 glyphs.
