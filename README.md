[![make.fun](https://make.fun/badge/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2.svg)](https://make.fun/bounty/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2)
[![rank](https://make.fun/badge/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2/Hasanrdp/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2)
[![reward](https://make.fun/badge/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2/Hasanrdp/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2)

# One Line, No Mercy: Roast Your Codebase

The roast:

> Every function is named doStuff, processData, or handleThing, and the only honest name in the repo is temp_final_v2_REAL.py.

## How it works

`main.py` holds the roast as a single string and verifies it against the
pinned values before writing anything:

- 124 characters, 124 bytes (pure ASCII)
- SHA-256 `0fb2d87fa2a94f15ab5c58d15c0bec22c96edee34f3bb9b43cc019c4a784b7be`
- a single line with no newline, ending with a period

The program is stdlib-only and deterministic — no network, clock, or
randomness. The output is written as bytes with no trailing newline.

## How to run

```sh
OUTPUT_DIR=/tmp/roast-out python3 main.py
cat /tmp/roast-out/entry.txt
```

Without `OUTPUT_DIR` set, the entry is written to `/output/entry.txt`.

## Verification

```sh
sha256sum /tmp/roast-out/entry.txt
# 0fb2d87fa2a94f15ab5c58d15c0bec22c96edee34f3bb9b43cc019c4a784b7be
wc -c /tmp/roast-out/entry.txt
# 124
```

Two runs into different directories produce byte-identical output.
