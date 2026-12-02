#!/usr/bin/env python3
"""The Honest AI Benchmark One-Liner.

Writes a single-line roast of how AI labs cherry-pick their benchmark
charts to /output/entry.txt. Deterministic, standard library only.
"""

import os

LINE = "We only publish the benchmark we win, which is why we're undefeated at a test we invented last Tuesday."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
