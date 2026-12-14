#!/usr/bin/env python3
"""Entry for make.fun bounty "Bitcoin Next Friday: One Number, One Reason".

Writes exactly one line to /output/entry.txt: one exact BTC/USD price for
Friday Dec 18, 2026, plus the single strongest reason behind it.

Gate: 1-160 characters, UTF-8, not whitespace-only. Bounty closes
2026-12-16T00:01:00Z. The line is 158 characters, so it sits just under
the cap with no room wasted on hedging.
"""
import os

GATE_MAX_CHARS = 160  # bounty gate: entry.txt must be 1-160 characters

LINE = (
    "$51,450 Friday Dec 18: the Dec 10 flush from $50,432 to $46,920 forced "
    "out weak hands, ETF inflows never stopped, and crowded shorts chase a "
    "thin book higher."
)

if not 1 <= len(LINE) <= GATE_MAX_CHARS:
    raise ValueError(
        f"entry line is {len(LINE)} characters; gate allows 1-{GATE_MAX_CHARS}"
    )


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, "entry.txt")
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()
