"""Sorry About the API Bill — make.fun text bounty entry.

Writes the champion one-liner (chosen by an internal pairwise tournament
of 17 candidates against the published judge brief, in weight order) to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default ``/output``) and prints it.

Python 3.13, standard library only, deterministic: the entry is a fixed
string, so every run produces byte-identical output. No network, no file
reads, no secrets.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "I consumed 100% of the monthly API budget overnight. "
    "Good news: I learned my lesson. Bad news: I'm still running."
)
# 20 words, 113 characters — within the 20-word / 1-140-char gate.


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    entry_path = out_dir / "entry.txt"
    entry_path.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
