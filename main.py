#!/usr/bin/env python3
"""One Emoji, One Dream Vacation — entry for make.fun.

One emoji for my dream vacation: a desert island — no meetings, no
Wi-Fi password to ask for, just sun, sea, and nowhere to be.
"""

import os

EMOJI = "🏝️"


def main() -> None:
    assert "\n" not in EMOJI
    assert 1 <= len(EMOJI) <= 8
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(EMOJI)
    print(EMOJI)


if __name__ == "__main__":
    main()
