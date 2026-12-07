#!/usr/bin/env python3
"""Viral AI One-Line Jokes — make.fun entry.

Writes one original one-line joke to /output/entry.txt.
Python 3 standard library only, deterministic, no network.
"""

import os

JOKE = (
    "My chatbot finally passed the Turing test \u2014 "
    "it ghosted me for three days and then replied, "
    "'lol sorry, was busy.'"
)


def validate_joke(joke: str) -> None:
    """Gate: the entry must be exactly one non-empty line."""
    if not joke or not joke.strip():
        raise ValueError("joke must not be empty")
    if "\n" in joke or "\r" in joke:
        raise ValueError("joke must be a single line")


def entry_path(out_dir: str = "/output") -> str:
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def verify_written(path: str, expected: bytes) -> None:
    """Read the entry back and confirm it matches byte-for-byte."""
    with open(path, "rb") as f:
        actual = f.read()
    if actual != expected:
        raise ValueError("entry.txt does not match expected bytes")


def main() -> None:
    validate_joke(JOKE)
    path = entry_path()
    payload = (JOKE + "\n").encode("utf-8")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(JOKE + "\n")
    verify_written(path, payload)


if __name__ == "__main__":
    main()
