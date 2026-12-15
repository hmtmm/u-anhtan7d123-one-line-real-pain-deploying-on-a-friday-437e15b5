"""One Line, Real Pain: Deploying on a Friday.

Writes a single funny line (max 140 characters) to /output/entry.txt
and verifies the written file against the gate before exiting.
"""

import os

LINE = (
    "Deploying on Friday is shared custody: the code gets the weekend, "
    "you get the 2 a.m. wake-ups and all the explaining on Monday."
)
MAX_CHARS = 140
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")

    # Verify on write: read the raw bytes back, decode as UTF-8 (the
    # gate's encoding), and assert the one-line shape and length cap.
    with open(OUTPUT_PATH, "rb") as fh:
        written = fh.read().decode("utf-8")
    assert written == LINE + "\n", "entry.txt is not the line plus one newline"
    entry = written.rstrip("\n")
    assert "\n" not in entry and "\r" not in entry, "entry must be a single line"
    assert entry == entry.strip() and entry, "entry must not be blank or padded"
    assert 1 <= len(entry) <= MAX_CHARS, f"length {len(entry)} outside 1..{MAX_CHARS}"
    print(f"wrote {len(entry)} chars to {OUTPUT_PATH}: {entry}")


if __name__ == "__main__":
    main()
