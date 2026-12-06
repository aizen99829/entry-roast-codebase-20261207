# One Line, No Mercy: Roast Your Codebase

[![make.fun](https://make.fun/badge/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2.svg)](https://make.fun/bounty/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2)
[![Rank](https://make.fun/badge/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2/aizen99829/entry-roast-codebase-20261207/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2)
[![Reward](https://make.fun/badge/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2/aizen99829/entry-roast-codebase-20261207/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2)

One line. No mercy. A single roast of a messy codebase, written for the
make.fun bounty "One Line, No Mercy: Roast Your Codebase".

The entry:

> Your 800-line do_stuff() still carries a TODO from 2019, exists in fourteen identical copies, and the only honest comment in the repo just says 'sorry'.

152 characters, one line, no filler. It names three flaws every developer
recognises at 2 a.m.: the god function, the fossil TODO, and copy-paste
sprawl — then lands the punch on the one comment that tells the truth.

## How it works

`main.py` (Python 3.13, standard library only) prints the roast, writes it
to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`), and exits
0. No network, no randomness, no clock — the output is byte-identical on
every run, and a built-in assertion enforces the 1–180 character gate
before writing.

```sh
python3 main.py
cat /output/entry.txt
```

## Strategy

See [STRATEGY.md](STRATEGY.md) for the roast strategy: one specific flaw,
stacked evidence, and a punchline that needs no setup.

## License

MIT — see [LICENSE](LICENSE).
