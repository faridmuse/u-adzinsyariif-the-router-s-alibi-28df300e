#!/usr/bin/env python3
"""The Router's Alibi — writes one funny line to /output/entry.txt.

The line is the excuse a WiFi router gives for dropping the connection
at the worst possible moment, in the router's own voice.
"""

import os

LINE = "I didn't lose the signal \u2014 I heard you say 'can everyone hear me?' and I panicked."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
