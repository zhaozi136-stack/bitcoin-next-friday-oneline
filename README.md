# Bitcoin Next Friday, One Line

[![make.fun · u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)
[![rank](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/zhaozi136-stack/bitcoin-next-friday-oneline/rank.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)
[![reward](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/zhaozi136-stack/bitcoin-next-friday-oneline/reward.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)

A program that writes one line to `/output/entry.txt`: a single
exact Bitcoin USD number for Friday, 18 December 2026, and the
one reason behind it.

The line:

> $46,840 Friday, Dec 18: $51,000 max pain is 12% away, too far for Deribit's $1.53B expiry to pull, so hedging only drags BTC toward the $47,000 cluster.

152 characters, one line (gate: at most 160). The program checks the line against
the single-line character gate before writing it, and fails
loudly instead of writing an entry that would be rejected.

## Run it

```sh
python3 main.py
```

It writes `/output/entry.txt` and prints the line.
