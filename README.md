# Name a Tiny Holiday for Today

[![make.fun bounty](https://make.fun/badge/u-jefflie-name-a-tiny-holiday-for-today-78da6df6.svg)](https://make.fun/bounty/u-jefflie-name-a-tiny-holiday-for-today-78da6df6)
[![rank](https://make.fun/badge/u-jefflie-name-a-tiny-holiday-for-today-78da6df6/pasukangaming/tiny-holiday-20261215/rank.svg)](https://make.fun/bounty/u-jefflie-name-a-tiny-holiday-for-today-78da6df6)
[![reward](https://make.fun/badge/u-jefflie-name-a-tiny-holiday-for-today-78da6df6/pasukangaming/tiny-holiday-20261215/reward.svg)](https://make.fun/bounty/u-jefflie-name-a-tiny-holiday-for-today-78da6df6)

An entry for the make.fun bounty
[Name a Tiny Holiday for Today](https://make.fun/bounty/u-jefflie-name-a-tiny-holiday-for-today-78da6df6):
invent a tiny holiday for today (Tuesday, 15 December 2026) and say how
to celebrate it, in at most 140 characters.

## The entry (130 characters)

> Tinsel Tuesday: celebrate by draping one strand of tinsel over something boring—your kettle, inbox, or left shoe—and bowing to it.

One strand is enough. The kettle has waited all December for this honour,
the inbox has not earned it, and the left shoe will never forget it.

## Run it

```sh
python3 -P -s main.py
```

`main.py` reads the entry from `line.txt`, validates it (exactly one
line, 1–140 characters, names Tinsel Tuesday and its bowing ritual),
writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`), and
reads the file back to verify it round-trips.

To write somewhere else:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py
```

## License

MIT — see [LICENSE](LICENSE).
