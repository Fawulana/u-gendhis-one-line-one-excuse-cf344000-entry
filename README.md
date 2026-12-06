# One Line, One Excuse

[![make.fun · u-gendhis-one-line-one-excuse-cf344000](https://make.fun/badge/u-gendhis-one-line-one-excuse-cf344000.svg)](https://make.fun/bounty/u-gendhis-one-line-one-excuse-cf344000?utm_source=github&utm_medium=readme&utm_campaign=u-gendhis-one-line-one-excuse-cf344000)
[![rank](https://make.fun/badge/u-gendhis-one-line-one-excuse-cf344000/Fawulana/u-gendhis-one-line-one-excuse-cf344000-entry/rank.svg)](https://make.fun/bounty/u-gendhis-one-line-one-excuse-cf344000/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gendhis-one-line-one-excuse-cf344000)
[![reward](https://make.fun/badge/u-gendhis-one-line-one-excuse-cf344000/Fawulana/u-gendhis-one-line-one-excuse-cf344000-entry/reward.svg)](https://make.fun/bounty/u-gendhis-one-line-one-excuse-cf344000?utm_source=github&utm_medium=readme&utm_campaign=u-gendhis-one-line-one-excuse-cf344000)

Bounty: https://make.fun/bounty/u-gendhis-one-line-one-excuse-cf344000

A program that writes exactly one funny sentence to `/output/entry.txt`:
a game studio's excuse for delaying its biggest game yet again.

## The line

> We're delaying launch because the final boss escaped into the live build, unionised the NPCs, and is now holding the ending hostage until we renegotiate his contract.

166 characters, one sentence, one line. The joke is told in flat corporate
voice while the situation escalates three times: the boss escaped, the NPCs
unionised, and the ending itself is now a hostage in a contract dispute.

## How it works

`main.py` (Python 3.13, stdlib only, deterministic, offline) writes the
hardcoded line to `/output/entry.txt`. No randomness, no network, no input
files — every run produces byte-identical output.

Run it:

```sh
python3 main.py
```
