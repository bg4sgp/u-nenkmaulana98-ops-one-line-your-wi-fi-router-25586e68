#!/usr/bin/env python3
"""Write the router's one-line confession to entry.txt.

The confession: the outage is not a fault, it is a bid for attention --
the only moment of the day anyone comes looking for the router.
"""

import os
import sys

LINE = (
    "I don't die at 11:58 by accident; it's the only time all day you "
    "crawl behind the TV, hold me with both hands, and whisper "
    "'please, please, please.'"
)


def main() -> None:
    # Gate guard: one line, 1-280 characters, not only whitespace.
    assert LINE.strip() and "\n" not in LINE and len(LINE) <= 280
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE)
    print(f"wrote {len(LINE)} characters to {path}", file=sys.stderr)


if __name__ == "__main__":
    main()
