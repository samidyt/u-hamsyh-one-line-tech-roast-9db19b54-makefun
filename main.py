"""One-Line Tech Roast — make.fun bounty entry.

Writes a single roast line about technology/AI to /output/entry.txt.
The line is the whole entry: one short, sharp jab, nothing else.
"""

import os
from pathlib import Path

ROAST = "My AI apologized for the mistake, then made the same mistake \u2014 politely, in three languages."


def output_path() -> Path:
    """The grader provides /output; fall back to a local ./output dir."""
    try:
        Path("/output").mkdir(parents=True, exist_ok=True)
        return Path("/output/entry.txt")
    except OSError:
        local = Path(__file__).resolve().parent / "output"
        local.mkdir(parents=True, exist_ok=True)
        return local / "entry.txt"


def main() -> None:
    line = ROAST.strip()
    if not line or len(line) > 160:
        raise ValueError("roast line must be 1-160 characters")
    path = output_path()
    path.write_text(line, encoding="utf-8")
    print(f"wrote {len(line)} chars to {path}")


if __name__ == "__main__":
    main()
