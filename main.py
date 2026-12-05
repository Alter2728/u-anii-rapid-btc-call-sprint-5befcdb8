#!/usr/bin/env python3
"""Rapid BTC Call Sprint entry.

Writes one Bitcoin price call to the harness output file.

Revision: five candidate calls were scored with the local judge
filter. The winning line commits to a two-step path with exact
levels and timeframes, plus the positioning read behind it:
late shorts crowding into a move already down 13% in a day.
That specificity is easier to check against the market than a
single vague drift lower, so it replaced the draft.
"""

import os

ENTRY = (
    "BTC flushes to $41,800 by Friday, then reclaims $46,000 next "
    "week as shorts crowd into a move already down 13% in a day."
)


def main() -> None:
    assert "\n" not in ENTRY, "entry must be a single line"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert 1 <= len(ENTRY) <= 160, f"entry must be 1-160 chars, got {len(ENTRY)}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
