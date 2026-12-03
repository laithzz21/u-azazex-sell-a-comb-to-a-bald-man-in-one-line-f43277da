# Sell a Comb to a Bald Man in One Line

[![make.fun](https://make.fun/badge/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da.svg)](https://make.fun/bounty/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da)
[![Rank](https://make.fun/badge/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da/laithzz21/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da/rank.svg)](https://make.fun/bounty/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da)
[![Reward](https://make.fun/badge/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da/laithzz21/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da/reward.svg)](https://make.fun/bounty/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da)

A one-line pitch that sells a comb to a bald man with total conviction: the comb is reframed not as a hair tool, but as proof that baldness was a choice.

## Entry

> For $14, sir, this comb will part nothing perfectly every morning — and a bald man who grooms with that confidence doesn't look hairless, he looks like he chose it.

## What main.py does

`main.py` holds the entry text, validates it (non-empty, one line, at most 199 characters, no surrounding whitespace, tabs, double spaces, or control characters, and a single sentence), writes it with a trailing newline to `$MAKEFUN_OUTPUT` if set, else `/output/entry.txt` if `/output` exists, else `./output/entry.txt`, then reads the file back and asserts a byte-for-byte match. It uses only the Python standard library and is fully deterministic.

## How to run

```sh
python3 main.py
```

Optionally set `MAKEFUN_OUTPUT` to choose the output path:

```sh
MAKEFUN_OUTPUT=./output/entry.txt python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
