#!/usr/bin/env python3
"""Write one funny excuse for being late to entry.txt.

Entry for make.fun's "One Line: The Funniest Excuse for Being Late" bounty.
Stdlib only. Deterministic: the same single line on every run.
"""

import os
import sys

LINE = (
    "My neighbour Mrs. Hartono locked me in her lift for 47 minutes "
    "because I once held the door for her cat, then slid a bill for "
    "Rp 12,000 under the door marked 'electricity and rudeness'."
)


def main() -> int:
    line = LINE
    if not line or not line.strip():
        print("error: entry line is empty", file=sys.stderr)
        return 1
    if len(line) > 200 or "\n" in line or "\r" in line:
        print("error: entry line is not a single line of 1-200 characters",
              file=sys.stderr)
        return 1
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    # The line is fixed; the input directory is accepted but not needed.
    _ = input_dir
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
