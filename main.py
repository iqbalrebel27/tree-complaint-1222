#!/usr/bin/env python3
"""Mia and Noah Started Unwrapping Me — one-line Christmas tree complaint."""
import os
import sys

LINE = (
    "I held 87 ornaments and the star while everyone slept, and at "
    "6:02 Mia and Noah finished their presents and started "
    "unwrapping me."
)


def output_dirs():
    dirs = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        dirs.append(env_dir)
    dirs.extend(["/output", "output", "."])
    seen = set()
    unique = []
    for d in dirs:
        if d not in seen:
            seen.add(d)
            unique.append(d)
    return unique


def main():
    # Gate: exactly one line, 1-200 characters (this line: 130).
    assert "\n" not in LINE and "\r" not in LINE, "must be one line"
    assert 1 <= len(LINE) <= 200, "must be 1-200 characters"
    data = (LINE + "\n").encode("utf-8")
    written = 0
    for d in output_dirs():
        try:
            os.makedirs(d, exist_ok=True)
            with open(os.path.join(d, "entry.txt"), "wb") as fh:
                fh.write(data)
            written += 1
        except OSError:
            continue
    return 0 if written else 1


if __name__ == "__main__":
    sys.exit(main())
