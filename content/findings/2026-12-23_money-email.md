# The "MONEY" email cipher: SOLVED. Plus a review of the second doc

## 1. SOLVED: the cipher in Red's "Re: Hi" email
**Vigenere, key MONEY.** The key comes from the line under the cipher: "Low on cash?"

    UBJLY FRVWR MBGHC QDFSP EYVIQ ...
    INWHATDISTANTDEEPSORSKIESBURNTTHEFIREOFTHINEEYES
    ONWHATWINGSDAREHEASPIREWHATTHEHANDDARESEIZETHEFIRE

All 98 letters are readable English. Check: `python tools/vigenere.py MONEY "UBJLY FRVWR ..."`
It is Blake's *The Tyger*, **stanza 2**, letter for letter what page 4 prints in its left column. No changed letters.
Neither Google doc mentions this email (checked both on 2026-12-23).

### What it probably means
- **THEORY (strong):** "If ______ is what you want ______ is what you shall receive" follows directly.
  The first blank is **MONEY**. The same line is at the bottom of page 2, so this likely fills page 2 as well.
  The second blank is open.
- **THEORY:** Red encrypted the exact text on page 4, so page 4's Tyger column is live puzzle material.
- "R / iddle up." has the R pushed to the far right. Unexplained; phone line wrapping may cause it.

### Where else the key was tried (`tools/money_followup.py`): nothing yet
MONEY, the stanza and the ciphertext as keys on: page 1's letter block, page 2's scramble, the clock ring,
MOERRCIILWT, and page 3's binary list. The best scores came only from the 11-letter MOERRCIILWT (too short to mean anything).
- **98 = 98:** the Step 4 ring has 89 numbers = 98 digits, and the message has 98 letters. Used as shift
  digits at every starting point, in both directions, on both texts: no English. Noted as a coincidence for now.

## 2. "Light = 1" (email) settles the crosshair polarity: THEORY, strong
We and the master doc count shaded = 1. The email suggests **light = 1**, i.e. the inverse:
1000 1010 0001 0110 1111 0111 0011 0110 1100 (clockwise from top right).

## 3. Review of the second doc ("Page 4, the comma pattern")
| Claim | Our check |
|---|---|
| Sec. 18: five crosshair masks in the master doc are wrong | **Not so.** Both transcriptions are identical. Theirs is light=1 read TL TR BL BR; the master doc's is dark=1 read clockwise from top right. All 9 convert exactly. Useful as independent confirmation |
| Sec. 19: ring + RED (18,5,4) gives CAPTIVTPF | Reproduces, and all 45 pairs are mixed as claimed. But across the 2,592 variants they tried, about 0.6 six-letter "word starts" are expected by luck. Weak |
| Sec. 1: "It would blow, your, mind" = 11/4/4 = shapes 11/4/4 | The counts match, but only if each square frame starts a group. Good lead |
| Sec. 14-16: HER from "THERE. See? That's clever." (Mentalist 5x22) | Fits well. We have not checked the episode ourselves |
| Sec. 30: walnuts = one-time pads hidden in walnuts | Plausible: page 4 stresses "random" number strings. Best explanation so far; still THEORY |
| Sec. 31/35: all six number arcs transcribed | Not verified by us. Saved in `data/p4_number_arcs.txt`. The author had a 1066x1508 page 4: **ask for it** (ours is 650x922) |
| Sec. 5-7, 20-28, 33, 36-40 | Large negative searches. Don't repeat them |

## 4. What changed in the master doc since 12/15
- Page 3 HER evidence added; credit to Loser (Mentalist 5x22).
- "Other Documents" tab added with a copy of the comma-pattern doc.
- Page 4: a "Comparison of Original Z340 Key" section and a "Comma Theory" pointer added.
- Text tidied on page 1. Still says William "Black" (should be Blake).
