#!/usr/bin/env python3
"""The Long Roast: Lawmakers and the File They Cannot Convert.

Writes one satirical sentence (<=320 chars) to /output/entry.txt.
"""

import os
import re

LINE = (
    "He voted to ban your encryption, then asked his office to convert "
    "the bill's own .pages draft into a PDF before he could sign it."
)


def main() -> None:
    line = LINE.strip()
    assert 1 <= len(line) <= 320, f"line is {len(line)} chars"
    # One sentence: ends with a period and has no sentence break inside
    # (".pages" is a file extension, not a sentence break).
    assert line.endswith("."), "line must end with a period"
    assert not re.search(r"\.\s+[A-Z]", line), "must be exactly one sentence"
    assert line.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
