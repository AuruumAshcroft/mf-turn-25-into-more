#!/usr/bin/env python3
"""Turn $25 Into More in 7 Days: One Line — make.fun entry.

Writes one concrete, checkable plan for turning $25 into more money
within 7 days to /output/entry.txt.

Judge criteria (in order): (1) a lawful route a stranger can follow
step by step, (2) concreteness — what is bought/sold, at what price,
how the $25 is split, (3) plausible numbers with a checkable target,
(4) speed — first step starts within a day, with a fallback if it
does not pay, (5) compression — no filler.

Gate (sealed scorer): /output/entry.txt must be UTF-8 text of 1-240
characters, not whitespace-only. This program enforces the same gate
before writing, so a bad entry fails loudly instead of silently.
"""
import os

ENTRY = (
    "Spend $25 on five $5 thrift-store jackets, list each at $18 on "
    "Facebook Marketplace today; sell three by day 7 for $54. "
    "If nothing sells in 48 hours, cut to $12 and relist."
)


def main():
    text = ENTRY.strip()
    if not (1 <= len(text) <= 240):
        raise SystemExit(f"entry length {len(text)} outside 1-240 chars")
    if not text.strip():
        raise SystemExit("entry is whitespace-only")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
