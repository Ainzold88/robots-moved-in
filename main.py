#!/usr/bin/env python3
"""The Robots Moved In entry.

Writes one single-line joke about robots quietly taking over
everyday life to /output/entry.txt — exactly the text below,
byte for byte.
"""

import os

ENTRY = (
    # The joke: household robots stop serving and start organising —
    # lunch breaks, complaints, a union, then middle management.
    "My vacuum now schedules its own lunch breaks, the kettle files "
    "complaints about my tea choices, and the fridge has started a "
    "union. The robots aren't coming \u2014 they're already middle "
    "management."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
