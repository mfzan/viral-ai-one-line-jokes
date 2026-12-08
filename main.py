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

MAX_CHARS = 280


def validate_joke(joke: str) -> str:
    """Enforce the bounty contract: one non-empty line, at most
    MAX_CHARS characters. Raises ValueError (not assert, so the check
    cannot be silenced by running Python with -O)."""
    text = joke.strip()
    if not text:
        raise ValueError("joke must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("joke must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"joke must be at most {MAX_CHARS} characters")
    return text


def main() -> None:
    joke = validate_joke(JOKE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(joke)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
