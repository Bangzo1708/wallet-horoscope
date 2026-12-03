#!/usr/bin/env python3
"""Wallet Horoscopes for Next Week — make.fun entrypoint.

Writes a single-line horoscope for a crypto wallet's week ahead to
/output/entry.txt. Fully deterministic: the text is hard-coded, no
randomness, no time, no network, stdlib only.

Chosen line: a horoscope frame ("Saturn enters your wallet") carrying
two small degen truths — dust that "moons" by eleven cents, and the
3am chart check that happens anyway. 107 characters, 20 words.
"""

import os

ENTRY = (
    "Next week Saturn enters your wallet: your dust moons by eleven cents, "
    "and you still check the chart at 3am."
)


def main() -> None:
    # Enforce the bounty gate at write time: 1-140 chars, at most 20 words.
    # Failing loudly here is better than shipping an invalid entry.
    if not 1 <= len(ENTRY) <= 140:
        raise ValueError(f"entry is {len(ENTRY)} characters, must be 1-140")
    if len(ENTRY.split()) > 20:
        raise ValueError(f"entry is {len(ENTRY.split())} words, must be <= 20")
    if not ENTRY.strip():
        raise ValueError("entry must not be only whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
