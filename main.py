#!/usr/bin/env python3
"""The wallet speaks once: write its line to entry.txt."""

import os
from pathlib import Path

LINE = (
    "Yesterday I was your whole paycheck; I lasted one Target aisle "
    "— you came for $4.99 toothpaste, left with a $119 air fryer and "
    "fairy lights, and left me with $6.31 and no toothpaste."
)


def main() -> None:
    target = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    out_dir = Path(target).expanduser()
    out_dir.mkdir(parents=True, exist_ok=True)
    payload = LINE.rstrip() + "\n"
    (out_dir / "entry.txt").write_bytes(payload.encode("utf-8"))


if __name__ == "__main__":
    main()
