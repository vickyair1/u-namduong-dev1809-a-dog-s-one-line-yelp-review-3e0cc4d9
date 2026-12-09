#!/usr/bin/env python3
"""Entry program for the make.fun bounty "A Dog's One-Line Yelp Review".

Writes the dog's one-line Yelp review to /output/entry.txt. The sealed gate
accepts UTF-8 text of 1 to 200 characters that is not only white space; the
self-checks below enforce that contract plus the one-line form the judge
brief asks for, so a malformed entry fails loudly here instead of silently
at grading time.
"""

import os
import sys

REVIEW = (
    "★★★★★ Nail trim: peanut-butter lick mat on the wall, 18 nails gone "
    "while I licked like it was my job. Robbed in broad daylight. "
    "Book me again tomorrow."
)

OUTPUT_PATH = "/output/entry.txt"

# Gate constants, mirroring the sealed checker contract so the limits live
# in exactly one place: UTF-8 text of 1 to 200 characters, not only white
# space. The star constants pin the rating the brief asks the dog to give.
MIN_CHARS = 1
MAX_CHARS = 200
STAR_GLYPH = "★"
EXPECTED_STAR_COUNT = 5


def validate(text):
    """Raise ValueError unless text satisfies the gate and the one-line form.

    Rationale: the sealed gate only sees the finished file, so every way
    the entry could be malformed -- wrong length, blank, padded, split
    across lines, or missing its five-star rating -- is cheaper to catch
    here, where the failure names the broken rule, than at grading time,
    where it would surface as a bare rejection. Checking the exact star
    count (not mere presence) keeps the rating unambiguous for the judge:
    five stars, stated once, at the front of the review.
    """
    if not isinstance(text, str):
        raise ValueError("review must be text, got %s" % type(text).__name__)
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            "review must hold %d to %d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(text))
        )
    if not text.strip():
        raise ValueError("review must not be only white space")
    if text != text.strip():
        raise ValueError("review must not pad its edges with white space")
    if "\n" in text or "\r" in text:
        raise ValueError("review must stay on one line")
    stars = text.count(STAR_GLYPH)
    if stars != EXPECTED_STAR_COUNT:
        raise ValueError(
            "review must carry a %d-star rating, got %d stars"
            % (EXPECTED_STAR_COUNT, stars)
        )
    return text


def emit(text, path=OUTPUT_PATH):
    """Write text to path as UTF-8, creating the parent directory if needed."""
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)


def run():
    emit(validate(REVIEW))


if __name__ == "__main__":
    try:
        run()
    except (OSError, ValueError) as error:
        print("entry failed: %s" % error, file=sys.stderr)
        sys.exit(1)
