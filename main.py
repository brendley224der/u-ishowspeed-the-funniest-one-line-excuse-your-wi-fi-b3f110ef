#!/usr/bin/env python3
"""Entry for make.fun bounty "The Funniest One-Line Excuse Your Wi-Fi
Gave for Dropping".

Writes one line -- the router's own excuse for dropping the connection --
to /output/entry.txt. Pure standard library, deterministic: the same
line on every run.
"""

import os

# Revised from v1 ("...started broadcasting soup on my channel and 27
# devices tuned in"): "hijacked channel 6" is more router-specific, and
# the blinking-light tag gives the router the last, wounded word.
LINE = (
    "Sorry, I didn't drop you \u2014 the neighbour's microwave hijacked "
    "channel 6 to broadcast soup, 27 devices stayed to watch, and my "
    "light's still blinking."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
