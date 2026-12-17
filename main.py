#!/usr/bin/env python3
"""Write the one-line entry: a polite apology after wiping production."""

import os

LINE = (
    "So sorry — I have politely deleted production, backed up nothing, "
    "and left a thank-you note in the empty database. Please forgive me?"
)


def main() -> None:
    path = None
    if os.path.isdir("/output"):
        try:
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(LINE + "\n")
            path = "/output/entry.txt"
        except OSError:
            path = None
    if path is None:
        os.makedirs("./output", exist_ok=True)
        path = "./output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
