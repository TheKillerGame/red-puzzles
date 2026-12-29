# Page 3 binary list: how long must the key be, and is it filler?

**Status:** OPEN, but a short repeating key is ruled out for 8-bit text, and hand-typed filler is now a real possibility.

## 1. Short repeating keys cannot work (no guessing involved)
For every key length, `tools/binary_key_length.py` asks whether ANY key of that length could turn the groups into typable text.

| How the key is applied | Shortest key that could work (any typable text) | Letters and basic punctuation only |
|---|---|---|
| XOR | 29 characters | 29 |
| Add or subtract | 17 characters | 25 |

There are only 34 groups, so the key would be about as long as the message. RED, MONEY, UKHIYE, REDJOHN and every other short word
are out, in any capitals. XOR with a key made of ordinary characters is out at any length: 19 or 20 of the 34 groups start with 1,
and two ordinary characters can never produce that.
Limits: this assumes 8-bit characters, the groups in the written order, and a correct transcription.

## 2. Long keys from Red's own material: nothing
`tools/binary_text_keys.py` slid 4,663 characters of Red's texts and emails, the 837 page 4 digits and the Step 4 ring along the
bits, forwards and backwards, with XOR, plus and minus. 17 of 150 random bit strings did as well. A planted message was found.
Same script, also at chance level: bits as a mask picking letters out of the texts (55 of 60 random as good), 5-bit letters with
Red's words as keys (12 of 40), and the bits as a picture (751 of 2,000).

## 3. The groups are too balanced
32 of 34 groups have three, four or five 1s. Random bits average 24, and reach 32 about 1 time in 1,000. Nine properties were
checked, so call it about 1 in 100. There are also fewer long runs than expected (11 against 17). `tools/binary_handmade.py`
Two explanations:
- **Typed by hand to look random.** Page 4's number strings show the same habit, and page 4 says "random strings of life".
- **Letters with their bits moved around**, which keeps the number of 1s. One fixed reshuffle is impossible (no bit position is
  constant). Rotating each group by steps, the Step 4 rings, the page 4 digits or a repeating pattern (41,356 patterns) gave
  nothing readable; 3 of 100 shuffled lists scored as well. `tools/binary_rotate.py`

## What this means
Stop trying words as keys on this list. It is worth returning to only if a long key (29+ characters) turns up, or a different way
of reading the groups. The bolded `_ * ,` may be the only message in it (THEORY).
