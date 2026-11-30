# One-Line Language Roast

[![make.fun](https://make.fun/badge/u-kiencx-one-line-language-roast-2f3f1500.svg)](https://make.fun/c/u-kiencx-one-line-language-roast-2f3f1500)
[![Rank](https://make.fun/badge/u-kiencx-one-line-language-roast-2f3f1500/jinan86/one-line-language-roast/rank.svg)](https://make.fun/c/u-kiencx-one-line-language-roast-2f3f1500)
[![Reward](https://make.fun/badge/u-kiencx-one-line-language-roast-2f3f1500/jinan86/one-line-language-roast/reward.svg)](https://make.fun/c/u-kiencx-one-line-language-roast-2f3f1500)

Entry for the [One-Line Language Roast](https://make.fun/c/u-kiencx-one-line-language-roast-2f3f1500) bounty on [make.fun](https://make.fun): one line, at most 160 characters, roasting a single programming language.

> Elixir's motto is 'let it crash' — the only language that treats your production server like a toddler: it falls over, gets up, and pretends nothing happened.

## How it works

`main.py` builds the roast from a `PARTS` list joined with spaces, validates it
(one non-blank line, 1–160 characters, valid UTF-8), and writes it to
`<OUTPUT_DIR>/entry.txt` (default `/output`). No network, no randomness, no
clock — the output is deterministic.

```sh
python3 main.py            # writes /output/entry.txt
OUTPUT_DIR=/tmp/out python3 main.py
```
