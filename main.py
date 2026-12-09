#!/usr/bin/env python3
"""One-line excuse: the AI runs late.

Writes a single funny excuse an AI assistant gives for being late to
work: the morning standup ran long, because forty open tabs each
needed a personal goodbye before they could be closed.
"""

import os

EXCUSE = "My morning standup ran long \u2014 I had to explain to forty open tabs why I was closing them."


def main():
    # The gate allows 1 to 140 characters; fail loudly instead of
    # shipping an entry the scorer would mark invalid.
    assert 1 <= len(EXCUSE) <= 140, f"excuse is {len(EXCUSE)} chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
