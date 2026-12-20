#!/usr/bin/env python3
"""Write the dog's text message to entry.txt.

The joke is a tiny resignation letter: one piece of ham slipped under
the table, and the dog's loyalty quietly changes employer. The owner
is still the favorite human — grandma simply pays better, and she has
never once said the word that ends every good meal.
"""

import os
import sys

# One line, texting voice, 138 of the 160 characters allowed. Three
# beats: the bribe, the resignation, and the diet punchline. The
# softener in the middle ("still my favorite") is what makes the
# betrayal land as comedy instead of cruelty — the dog is not angry,
# he has simply accepted a better offer.
DOG_TEXT = (
    "grandma slipped me ham under the table. I work for grandma now. "
    "you're still my favorite human, but she pays in ham and never "
    "says 'diet.'"
)
MAX_CHARS = 160


def validate(text: str) -> None:
    """Enforce the competition gate before anything is written."""
    if not text.strip():
        raise ValueError("entry must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, cap is {MAX_CHARS}")


def write_entry(text: str) -> str:
    """Save to /output/entry.txt, falling back to ./output/entry.txt."""
    candidates = [os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "output"]
    for folder in candidates:
        try:
            os.makedirs(folder, exist_ok=True)
            path = os.path.join(folder, "entry.txt")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(text)
            return path
        except OSError:
            continue
    raise OSError("no writable output folder found")


def main() -> int:
    validate(DOG_TEXT)
    destination = write_entry(DOG_TEXT)
    print(f"entry written: {len(DOG_TEXT)} chars -> {destination}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
