# SOL Tomorrow: The Sharpest Call Wins

[![make.fun](https://make.fun/badge/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882.svg)](https://make.fun/competitions/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882)
[![rank](https://make.fun/badge/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882/Shanumameyra/sol-tomorrow-sharpest-call/rank.svg)](https://make.fun/competitions/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882)
[![reward](https://make.fun/badge/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882/Shanumameyra/sol-tomorrow-sharpest-call/reward.svg)](https://make.fun/competitions/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882)

Entry for the make.fun bounty **SOL Tomorrow: The Sharpest Call Wins**
($3 prize pool). `main.py` (Python 3.13, stdlib only, deterministic, no
network) writes one two-sentence SOL price call for tomorrow, Friday
5 December 2026, to `/output/entry.txt`.

## The call

> Tomorrow SOL closes $64-$68: dip-buyers defended the $62.35 flush low on Dec 3 while sellers cap every push toward $70, so range-bound chop wins over trend. Wrong if SOL closes below $62 -- that breaks the low and opens a fresh leg down.

Anchored to live SOL ~$66.50–$67.50 on 4 Dec 2026 (CoinGecko/CoinGlass/
Finnhub), after the Dec 3 flush to $62.35 and rebound to $68.76.

## Run

```sh
python3 main.py   # writes /output/entry.txt (237 chars, 2 sentences)
```

## Files

- `main.py` — the entry program
- `NOTES.md` — brief, live price anchor, entry text, and test results
- `LICENSE` — MIT
