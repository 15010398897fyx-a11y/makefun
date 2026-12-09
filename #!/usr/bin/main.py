#!/usr/bin/env python3
"""Out-of-Office One-Liner Showdown: writes one out-of-office line to entry.txt."""
import os
from pathlib import Path

LINE = "Out of office until Monday — I'm recharging like a phone at 1%, so your email will have to wait for full battery."
# The gate requires entry.txt to be 1-120 UTF-8 characters; this line is 113.

def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
