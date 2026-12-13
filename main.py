#!/usr/bin/env python3
"""One-line bathroom-mirror note.

Entry for the make.fun bounty
u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31
("The Funniest One-Line Note You'd Stick on a Bathroom Mirror").

The program writes a single short note to /output/entry.txt: the line
a partner would actually stick on the bathroom mirror in the morning.
Dry, warm, and readable at a glance -- a small tease that ends in
affection, in a voice specific enough to belong to one household.
"""

import os

NOTE = "You forgot to floss again. I can tell. I love you anyway."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    """Write the note to /output/entry.txt (1-140 characters, one line)."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(NOTE + "\n")


if __name__ == "__main__":
    main()
