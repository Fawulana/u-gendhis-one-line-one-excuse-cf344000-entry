# One Line, One Excuse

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
