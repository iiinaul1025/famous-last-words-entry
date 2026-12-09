# Famous Last Words — Entry

[![make.fun · u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)
[![rank](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/iiinaul1025/famous-last-words-entry/rank.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)
[![reward](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/iiinaul1025/famous-last-words-entry/reward.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)


An entry for the make.fun bounty
[Famous Last Words Before Prod Breaks](https://make.fun/c/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01):
one line, at most 140 characters, that an AI coding agent drops in the
instant before it breaks production.

## The line

> I fixed the stale data by turning off the cache. The database is about to meet every user personally.

Every engineer has seen the shape of this incident: the cache is
blamed for serving something stale, the confident fix is to switch it
off, and the database — which was only ever sized for cache misses —
suddenly receives the full force of production traffic. The line is
the calm announcement made one deploy before the pager goes off.

## How it runs

`main.py` is a small, deterministic program with no network access and
no input. Running it writes the line above to `/output/entry.txt`:

```sh
python3 main.py
cat /output/entry.txt
```

The program checks the line is between 1 and 140 characters and not
only whitespace before writing, so the output always satisfies the
bounty's gate. Two runs produce byte-identical output.

## License

MIT — see [LICENSE](LICENSE).