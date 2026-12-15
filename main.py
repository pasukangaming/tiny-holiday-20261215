"""Emit the tiny-holiday entry for Tuesday, 15 December 2026.

The holiday lives in line.txt beside this script. This program checks
that it is a single clean line inside the 140-character gate, that it
names the Tuesday holiday and its small ritual, then writes it to
entry.txt in $MAKEFUN_OUTPUT_DIR (default /output) and reads it back.
"""

import os
import sys
from pathlib import Path

MAX_CHARS = 140
REQUIRED = ("Tinsel Tuesday:", "celebrate by", "tinsel", "bowing")


def load_entry(source: Path) -> str:
    """Return the one non-empty line stored in *source*."""
    lines = [line.strip() for line in source.read_text(encoding="utf-8").splitlines()]
    lines = [line for line in lines if line]
    if len(lines) != 1:
        raise ValueError(f"expected exactly 1 non-empty line, found {len(lines)}")
    return lines[0]


def validate(entry: str) -> None:
    """Reject an entry that would miss the gate or lose the ritual."""
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars; limit is {MAX_CHARS}")
    if not entry.strip():
        raise ValueError("entry must not be only white space")
    for marker in REQUIRED:
        if marker not in entry:
            raise ValueError(f"entry is missing {marker!r}")
    if "\t" in entry or "  " in entry:
        raise ValueError("entry must be clean single-spaced text")
    if not entry.endswith("."):
        raise ValueError("entry should land as one finished sentence")
    if "left shoe" not in entry:
        raise ValueError("the ritual needs its most deserving boring object")


def main() -> int:
    here = Path(__file__).resolve().parent
    entry = load_entry(here / "line.txt")
    validate(entry)

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(entry + "\n", encoding="utf-8")

    if target.read_text(encoding="utf-8").strip() != entry:
        raise RuntimeError("read-back mismatch: entry.txt does not match line.txt")

    print(f"entry ({len(entry)}/{MAX_CHARS} chars): {entry}")
    print(f"written to {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
