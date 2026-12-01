#!/usr/bin/env python3
"""Your Fridge's Worst Advice -- make.fun entry.

Writes one line of terrible advice from a smart fridge to its
owner to /output/entry.txt (or $OUTPUT_DIR/entry.txt).

Craft notes: the line is spoken by the fridge itself, in first
person ("my crisper drawer"), and gives advice that is plainly
terrible -- keep fresh vegetables alone until they rot into
soup -- delivered as honest help. The turn is the redefinition
at the end: soup is just a salad that believed in itself. That
keeps the joke specific to a fridge (the crisper drawer), dodges
the worn gags the judge brief names (milk, crumbs, batteries,
wifi) and the sponsor's own examples (bulging yogurt, doorbell
Tuesday, toaster smoke alarm), and stays one lean sentence with
no second sentence explaining the joke. One line, plain ASCII,
no em dash.

Python standard library only.
"""

import os

# Words that anchor the advice to the fridge itself (its crisper
# drawer, its shelves, what it holds) -- the judge brief's first
# criterion. The entry must name at least one.
FRIDGE_KEYWORDS = (
    "fridge", "crisper", "freezer", "shelf", "door",
    "ice maker", "vegetables", "leftovers",
)

ENTRY = (
    "Keep your vegetables in my crisper drawer until they turn "
    "to soup; soup is just a salad that believed in itself."
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    text = ENTRY.strip()
    if not 1 <= len(text) <= 280:
        raise SystemExit(f"entry length {len(text)} out of range 1-280")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    if not text.isascii():
        raise SystemExit("entry must be plain ASCII")
    lowered = text.lower()
    if not any(word in lowered for word in FRIDGE_KEYWORDS):
        raise SystemExit(
            "entry must name a fridge concept "
            "(fridge, crisper, freezer, shelf, door, ice maker, "
            "vegetables or leftovers)"
        )
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
