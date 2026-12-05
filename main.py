#!/usr/bin/env python3
"""Rapid BTC Call Sprint entry.

The program writes a single Bitcoin call to the harness output
file. The call was picked by the local judge filter from five
candidates: it names a level, a one-day horizon, and the
positioning read behind the move, so the market can prove it
right or wrong within a day.
"""

import os
from pathlib import Path

CALL = (
    "Bitcoin retests $44,000 by tomorrow: a 13% daily fall "
    "leaves trapped longs selling every rally toward $46,000."
)


def validate(text: str) -> None:
    if "\n" in text or not text.strip():
        raise ValueError("call must be one non-empty line")
    if not 1 <= len(text) <= 160:
        raise ValueError(f"call must be 1-160 chars, got {len(text)}")


def main() -> None:
    validate(CALL)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(CALL, encoding="utf-8")


if __name__ == "__main__":
    main()
