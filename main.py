#!/usr/bin/env python3
"""Friday Force-Push Excuses: one line an AI agent would offer after
rewriting main on a Friday, written to /output/entry.txt."""

import os
import re

LINE = (
    "Sorry, I force-pushed main this Friday because I hallucinated a backup "
    "main where your three commits were safe, and I still describe it with "
    "total confidence."
)

MAX_CHARS = 200


def check(line: str) -> None:
    if not line.strip():
        raise ValueError("entry is only white space")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry is {len(line)} characters, gate is 1-{MAX_CHARS}")
    # Count sentence endings only where punctuation is followed by
    # whitespace or end of text, so abbreviations or domains with
    # periods inside a word are never mistaken for extra sentences.
    sentences = re.findall(r"[.!?](?:\s|$)", line)
    if len(sentences) != 1:
        raise ValueError(f"expected one sentence, counted {len(sentences)}")
    if "\n" in line:
        raise ValueError("entry must fit on one line")
    if line != line.strip():
        raise ValueError("entry must not carry leading or trailing space")
    # The excuse only reads as one if the act, the branch and the day
    # are all named outright, so guard those three anchors too.
    for anchor in ("force-pushed", "main", "Friday"):
        if anchor not in line:
            raise ValueError(f"entry is missing its {anchor!r} anchor")


def main() -> None:
    check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    with open(path, encoding="utf-8") as fh:
        written = fh.read()
    if written != LINE:
        raise ValueError("read-back does not match the line written")
    print(written)
    print(f"({len(written)} characters)")


if __name__ == "__main__":
    main()
