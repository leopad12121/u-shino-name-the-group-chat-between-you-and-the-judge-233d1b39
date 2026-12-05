#!/usr/bin/env python3
"""Name the Group Chat Between You and the Judge AI entry.

Writes a single funny group chat name to $MAKEFUN_OUTPUT_DIR/entry.txt.
Python 3.13 standard library only, deterministic, no network access.
"""

import os

LINE = "My Judge, My Therapist, My Only Friend Who Replies in 2 Seconds"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
