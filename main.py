#!/usr/bin/env python3
"""The Printer Apology — make.fun bounty entry.

Writes one line to /output/entry.txt: an apology note from an office
printer to the people who keep jamming its paper, feeding it cheap
paper and swearing at it. The line is fixed and deterministic: the
same text is written on every run, so the entry the judge reads is
exactly the entry tested here.

Entry (106 characters, limit 120):
    Sorry I jammed on page one. You load me with damp discount paper,
    then swear at me like I chose this life.
"""

import os

ENTRY = (
    "Sorry I jammed on page one. You load me with damp discount paper, "
    "then swear at me like I chose this life."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    if not 1 <= len(ENTRY) <= 120:
        raise SystemExit(f"entry is {len(ENTRY)} characters, must be 1-120")
    if not ENTRY.strip():
        raise SystemExit("entry must not be only white space")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY:
        raise SystemExit("read-back mismatch: /output/entry.txt != ENTRY")
    print(ENTRY)
    print(f"({len(ENTRY)} characters -> {OUTPUT_PATH})")


if __name__ == "__main__":
    main()
