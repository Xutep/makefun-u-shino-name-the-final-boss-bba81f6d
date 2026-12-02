#!/usr/bin/env python3
"""Name the Final Boss — entry program.

Writes one original final-boss name to /output/entry.txt.

The name: "The Hollow Sun".
A sun is the largest thing a sky can hold; a hollow one is wrong in a way
no hero can fix by hitting it harder. It sounds heavy spoken aloud, it
sticks in the memory after one hearing, and it fits the last encounter of
a game: the final fight is not against a person, but against the dying
light itself.

Deterministic and stdlib-only: no input, no randomness, no network,
no environment. Every run writes exactly the same bytes.
"""

import os

BOSS_NAME = "The Hollow Sun"
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(BOSS_NAME)
    # Verify the write: read the file back and fail loudly if the bytes
    # on disk are not exactly the boss name (no trailing newline, no
    # encoding surprise), instead of silently leaving a bad entry behind.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != BOSS_NAME:
        raise RuntimeError(
            f"entry mismatch: wrote {written!r}, expected {BOSS_NAME!r}"
        )


if __name__ == "__main__":
    main()
