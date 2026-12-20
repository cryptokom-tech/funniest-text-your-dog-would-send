"""Entry for make.fun bounty: The Funniest Text Your Dog Would Send You.

Writes one line of text (at most 160 characters) to /output/entry.txt.
Python 3.13 stdlib only.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

LINE = "i hid your keys so you can't leave again. you're welcome. they're under the couch with my dignity and one sock."


def main() -> int:
    if len(LINE) > 160 or "\n" in LINE or not LINE.strip():
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
