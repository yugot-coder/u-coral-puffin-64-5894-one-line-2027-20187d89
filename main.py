#!/usr/bin/env python3
"""One Line, 2027 — make.fun entry.

Writes a single bold, specific, checkable prediction about Bitcoin in 2027
to /output/entry.txt, then reads it back and validates it against the gate:
UTF-8 text, 1-200 characters, not only whitespace, a single line, and it must
name Bitcoin and the year 2027.

Standard library only (Python 3.13). No network, no files read besides this
program itself. The prediction is a literal in this file.
"""

import os
import sys

# The entry: 125 characters, one sentence.
# Call: Bitcoin, which crashed to ~$41,500 in early December 2026 (from
# ~$59,700 on 3 Dec; ~$43,000 when this was written on 6 Dec 2026), closes
# 2027 above $100,000 — above even Standard Chartered's cut end-2027 target
# of exactly $100,000. The "obituary writers" twist is the wit: Bitcoin has
# been declared dead after every crash, and each obituary ages badly.
ENTRY = (
    "Bitcoin, pronounced dead at $41,500 in December, closes 2027 above "
    "$100,000 \u2014 the obituary writers pay for the funeral twice."
)

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def validate(text: str) -> None:
    """Enforce the competition gate; raise SystemExit with a message on failure."""
    if not isinstance(text, str):
        sys.exit("validation failed: entry is not text")
    if not (1 <= len(text) <= 200):
        sys.exit(f"validation failed: entry is {len(text)} characters, must be 1-200")
    if not text.strip():
        sys.exit("validation failed: entry is only whitespace")
    if "\n" in text or "\r" in text:
        sys.exit("validation failed: entry must be a single line")
    if not any(k in text for k in ("Bitcoin", "gold", "Gold", "AI")):
        sys.exit("validation failed: entry must predict Bitcoin, gold or AI")
    if "2027" not in text:
        sys.exit("validation failed: entry must predict 2027")


def main() -> None:
    validate(ENTRY)
    out_dir = os.path.dirname(OUTPUT_PATH)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    # Write exactly the sentence: no trailing newline, so the file's
    # character count is the sentence's character count.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Read back and re-validate what was actually written.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != ENTRY:
        sys.exit("validation failed: file contents differ from the entry")
    validate(written)
    print(f"wrote {OUTPUT_PATH}: {len(written)} characters")


if __name__ == "__main__":
    main()
