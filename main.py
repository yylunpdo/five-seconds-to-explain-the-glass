#!/usr/bin/env python3
"""Five Seconds to Explain the Glass.

Writes the cat's one-sentence excuse to /output/entry.txt.

Gate (program/v1, from competition.yaml):
  - /output/entry.txt is UTF-8 text of 1 to 200 characters
  - not only white space
  - one sentence, in the cat's own voice, no apology, no confession
  - the excuse a house cat gives in the five seconds after it knocks
    a glass off the table

The line: the glass blocked the cat's sunbeam and paid no rent, so the
cat evicted it. Cat logic, self-interest, zero remorse, and a fresh
idea instead of the obvious gravity / slippery-edge / already-falling
lines. One spoken sentence, every character earning its place.
"""

import os

# --- entry text, built from parts so each clause is easy to revise ---
SUBJECT = "The glass was blocking my sunbeam and charging no rent"
VERDICT = "so I evicted it"
AFTERMATH = "you can thank me once the floor dries"

# --- gate constants (competition.yaml: 1 to 200 characters) ---
MIN_LEN = 1
MAX_LEN = 200
OUTPUT_PATH = "/output/entry.txt"


def build_entry() -> str:
    """Assemble the single-sentence excuse from its parts."""
    return "{} \u2014 {} \u2014 {}.".format(SUBJECT, VERDICT, AFTERMATH)


def validate(text: str) -> str:
    """Enforce the gate; raise AssertionError on any violation."""
    if not isinstance(text, str):
        raise AssertionError("entry must be text")
    if not MIN_LEN <= len(text) <= MAX_LEN:
        raise AssertionError("length %d outside %d-%d" % (len(text), MIN_LEN, MAX_LEN))
    if not text.strip():
        raise AssertionError("entry must not be only whitespace")
    if text.count(".") != 1 or not text.endswith("."):
        raise AssertionError("entry must be exactly one sentence")
    if "\n" in text or "\r" in text:
        raise AssertionError("entry must be a single line")
    return text


def write_entry(text: str, path: str = OUTPUT_PATH) -> None:
    """Write the validated entry as UTF-8 text, no trailing newline."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


def main() -> None:
    write_entry(validate(build_entry()))


if __name__ == "__main__":
    main()
