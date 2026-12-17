#!/usr/bin/env python3
"""Houseplant's one-line complaint.

Candidate selection: about ten lines were drafted (see build-log.md). The
first idea -- a plain "day seven, no water" beg -- was discarded as the line
thousands of entries would send. The kept line accuses the owner directly
with exact evidence (the kettle's 400ml, a face misted twice, and the
owner's own dismissive "later" after seven dry days), then the plant acts
instead of pleading: it has physically leaned toward the neighbour's
balcony. It closes on a short negotiation beat, "she's drafting terms.",
so the laugh lands on a consequence, not a complaint. Revision after the
first test swapped a flat summary for the quoted "later", the sharpest
piece of evidence, and tightened the guard against edge whitespace.
"""

import os
import sys

LINE = (
    "Seven days dry: the kettle got 400ml, your face got misted twice, "
    "I got 'later.' I've leaned toward the neighbour's balcony \u2014 "
    "she's drafting terms."
)


def validate(text):
    """Gate guard: 1-160 chars, non-blank, single line."""
    if not text.strip():
        return "blank"
    if text != text.strip():
        return "leading/trailing whitespace"
    if "\n" in text or "\r" in text:
        return "not single line"
    if not 1 <= len(text) <= 160:
        return "length %d outside 1-160" % len(text)
    return None


def main():
    problem = validate(LINE)
    if problem:
        print("gate violation:", problem, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
