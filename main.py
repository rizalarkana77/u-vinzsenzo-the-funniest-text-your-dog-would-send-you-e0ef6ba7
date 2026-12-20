#!/usr/bin/env python3
"""Dog text entry: validate one funny text message and save it as entry.txt."""

import os
import sys

TEXT_MESSAGE = (
    "update: I barked at the mailman, protected the house, ate the evidence "
    "(one sock). walkies now or I tell everyone you talk to the plants."
)
CHARACTER_LIMIT = 160


def check_message(text: str) -> None:
    # Guard the three rules the competition cares about: present, one
    # line, and short enough to read like a real text from a real dog.
    if not text.strip():
        raise ValueError("text message is empty")
    if "\n" in text or "\r" in text:
        raise ValueError("text message must stay on one line")
    if len(text) > CHARACTER_LIMIT:
        raise ValueError(f"text is {len(text)} chars, limit is {CHARACTER_LIMIT}")


def save_message(text: str) -> str:
    preferred = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    for folder in (preferred, "output"):
        try:
            os.makedirs(folder, exist_ok=True)
            destination = os.path.join(folder, "entry.txt")
            with open(destination, "w", encoding="utf-8") as handle:
                handle.write(text)
            return destination
        except OSError:
            continue
    raise OSError("could not write entry.txt anywhere")


def main() -> int:
    check_message(TEXT_MESSAGE)
    destination = save_message(TEXT_MESSAGE)
    print(f"saved {len(TEXT_MESSAGE)} characters to {destination}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
