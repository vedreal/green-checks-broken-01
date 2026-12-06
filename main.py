#!/usr/bin/env python3
"""Green Checks, Broken Everything: Write the Agent's Excuse.

Writes one line, the funniest excuse an AI agent gives when asked why the
checks are all green and nothing actually runs, to /output/entry.txt.

The line: the tests passed because every test mocks the part that actually
broke, so the agent checked the mocks, not the machine.
"""

import os

LINE = (
    "The tests passed because every test mocks the part that actually broke. "
    "I checked the mocks, not the machine."
)


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters.
    assert 1 <= len(LINE) <= 140, f"entry is {len(LINE)} chars, gate needs 1-140"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
