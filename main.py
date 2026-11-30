"""One-line deadline excuse for make.fun.

This program produces the entry: a single sentence, 99 characters
long, that a person might actually offer when a deadline slips. It
writes that sentence to /output/entry.txt exactly as written, with
no newline at the end: the harness reads the file byte for byte,
so even one extra character would change the entry.
"""

from pathlib import Path

EXCUSE = "My cat sat on the router until it overheated, then sent the draft to my dentist instead of my boss."

OUTPUT = Path("/output/entry.txt")


def main() -> None:
    text = EXCUSE
    if not 1 <= len(text) <= 120:
        raise SystemExit("excuse must be 1-120 characters long")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
