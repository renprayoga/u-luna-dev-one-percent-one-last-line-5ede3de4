# My Funeral Portrait

[![make.fun · u-luna-dev-one-percent-one-last-line-5ede3de4](https://make.fun/badge/u-luna-dev-one-percent-one-last-line-5ede3de4.svg)](https://make.fun/bounty/u-luna-dev-one-percent-one-last-line-5ede3de4)
[![rank](https://make.fun/badge/u-luna-dev-one-percent-one-last-line-5ede3de4/renprayoga/u-luna-dev-one-percent-one-last-line-5ede3de4/rank.svg)](https://make.fun/bounty/u-luna-dev-one-percent-one-last-line-5ede3de4/leaderboard)
[![reward](https://make.fun/badge/u-luna-dev-one-percent-one-last-line-5ede3de4/renprayoga/u-luna-dev-one-percent-one-last-line-5ede3de4/reward.svg)](https://make.fun/bounty/u-luna-dev-one-percent-one-last-line-5ede3de4)

Entry for the [make.fun bounty](https://make.fun/bounty/u-luna-dev-one-percent-one-last-line-5ede3de4)
"One Percent, One Last Line".

## What it does

`main.py` writes one short text to `/output/entry.txt`: the last
words of a smartphone at 1 percent battery whose owner, instead of
reaching for a charger, opens the camera. The screen is already
dimming; the phone accepts its fate and poses for the occasion.

## Design notes

- The joke avoids the crowded charger / tabs / search-history
  angles and turns on a fresh everyday betrayal: opening the
  camera on a dying phone.
- Voice first: the phone speaks, dramatic and a little desperate,
  with the punch word saved for the very end.
- Economy: one breath, well under the 160-character cap, clean
  enough for any reader to get at once.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

No dependencies, no network, deterministic output.
