#!/usr/bin/env python3
"""Write one bold crypto-and-AI prediction for 2027 to entry.txt.

Deterministic, stdlib only, no network, no randomness, no input files.

Final line (v2, revised from v1 — see README.md for the duel and the
revision pass):
  In 2027, an AI agent will earn its first $1 million in crypto and
  spend it all without a human ever approving a single transaction.
"""

import os

LINE = (
    "In 2027, an AI agent will earn its first $1 million in crypto and "
    "spend it all without a human ever approving a single transaction."
)

# Bounty limit: the prediction must be a single line of 1-200 characters.
MAX_LINE_LEN = 200


def main():
    """Validate the line and write it to $MAKEFUN_OUTPUT_DIR/entry.txt."""
    text = LINE.strip()
    if not text:
        raise ValueError("entry line must not be empty or whitespace only")
    if "\n" in text or "\r" in text:
        raise ValueError("entry line must be a single line")
    if not 1 <= len(text) <= MAX_LINE_LEN:
        raise ValueError(f"entry line must be 1-{MAX_LINE_LEN} characters")
    text.encode("utf-8")  # raises if not valid UTF-8

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")
    os.chmod(path, 0o644)
    # Read back and verify what landed on disk matches the validated line.
    with open(path, "r", encoding="utf-8", newline="") as fh:
        written = fh.read()
    if written != text + "\n":
        raise ValueError("read-back mismatch: entry.txt does not match the validated line")


if __name__ == "__main__":
    main()
