#!/usr/bin/env python3
"""Write the funniest programmer joke to /output/entry.txt.

The grader runs this program in a sandbox with no network and reads
/output/entry.txt: one line of programmer comedy, at most 140 characters.
"""

import os

MESSAGE = "I fixed the bug by deleting the feature \u2014 tests pass, users are furious, and the sprint is green."

# The gate requires UTF-8 text of 1 to 140 characters, not only whitespace.
MIN_LEN = 1
MAX_LEN = 140


def main() -> None:
    text = MESSAGE.strip()
    if not MIN_LEN <= len(text) <= MAX_LEN:
        raise SystemExit(f"entry must be {MIN_LEN}-{MAX_LEN} characters, got {len(text)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
