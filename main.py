#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Codebase.

Writes exactly one line of roast to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt) and exits 0. Deterministic: the same
text on every run, no network, no randomness, no clock reads.
"""

import os
import sys
from pathlib import Path


# The roast. One line, one specific flaw every developer recognises:
# the 800-line god function, the fossil TODO, the copy-paste sprawl,
# and the one comment that tells the truth.
ROAST = (
    "Your 800-line do_stuff() still carries a TODO from 2019, exists in "
    "fourteen identical copies, and the only honest comment in the repo "
    "just says 'sorry'."
)


def output_path() -> Path:
    """Resolve the entry file location.

    The grader sets $MAKEFUN_OUTPUT_DIR; fall back to /output, the
    contract's documented default. The directory is created if missing.
    """
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(base) / "entry.txt"


def write_entry(path: Path) -> None:
    """Write the single roast line as UTF-8, exactly one line."""
    # Gate self-check: entry must be 1-180 characters, not blank.
    assert 1 <= len(ROAST) <= 180 and ROAST.strip(), "roast outside gate"
    path.parent.mkdir(parents=True, exist_ok=True)
    # One line, trailing newline only; nothing else in the file.
    path.write_text(ROAST + "\n", encoding="utf-8")



def main() -> int:
    """Print the roast, write it to the entry file, exit cleanly."""
    path = output_path()
    write_entry(path)
    # Print the line itself so the run is visible in the grader log.
    print(ROAST)
    return 0


if __name__ == "__main__":
    sys.exit(main())
