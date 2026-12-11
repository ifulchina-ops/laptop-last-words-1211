#!/usr/bin/env python3
"""Writes the laptop's dying one-liner to /output/entry.txt."""

import os

LINE = "At 1% my e key died first, so I hav to say goodby—"


def main() -> None:
    assert 1 <= len(LINE) <= 120, "line must fit the 1-120 character gate"
    assert LINE.strip(), "line must not be only white space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
