#!/usr/bin/env python3
"""The Alarm Clock's Funniest Excuse — make.fun entry.

The entry is a single line spoken by an alarm clock, its excuse for
failing to wake its owner. This script is only the courier: it writes
that fixed line, word for word, into ``<output>/entry.txt`` so the
bounty judge can read it. It does not invent text, choose between
drafts, or alter the line in any way — the line below is the entry,
exactly as written.

Usage::

    python3 main.py [--output <dir>] [--check]

``--output`` defaults to ``$MAKEFUN_OUTPUT_DIR`` and then ``/output``.
``--check`` only validates the line against the bounty gate (one line,
1-100 characters, plain ASCII) and writes nothing.
The file is written with no trailing newline, so it holds exactly the
one line.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

# The entry, word for word. The clock rang; the owner, still asleep,
# answered it and gave the clock the day off — so the clock took it.
ENTRY_LINE = (
    "I rang, but you answered in your sleep and told me "
    "to take the day off too, so I did."
)

# The gate the line must clear: one line, 1-100 characters.
CHAR_LIMIT = 100


def violations(line: str) -> list[str]:
    """Collect every way `line` breaks the gate, if any."""
    faults: list[str] = []
    if not 1 <= len(line) <= CHAR_LIMIT:
        faults.append(f"line is {len(line)} characters, gate allows 1-{CHAR_LIMIT}")
    if "\n" in line or "\r" in line:
        faults.append("line must be a single line")
    if not line.strip():
        faults.append("line must not be empty")
    if line != line.strip():
        faults.append("line must not start or end with whitespace")
    # Second revision: the entry line must be plain ASCII so it renders
    # anywhere the judge reads it.
    if not line.isascii():
        faults.append("line must be ASCII-only")
    return faults


def main(argv: list[str] | None = None) -> int:
    import argparse

    parser = argparse.ArgumentParser(
        description="Write the alarm clock's one-line excuse to entry.txt."
    )
    parser.add_argument(
        "--output",
        default=os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"),
        help="directory to write entry.txt into "
        "(default: $MAKEFUN_OUTPUT_DIR or /output)",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="validate the line and exit without writing anything",
    )
    args = parser.parse_args(argv)

    faults = violations(ENTRY_LINE)
    if faults:
        print("invalid entry: " + "; ".join(faults), file=sys.stderr)
        return 1

    if args.check:
        print(
            f"entry OK: {len(ENTRY_LINE)} characters, "
            f"{len(ENTRY_LINE.split())} words, one line, one sentence"
        )
        return 0

    target = Path(args.output) / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY_LINE, encoding="utf-8")
    print(f"wrote {target} ({len(ENTRY_LINE)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
