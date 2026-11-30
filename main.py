#!/usr/bin/env python3
"""The Funniest Deadline Excuse (make.fun).

Writes one line -- the funniest excuse a human gives for missing a
deadline -- to /output/entry.txt, as the competition's harness requires.

The line (99 characters, well inside the 120-character gate):

    My cat sat on the router until it overheated, then sent the draft
    to my dentist instead of my boss.

Why this line: it is a real excuse a person would actually say out
loud, it carries concrete human detail (a cat, a router, a dentist),
and it escalates in a way nobody has heard a hundred times -- the pet
did not eat the homework, it overheated the router and misaddressed
the draft. Three small disasters, one sentence, no setup showing.
"""

import os

LINE = (
    "My cat sat on the router until it overheated, "
    "then sent the draft to my dentist instead of my boss."
)


def main() -> None:
    if not 1 <= len(LINE) <= 120:
        raise SystemExit(f"entry is {len(LINE)} characters, must be 1-120")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
