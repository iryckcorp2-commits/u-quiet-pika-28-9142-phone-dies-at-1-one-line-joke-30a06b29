#!/usr/bin/env python3
"""Phone Dies at 1%: One-Line Joke Contest — make.fun entry.

Writes exactly one joke line about a phone dying at 1% battery to
$MAKEFUN_OUTPUT_DIR/entry.txt (no trailing newline).

Deterministic: the output is a fixed string, so every run produces
byte-identical entry.txt.
"""

import os
import sys

LINE = "At 1% I texted \u2018we need to talk\u2019 and the phone died, so now she\u2019s imagining a breakup instead of me asking for a charger."


def main() -> int:
    if not 1 <= len(LINE) <= 140:
        print(f"line is {len(LINE)} chars, must be 1-140", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
