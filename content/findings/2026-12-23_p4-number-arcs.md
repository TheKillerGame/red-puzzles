# Page 4 number strings: read, and almost certainly typed by hand

Image: `images/page4/original/p4_IMG_4818.jpg` (1066x1508, the best the team has). Its file comment says Discord
re-compressed it (quality 69), so it is not Red's untouched file.
Straightened strips: `images/page4/crops/arc_*.png` (`tools/unwrap_arcs.py`). Reading: `data/p4_number_arcs.txt`, 837 digits.

## Corrections to the second doc's reading (kept in `data/p4_number_arcs_second-doc.txt`)
- Upper outer: ...918**2345**0891 (doc: 9182**245**0891)
- Upper inner: 5894**71**389 (doc 47**3**389); 5238**98**1345 (doc 5238**864**345); 45238**947539818**189 (doc 4523**804753986**189, one digit short);
  ...387589**31**475238 (doc 38756**921**475238)
- Lower inner: 0375183**475** (doc lost a digit); 1375238157... (doc 1376238167...); 5892759157089341759... (doc 5882759257089341759...); 2947**1**45 (doc 2947**2**45)
- 5 digits are still a toss-up between 6 and 8; listed in the data file.

## They behave like someone tapping the number row, not like random or encoded digits
| Measure | These strings | Truly random |
|---|---|---|
| Same digit twice in a row | 4 times | about 83 |
| Neighbouring keys in a row (45, 89, 21...) | 30% | 18% |
| Repeated 4-digit runs (7589 nine times, 7513, 8475...) | 190 | about 39 when shuffled (max 61) |
| Repeated 5-digit runs | 72 | about 4 (max 11) |

Each string also mostly skips one digit (upper middle has a single 6, lower middle two 1s): a hand-position habit.

## "Walnuts" / one-time pad retest: DEAD for simple versions
Each string against the Step 4 ring digits, and every string against every other: add, subtract, all overlaps of 40+
digits, both directions, both pairings, A=00 and A=01. Longest run of valid letters: 10. Shuffled digits give 10-11.
A real pad is random, and these aren't.

## Hidden layer on this copy: nothing found
Blank areas are exactly 255 with no variation; the black boxes are flat black. Only compression noise around text.
The image was re-compressed, so a very faint layer in Red's own file can't be fully excluded.

## What's left of this lead
The strings are probably art for the quote ("random strings of life"). Only odd detail: the one space in
"0127 45273865", where every other break is a hyphen. The group lengths are in the output of `tools/arc_tests.py`.
