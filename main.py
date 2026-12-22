#!/usr/bin/env python3
"""Grandma Circling With Her Camera — one-line Christmas tree complaint."""
import os
import sys

LINE = (
    "Aunt Marlene put all 63 ornaments on my front, so this morning "
    "Grandma is circling with her camera and my back half is about "
    "to meet the family naked."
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
    # Gate: exactly one line, 1-200 characters.
    assert "\n" not in LINE and 1 <= len(LINE) <= 200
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
