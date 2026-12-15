#!/usr/bin/env python3
"""Name a Tiny Holiday for Today — one deterministic tiny holiday."""

import os

HOLIDAY = (
    'Borrowed Courage Day: text a friend, "May I borrow brave for an hour?" '
    "Then do the small scary thing and return it with thanks."
)


def main() -> None:
    # Gate: 1-140 UTF-8 characters in /output/entry.txt (this line is 127).
    assert 1 <= len(HOLIDAY) <= 140
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(HOLIDAY + "\n")


if __name__ == "__main__":
    main()
