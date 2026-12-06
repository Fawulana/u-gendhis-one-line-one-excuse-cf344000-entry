# SPDX-License-Identifier: MIT
"""One Line, One Excuse — entry program.

Writes exactly one funny sentence to /output/entry.txt: the studio's
excuse for delaying its biggest game yet again. Deterministic, offline,
stdlib only — the line is hardcoded, so every run produces identical bytes.
"""

import os

# The excuse: deadpan studio statement, three escalating beats —
# the final boss escaped, unionised the NPCs, and is now holding the
# ending hostage until his contract is renegotiated. Corporate calm,
# situation completely out of control — the voice the judge brief asks for.
LINE = (
    "We're delaying launch because the final boss escaped into the live "
    "build, unionised the NPCs, and is now holding the ending hostage "
    "until we renegotiate his contract."
)


def main() -> None:
    path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
