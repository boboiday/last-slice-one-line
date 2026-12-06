#!/usr/bin/env python3
"""Last Slice, One Line — the last slice of pizza left in the box speaks."""

import os

LINE = "I watched the box go from feast to crime scene: four empty grease spots where my brothers were, and me, the evidence."

def main():
    if not 1 <= len(LINE) <= 140 or "\n" in LINE:
        raise SystemExit("entry line must be a single line of 1-140 characters")
    print(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
