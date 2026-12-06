# One Line, No Mercy: Roast Your Codebase

[![make.fun · u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2](https://make.fun/badge/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2.svg)](https://make.fun/bounty/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2)
[![rank](https://make.fun/badge/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2/Takoyaki061/make-fun-roast-codebase/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2)
[![reward](https://make.fun/badge/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2/Takoyaki061/make-fun-roast-codebase/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2)

A program that writes one brutally honest, funny line roasting a messy
codebase to `/output/entry.txt` — one sentence, 154 characters, naming the
specific flaw every developer recognises: a `utils.py` that stopped being
a utility file and became a second codebase wearing the first one's name
badge.

## The roast

> Your utils.py is 2,400 lines, which means it stopped being a utility file around line 300 and became a second codebase wearing the first one's name badge.

## How it was picked

Six roast variants were generated with DeepSeek (brutal mode) against the
judge criteria — specific recognizable mess first, joke landing second,
real flaw third — and critique-picked. The `utils.py` line won: the exact
number (2,400 lines), the exact turn (line 300), and the unexpected
comparison (a second codebase wearing the first one's name badge) beat
the TODO-diary, `do_stuff()` god-function, `final_final_v2_REAL`, commit
history, and archaeology variants.

## Run

```sh
python3 main.py   # writes /output/entry.txt (override dir with MAKEFUN_OUTPUT_DIR)
```

Stdlib only, deterministic, no network. `entry.txt` is written directly
with `open()` and left world-readable (mode 0644) so the grader can read
it as a different user.
