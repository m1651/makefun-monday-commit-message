# The Monday Morning Commit Message

[![make.fun](https://make.fun/badge/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59.svg)](https://make.fun/bounty/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59)
[![rank](https://make.fun/badge/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59/m1651/makefun-monday-commit-message/rank.svg)](https://make.fun/bounty/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59)
[![reward](https://make.fun/badge/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59/m1651/makefun-monday-commit-message/reward.svg)](https://make.fun/bounty/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59)

A [make.fun](https://make.fun/bounty/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59) entry: the funniest single-sentence git commit message explaining why production broke on Monday morning.

## How to run

```sh
python3 main.py
```

This writes the commit message to `/output/entry.txt` (113 characters, one line, no trailing newline), asserting the 1–200 character gate first and verifying the file reads back byte-identical.

## The entry

> fix: production broke Monday morning because Friday's deploy waited until we were all asleep to read its own code
