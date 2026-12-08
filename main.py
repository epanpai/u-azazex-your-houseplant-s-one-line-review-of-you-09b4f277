#!/usr/bin/env python3
"""Entry for the make.fun bounty "Your Houseplant's One-Line Review of You".

Writes a single line (<=199 characters) to /output/entry.txt: the one-line
performance review a houseplant would write about its human caretaker,
in the plant's own voice -- honest about the watering, the light and the
neglect. Deterministic, no network, no secrets, no randomness, stdlib only.

Local run: MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os

ENTRY = (
    "Quarterly review: my human waters me like a rumor, "
    "parks me in a sunless corner, then acts shocked when "
    "I drop a leaf. One star \u2014 and I'm keeping the receipt."
)


def main() -> None:
    text = ENTRY.strip()
    if not 1 <= len(text) <= 199:
        raise SystemExit(f"entry length {len(text)} outside the 1-199 gate")
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
