#!/usr/bin/env python3
"""The Router's Alibi — one funny line, spoken by a Wi-Fi router.

The router's excuse for dropping the connection at the worst possible
moment. The entry is a single line of at most 140 characters, written
to /output/entry.txt and printed to stdout.
"""

import os

ENTRY = (
    "I didn't drop the call \u2014 I heard your boss say 'quick question' "
    "and I knew neither of us was surviving that."
)


def main() -> None:
    # The gate: 1 to 140 characters, not only white space.
    assert 1 <= len(ENTRY) <= 140, "entry must be 1-140 characters"
    assert ENTRY.strip(), "entry must not be only white space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
