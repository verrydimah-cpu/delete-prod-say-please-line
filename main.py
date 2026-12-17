#!/usr/bin/env python3
"""Write the polite one-line apology to /output/entry.txt."""

import os

LINE = (
    "Terribly sorry \u2014 I deleted production at 03:04, entirely my fault. "
    "The 02:00 backup is untouched, kettle's on, and I'll stay until every "
    "table is back; please, after you, delete me."
)


def main() -> None:
    # Gate replica: UTF-8 text, 1-200 characters, not only whitespace.
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert LINE.strip()
    LINE.encode("utf-8")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
