#!/usr/bin/env python3
"""Weirdest Job Title entry: one job title, 60 characters at most.

Writes the single weirdest job title we could think of to
/output/entry.txt — nothing else.
"""

import os

ENTRY = "Professional Apologizer to Angry Geese"


def main() -> None:
    # Gate self-check (mirrors the sealed scorer): UTF-8 text of
    # 1 to 60 characters, not only white space.
    assert 1 <= len(ENTRY) <= 60, "entry must be 1-60 characters"
    assert ENTRY.strip(), "entry must not be only white space"
    ENTRY.encode("utf-8")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
