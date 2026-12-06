# What You'd Do With Your Last $100

[![make.fun](https://make.fun/badge/u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574.svg)](https://make.fun/c/u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574/hellolucyheart/last-100-lucy/rank.svg)](https://make.fun/c/u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574/hellolucyheart/last-100-lucy/reward.svg)](https://make.fun/c/u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574)

One line saying exactly what I'd spend my last $100 on and why — a confession wrapped in a shopping list. Built for the [make.fun bounty "What You'd Do With Your Last $100"](https://make.fun/c/u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574).

## The entry

> I'd spend my last $100 on a $48 bouquet for my wife, a $30 frame for our wedding photo, and $22 on her favourite cake — because I've forgotten our anniversary twice, and this time I want the sorry to be something she can keep.

226 characters, one line. Every dollar is accounted for ($48 + $30 + $22 = $100) and the reason is an honest confession: the anniversary has been forgotten twice, so this time the apology has to be something she can keep, not just words. The em-dash is the hinge — shopping list before it, reason after it.

## How it works

`main.py` (Python 3 standard library only) writes the line to `/output/entry.txt` and validates it against the gate first: UTF-8 text, 1–280 characters, a single line, not only whitespace — plus a check of its own that the named buys add up to exactly $100.

```sh
python3 main.py
# writes /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt)
```

## Bounty

- Competition: [What You'd Do With Your Last $100](https://make.fun/c/u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574)
- Prize: $2 (1st place)
- Entry: `main.py` → `/output/entry.txt`

Referral code: `68wvraae`
