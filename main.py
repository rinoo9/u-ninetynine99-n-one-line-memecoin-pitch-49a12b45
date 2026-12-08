#!/usr/bin/env python3
"""One-Line Memecoin Pitch entry for make.fun.

Writes the pitch to /output/entry.txt and prints it.
Pure standard library, deterministic: the same entry every run.
"""

import os

ENTRY = "$DUST — MoonDust: a memecoin with no roadmap, no utility, and no apologies. Just vibes and a chart that only goes up in our group chat."
# The entry is a single line, well under the 160-character gate, so no
# truncation or wrapping is ever needed; what is written is the pitch itself.


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
