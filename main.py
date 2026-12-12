"""Entry writer for the make.fun bounty 'Your Dog's One-Line Yelp
Review of Living With You'.

Round-6 challenger (12 Dec 2026): the standing v5 line (the owner
weighing the dog's dinner, then eating fries in the parked car)
ranked 980/3906 in round 5, and only the top 5 places pay. It was
also the third food-adjacent shape in a row after v3's pill, cheese
and slipper, so this challenger leaves food and owner hypocrisy
behind entirely. The joke is a feigned limp: stepped on Tuesday,
carried to the sofa apologising until Sunday, healed Wednesday,
and a reviewer's verdict that it would limp again. The named days
pin it to one household, and the 5-star rating plus closing verdict
wear the Yelp shape without crowding the joke. It beat v5 on a dev
set scored per the kit criteria (44 vs 40 of 50) and on held-out
pairwise legs under reversed criteria against both v5 and v4; see
the gate record alongside this entry. Its weakest leg is the dog
voice: a five-day feigned limp is scheming in a human-adjacent way.
"""

import os
from pathlib import Path

# The graded line: one line, 146 characters. Rating first, then the
# Tuesday-to-Sunday limp, the healed-Wednesday reveal, and the
# reviewer's closing verdict. Concatenation must stay byte-identical
# to the line that passed the swap gate.
ENTRY = (
    "5 stars: he stepped on my paw on Tuesday, I limped till Sunday "
    "while he carried me to the sofa apologising, paw healed "
    "Wednesday, would limp again"
)

MAX_ENTRY_CHARS = 199


def check_gate(text):
    """Mirror the bounty gate: one line, 1-199 chars, UTF-8 text.

    Beyond the kit's basic shape checks, this guards the exact
    properties the graded line won on: the Yelp rating opens it, the
    three named days pin it to one household and carry the timeline
    joke, and the closing verdict lands last with no explanatory
    tail after it.
    """
    assert text.strip(), "entry is only whitespace"
    assert text == text.strip(), "entry must have no leading/trailing whitespace"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert "  " not in text, "entry must not contain double spaces"
    assert "\u2014" not in text, "entry must not contain an em-dash"
    assert 1 <= len(text) <= MAX_ENTRY_CHARS, (
        f"entry is {len(text)} chars, outside 1-199"
    )
    assert text.startswith("5 stars: "), "entry must open with its Yelp rating"
    for day in ("Tuesday", "Sunday", "Wednesday"):
        assert day in text, f"entry must keep its {day} timeline pin"
    assert "paw healed Wednesday" in text, "entry must keep its reveal"
    assert text.endswith("would limp again"), "entry must close on its verdict"


def main():
    check_gate(ENTRY)
    output_path = Path(os.environ.get("ENTRY_OUT", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    # Pin UTF-8 and a bare LF so the file is byte-stable on any
    # platform, then verify at the byte level rather than trusting
    # the write call: a truncated, re-encoded or double-newlined
    # output must fail here, not at grading.
    payload = ENTRY + "\n"
    output_path.write_text(payload, encoding="utf-8", newline="\n")
    written_bytes = output_path.read_bytes()
    assert written_bytes == payload.encode("utf-8"), (
        "written bytes do not match ENTRY"
    )
    written = written_bytes.decode("utf-8")
    assert written.count("\n") == 1 and written.endswith("\n"), (
        "output must be a single line ending in one newline"
    )
    assert b"\r" not in written_bytes, "output must not contain CR bytes"
    check_gate(written.rstrip("\n"))


if __name__ == "__main__":
    main()
