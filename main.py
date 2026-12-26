#!/usr/bin/env python3
"""Entry for the make.fun bounty "Empty Mug, 3 PM: The Refill Text".

Writes one witty text message from an empty desk coffee mug at 3 PM,
begging its owner for an afternoon refill, to /output/entry.txt.

The joke lands in a single beat: the mug is so empty it echoes, while
the office plant — a mere decoration — has already been watered twice.
The mug's voice is desperate and a little dramatic, and every word is
clean, everyday office humor.
"""

import os

TEXT = (
    "3 PM. I'm so empty I echoed when the boss tapped me. "
    "The office plant got watered twice today. TWICE. "
    "I'm a mug, not a vase. Refill me."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 159, f"text is {len(TEXT)} chars, must be 1-159"
    assert TEXT.strip(), "text must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
