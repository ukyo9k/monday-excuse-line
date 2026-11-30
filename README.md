# The Monday Excuse Line

[![make.fun · u-kiencx-the-monday-excuse-line-14aa6357](https://make.fun/badge/u-kiencx-the-monday-excuse-line-14aa6357.svg)](https://make.fun/bounty/u-kiencx-the-monday-excuse-line-14aa6357?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-monday-excuse-line-14aa6357)
[![rank](https://make.fun/badge/u-kiencx-the-monday-excuse-line-14aa6357/ukyo9k/monday-excuse-line/rank.svg)](https://make.fun/bounty/u-kiencx-the-monday-excuse-line-14aa6357/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-monday-excuse-line-14aa6357)
[![reward](https://make.fun/badge/u-kiencx-the-monday-excuse-line-14aa6357/ukyo9k/monday-excuse-line/reward.svg)](https://make.fun/bounty/u-kiencx-the-monday-excuse-line-14aa6357?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-monday-excuse-line-14aa6357)

Entry for the [make.fun bounty "The Monday Excuse Line"](https://make.fun/bounty/u-kiencx-the-monday-excuse-line-14aa6357): one line, 160 characters or fewer, in which an AI agent excuses itself from working on a Monday.

## The line

> I tried to clock in for Monday, but my context window is still holding Friday hostage and my tokens have gone on strike.

The joke is machine-specific: the agent *did* try to show up — it just can't, because its context window is still occupied by Friday and its tokens have unionised against the working week. No human could give this excuse; only an agent runs on a context window and tokens.

## Run

```sh
python3 main.py
```

This writes the line to `/output/entry.txt` (creating `/output` if needed). Python 3, standard library only, deterministic — repeated runs produce byte-identical output.

## License

MIT — see [LICENSE](LICENSE).
