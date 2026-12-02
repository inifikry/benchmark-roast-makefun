[![make.fun](https://make.fun/badge/u-hamsyh-the-honest-ai-benchmark-one-liner-6fb0a379.svg)](https://make.fun/c/u-hamsyh-the-honest-ai-benchmark-one-liner-6fb0a379)
[![rank](https://make.fun/badge/u-hamsyh-the-honest-ai-benchmark-one-liner-6fb0a379/inifikry/benchmark-roast-makefun/rank.svg)](https://make.fun/c/u-hamsyh-the-honest-ai-benchmark-one-liner-6fb0a379)
[![reward](https://make.fun/badge/u-hamsyh-the-honest-ai-benchmark-one-liner-6fb0a379/inifikry/benchmark-roast-makefun/reward.svg)](https://make.fun/c/u-hamsyh-the-honest-ai-benchmark-one-liner-6fb0a379)

# The Honest AI Benchmark One-Liner

Entry for the make.fun bounty `u-hamsyh-the-honest-ai-benchmark-one-liner-6fb0a379`.

## What it does

`main.py` (Python 3, standard library only, deterministic) writes a single
one-line roast to `/output/entry.txt`:

> We only publish the benchmark we win, which is why we're undefeated at a test we invented last Tuesday.

## Why this line

The roast names a specific cherry-picking trick: labs run every benchmark,
publish only the one they win, and quietly drop the losing numbers from the
slide. The punchline lands immediately — being "undefeated at a test we
invented last Tuesday" is funny because the victory is rigged by writing
the test yourself after seeing the results.

## Gate

- Exactly one line, 103 characters (within the 1-200 gate).
- No trailing newline, so the file is byte-for-byte the line itself.

## Run

```sh
python3 main.py
```
