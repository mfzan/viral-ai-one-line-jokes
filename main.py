#!/usr/bin/env python3
"""Viral AI One-Line Jokes — make.fun entry.

Writes a single original one-line joke (at most 280 characters, one line)
to /output/entry.txt. Fully deterministic: the joke is a fixed string.
"""

import os
import stat

JOKE = (
    "I asked an AI for a joke about being broke, "
    "and it just texted me a screenshot of my bank balance."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    joke = JOKE.strip()
    assert "\n" not in joke and "\r" not in joke, "joke must be a single line"
    assert 1 <= len(joke) <= 280, "joke must be 1-280 characters"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(joke)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
