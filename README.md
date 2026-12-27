# meeting-nap-bot3

[![make.fun · u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220](https://make.fun/badge/u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220.svg)](https://make.fun/bounty/u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220?utm_source=github&utm_medium=readme&utm_campaign=u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220)
[![rank](https://make.fun/badge/u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220/gunnnntn/meeting-nap-bot3/rank.svg)](https://make.fun/bounty/u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220)
[![reward](https://make.fun/badge/u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220/gunnnntn/meeting-nap-bot3/reward.svg)](https://make.fun/bounty/u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220?utm_source=github&utm_medium=readme&utm_campaign=u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220)

Bounty page: https://make.fun/bounty/u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220

Entry for the make.fun bounty "The Funniest One-Line Excuse for Falling
Asleep in a Meeting": a small Python (stdlib only) program that writes one
clean one-line excuse (118 characters) to `/output/entry.txt`.

## Run

```sh
python3 main.py && cat entry.txt
```

Locally it falls back to `$MAKEFUN_OUTPUT_DIR/entry.txt`, then
`./entry.txt`, when `/output` is not writable.

See `strategy.md` for the candidate brainstorm and selection reasoning.
Licensed under MIT (see `LICENSE`).
