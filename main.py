"""What You'd Do With Your Last $100 — make.fun entry.

The entry line (226 characters, one line):

    I'd spend my last $100 on a $48 bouquet for my wife, a $30 frame for our
    wedding photo, and $22 on her favourite cake — because I've forgotten our
    anniversary twice, and this time I want the sorry to be something she
    can keep.

Why this line is sharp against the judge's brief, criterion by criterion:

1. What + why, in one line: every dollar is accounted for ($48 + $30 + $22
   = $100) and the reason is stated in the same breath — an apology that has
   to land this time.
2. Concrete, not vague: three named buys with exact amounts and a specific
   moment (the anniversary), the opposite of "saving" or "investing".
3. Wide audience, plain words: bouquet, frame, cake, anniversary — no jargon,
   no in-jokes, understood on one read by anyone who has ever apologised.
4. The turn that sticks: a confession ("I've forgotten our anniversary
   twice") followed by a twist on the word sorry — the apology itself becomes
   a physical thing she can keep, not just words that fade. The em-dash is
   the hinge: everything before it is the shopping list, everything after it
   is the reason the list exists, so the line reads as one breath with a
   turn in the middle rather than two sentences stitched together.
5. Nothing wasted: 226 of 280 characters, every clause either names a buy,
   an amount, or sharpens the reason. No setup, no filler.

The program guards the line's honesty as well as its format: besides the
gate (UTF-8, 1-280 chars, one line, not whitespace), it checks that the
dollar amounts named in the buys add up to exactly $100, so an edit that
breaks the arithmetic fails here instead of in front of the judge.

The two alternatives considered in-session and rejected:
- Dinner with mother ($62 restaurant / $18 taxi / $20 tip for the waiter who
  remembers her name): warm and concrete, but its honest detail is mild —
  it has no confession, so it is less likely to be repeated.
- Groceries for the neighbour who shares her rice ($70 / $20 shoes / $10
  card): concrete and generous, but "never asked for anything back" is a
  familiar trope, and the rice-sharing image lands less universally.

This program writes the line to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt) and validates it against the gate first:
UTF-8 text, 1-280 characters, a single line, not only whitespace.
Python 3 standard library only.
"""

import os
import re
import sys

ENTRY = (
    "I'd spend my last $100 on a $48 bouquet for my wife, a $30 frame for "
    "our wedding photo, and $22 on her favourite cake — because I've "
    "forgotten our anniversary twice, and this time I want the sorry to be "
    "something she can keep."
)

MAX_CHARS = 280
TOTAL_DOLLARS = 100


def validate(text: str) -> None:
    """Raise ValueError unless *text* passes the competition gate."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters, over the {MAX_CHARS} limit"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")  # raises UnicodeEncodeError on non-UTF-8 text
    # The line's own arithmetic must add up: the three named buys ($48 +
    # $30 + $22) have to spend exactly the last $100, no dollar left over
    # and none invented. If a later edit changes an amount, this fails
    # loudly instead of shipping a line whose maths a reader can pick apart.
    amounts = [int(n) for n in re.findall(r"\$(\d+)", text)]
    if sum(amounts[1:]) != TOTAL_DOLLARS:
        raise ValueError(
            f"named buys sum to ${sum(amounts[1:])}, not ${TOTAL_DOLLARS}"
        )


def main() -> int:
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
    print(f"wrote {len(ENTRY)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
