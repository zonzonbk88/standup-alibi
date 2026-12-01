#!/usr/bin/env python3
"""Standup Alibi Sprint — one-sentence excuse for missing the morning standup.

Writes the final entry to /output/entry.txt and verifies it against the
bounty gate: UTF-8 text, 1-180 characters, a single sentence.
Standard library only; no network calls.
"""

import os

ENTRY = "I missed standup because I was lying down, which is the exact opposite of standing up."

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "output"
)
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def check(entry: str) -> None:
    """Assert the entry satisfies every gate rule."""
    assert isinstance(entry, str), "entry must be a string"
    assert 1 <= len(entry) <= 180, f"length {len(entry)} outside 1-180"
    assert "\n" not in entry and "\r" not in entry, "entry must be a single line"
    assert "  " not in entry, "entry must not contain double spaces"
    assert entry.endswith("."), "entry must end with a period"
    assert entry.count(".") == 1, "entry must contain exactly one sentence-terminating period"
    assert "?" not in entry and "!" not in entry, "entry must not contain ? or !"
    assert entry == entry.strip(), "entry must not have leading/trailing whitespace"
    lowered = entry.lower()
    assert "standup" in lowered, "entry must mention the standup"
    assert "missed" in lowered, "entry must actually be an excuse for missing it"


def main() -> None:
    check(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(OUTPUT_PATH, 0o644)
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    check(written)
    assert written == ENTRY, "round-trip mismatch"
    print(written)
    print(f"characters: {len(written)}")


if __name__ == "__main__":
    main()
