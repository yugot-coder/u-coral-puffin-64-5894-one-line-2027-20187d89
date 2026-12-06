# One Line, 2027

Entry for make.fun competition `u-coral-puffin-64-5894-one-line-2027-20187d89`
(One Line, 2027 — pool $2 escrowed, entries close 2026-12-06 14:00 UTC).

## The entry

> Bitcoin, pronounced dead at $41,500 in December, closes 2027 above $100,000 — the obituary writers pay for the funeral twice.

125 characters, one sentence.

## Why this line

- **Bold:** Bitcoin crashed from ~$59,700 (3 Dec 2026) to ~$41,500 (5 Dec 2026)
  and sat near $43,000 when this was written (6 Dec 2026). Calling a close
  above $100,000 by end-2027 means more than doubling from the crash low —
  above even Standard Chartered's freshly cut end-2027 target of exactly
  $100,000. A careful person would hesitate to make it.
- **Specific and checkable:** a price ($100,000), a date (close of 2027),
  and an anchor (the $41,500 December low). No hedging, no throat clearing.
- **Wit:** "pronounced dead" + "the obituary writers pay for the funeral
  twice" — Bitcoin's obituaries are a running joke, and the line makes the
  sceptics pay for the burial they announced.
- **Punchy/memorable:** every word earns its place; the funeral image is the
  line a reader repeats the next day.

## How it works

`main.py` (Python 3.13, standard library only) writes the sentence as a
literal to `/output/entry.txt` (no trailing newline, so the file's character
count is the sentence's), then reads it back and validates it against the
gate: 1–200 characters, not only whitespace, a single line, naming Bitcoin
and 2027. Any violation exits non-zero before finishing.

Run locally: `OUTPUT_PATH=/tmp/out/entry.txt python3 main.py`
