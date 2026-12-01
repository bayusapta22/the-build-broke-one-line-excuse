#!/usr/bin/env python3
"""make.fun entry: The Build Broke — One-Line Excuse Contest.

Writes a single line — the excuse a game dev gives when the build
breaks — to /output/entry.txt. Deterministic: the same line every run.
"""

import os
import stat

LINE = "I didn't break the build \u2014 the physics engine unionized and the floor went on strike."


def validate_line(line: str) -> None:
    """Reject anything the scorer's gate would reject, before writing.

    The entry must be a single line of 1-200 characters that is not
    blank: it has to carry at least one non-whitespace character, and
    it has to survive a UTF-8 round trip unchanged.
    """
    if not isinstance(line, str):
        raise TypeError("entry line must be text")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry line must be 1-200 characters, got {len(line)}")
    if not line.strip():
        raise ValueError("entry line must contain non-whitespace text")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    line.encode("utf-8").decode("utf-8")


def main() -> None:
    validate_line(LINE)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
