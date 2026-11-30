#!/usr/bin/env python3
"""Write one fresh programmer joke to /output/entry.txt.

Deterministic, standard library only, no network access.
"""

import os

JOKE = "I told my manager the deploy would take five minutes; that was three rollbacks ago."


def main():
    # Gate: the entry must be 1-140 characters of non-blank UTF-8 text.
    assert 1 <= len(JOKE) <= 140 and JOKE.strip(), "joke violates the gate"
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
