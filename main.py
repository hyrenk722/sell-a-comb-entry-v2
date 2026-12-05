#!/usr/bin/env python3
"""Entry: "The Chin Comb-Over".

A one-line sales pitch built for the make.fun competition
"Sell a Comb to a Bald Man in One Line". Running this program
emits the pitch on stdout and, when an /output directory is
present, also stores it as /output/entry.txt for the gate.
"""

import sys
from pathlib import Path

# The pitch is assembled from two halves so the turn in the
# middle -- the moment the comb-over relocates to the chin --
# stays easy to spot when reading the source.
OPENER = "Every man deserves a comb-over. "
PITCH = OPENER + "Yours grows on your chin—give it this comb."

OUTPUT_DIR = Path("/output")
ENTRY_NAME = "entry.txt"


def emit(text: str) -> None:
    """Send the pitch to stdout and, if possible, to the gate file."""
    sys.stdout.write(text + "\n")
    sys.stdout.flush()
    if OUTPUT_DIR.is_dir():
        target = OUTPUT_DIR / ENTRY_NAME
        try:
            target.write_text(text + "\n", encoding="utf-8")
        except OSError:
            # The gate file is a side channel: a storage problem
            # there must never crash the pitch itself.
            pass


def main() -> int:
    emit(PITCH)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
