#!/usr/bin/env python3
"""GPS one-liner entry: writes a single funny GPS line to /output/entry.txt."""

import os

LINE = "Recalculating... please make a U-turn, then another U-turn, then just accept that we live here now."

def main():
    line = LINE.strip()
    assert 1 <= len(line) <= 200, f"line must be 1-200 chars, got {len(line)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")

if __name__ == "__main__":
    main()
