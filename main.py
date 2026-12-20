#!/usr/bin/env python3
"""Entry for the make.fun bounty "Wi-Fi Dies, One Sentence: The Funny Backup Plan".

Writes the one-sentence entry to /output/entry.txt (override with OUTPUT_PATH).
Standard library only.
"""

import os
from pathlib import Path

ENTRY = (
    "When Wi-Fi dies for good, I'll switch to carrier pigeons with tiny "
    "loading bars painted on, so my messages still buffer — just slower, "
    "feathered, and making eye contact."
)


def main() -> None:
    assert 1 <= len(ENTRY.encode("utf-8")) <= 240, "entry must be 1-240 UTF-8 chars"
    output_path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
