#!/usr/bin/env python3
"""Describe Your Cat in One Line — entry program (V2).

Writes one line describing one specific cat to <OUTPUT_DIR>/entry.txt
(default OUTPUT_DIR is /output; the directory is created if missing).

The line is Fig, a cat with a nightly ritual and a verdict she never
has to say out loud: at 9 p.m. sharp she opens the treat cupboard
herself, takes only the chicken treats, and leaves the fish ones
behind in a neat row on the counter — and that same row is still
there, untouched, every morning. One arc, three exact details
(9 p.m., only chicken, the untouched row every morning), no
metaphor at the end: the consequence is shown, not named.

Pure stdlib, no dependencies, deterministic: every run writes the exact
same bytes. The program refuses to write an entry that breaks the sealed
scorer's gate (UTF-8, 1-200 characters, a single non-blank line) instead
of silently producing an invalid file.
"""

import os
import sys

ENTRY = "At 9 p.m. Fig opens the treat cupboard, takes only the chicken treats, and leaves the fish ones in a neat row on the counter — the same row, untouched, every morning."

MAX_CHARS = 200


def validate(entry):
    """Check the entry against the sealed scorer's gate. Raises on failure."""
    if not entry.strip():
        raise ValueError("entry must not be blank or whitespace-only")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(
            "entry must be 1-%d characters, got %d" % (MAX_CHARS, len(entry))
        )


def main():
    validate(ENTRY)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the file is exactly the line, nothing else.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
