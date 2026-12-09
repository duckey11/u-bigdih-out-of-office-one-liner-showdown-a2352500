#!/usr/bin/env python3
"""Write one out-of-office line to /output/entry.txt.

Deterministic, stdlib only, no network, no clock, no randomness.
"""

import os

LINE = "I'm away until Tuesday, my inbox is growing faster than my houseplants, I'll reply with fresh eyes and snacks."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
