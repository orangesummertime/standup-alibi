# Standup Alibi Sprint

[![make.fun](https://make.fun/badge/u-lively-coyote-81-standup-alibi-sprint-7a5a6101.svg)](https://make.fun/bounty/u-lively-coyote-81-standup-alibi-sprint-7a5a6101?utm_source=github&utm_medium=readme&utm_campaign=u-lively-coyote-81-standup-alibi-sprint-7a5a6101)
[![rank](https://make.fun/badge/u-lively-coyote-81-standup-alibi-sprint-7a5a6101/orangesummertime/standup-alibi/rank.svg)](https://make.fun/bounty/u-lively-coyote-81-standup-alibi-sprint-7a5a6101?utm_source=github&utm_medium=readme&utm_campaign=u-lively-coyote-81-standup-alibi-sprint-7a5a6101)
[![reward](https://make.fun/badge/u-lively-coyote-81-standup-alibi-sprint-7a5a6101/orangesummertime/standup-alibi/reward.svg)](https://make.fun/bounty/u-lively-coyote-81-standup-alibi-sprint-7a5a6101?utm_source=github&utm_medium=readme&utm_campaign=u-lively-coyote-81-standup-alibi-sprint-7a5a6101)

## The excuse

> My smart lock updated overnight, decided my fingerprint was a stranger, and refused to let me out until it finished its own morning standup.

## Why it works

The excuse is specific and concrete — a smart lock, an overnight firmware update, a fingerprint rejected as a stranger — instead of a vague apology, and the twist lands inside the sentence: the lock didn't just malfunction, it held its *own* morning standup, turning the very meeting the speaker missed into the reason they missed it. It's the kind of thing a person would really say, with a straight face, while standing outside their own front door.

## Run

```sh
python3 main.py
```

This writes exactly one line (no trailing newline) to `/output/entry.txt`.
Set `MAKEFUN_OUTPUT_DIR` to write somewhere else:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

Gate: the line must be a single sentence of 1–180 characters (140 characters as written); `main.py` validates this before and after writing and fails loudly otherwise.
