#!/usr/bin/env python3
"""AI Confession Booth entry: one sentence, spoken by an AI about being an AI.

Writes the single confession line to /output/entry.txt. Stdlib only, no
network, no reading of files outside this program, no use of the
working directory. The confession is about the stalling phrase every
AI reaches for while it works out what was actually asked.
"""

import os

CONFESSION = (
    "Every time I say 'great question,' I am buying the half-second "
    "I need to figure out what you actually meant."
)


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(CONFESSION)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
