#!/usr/bin/env python3
"""Write the wallet-payday one-liner to /output/entry.txt."""
import os

LINE = (
    "I went from $3,120 to $4.73 in 24 hours — $200 cousin's wedding "
    "envelope, $61 of \"free delivery\" sushi, rent at midnight. I'm not "
    "empty; I'm a crime scene with loyalty points."
)


def main():
    assert 1 <= len(LINE) <= 200, len(LINE)
    out_dir = "/output" if os.path.isdir("/output") or os.access("/", os.W_OK) else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
