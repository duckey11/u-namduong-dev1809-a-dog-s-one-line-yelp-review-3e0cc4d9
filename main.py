#!/usr/bin/env python3
"""A Dog's One-Line Yelp Review.

Writes a single one-star Yelp review, written by a dog about the
household vacuum cleaner, to /output/entry.txt (or $ENTRY_OUTPUT_DIR).

Deterministic, standard library only.
"""

import os

ENTRY = (
    "One star. The vacuum sniffed out my favorite sock, my spare sock, "
    "and the squeaky toy I hid under the sofa, devoured all three, got praised "
    "for cleaning, and somehow I am the mess."
)


def main() -> None:
    text = ENTRY.strip()
    if not text or "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single non-empty line")
    if not 1 <= len(text) <= 200:
        raise SystemExit("entry must be 1-200 characters")
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
