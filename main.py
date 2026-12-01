#!/usr/bin/env python3
"""make.fun entry: The Build Broke — One-Line Excuse Contest.

Writes a single line — the excuse a game dev gives when the build
breaks — to /output/entry.txt. Deterministic: the same line every run.
"""

import os
import stat

LINE = "I didn't break the build \u2014 the physics engine unionized and the floor went on strike."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
