#!/usr/bin/env python3
"""The 3-Ingredient Home Recipe That Tastes Expensive.

Writes a single recipe line to /output/entry.txt.

The three ingredients are all cheap and easy to buy anywhere:
  1. cabbage   -- one thick wedge, the humble hero
  2. butter    -- browned until foaming and nutty
  3. parmesan  -- finely grated, for salty umami

The trick is pure technique, no fourth ingredient: char the wedge
hard and untouched, six minutes a side, so the edges blacken while
the heart turns silky. That contrast is what makes it taste like a
steakhouse side instead of boiled cabbage.
"""

import os

ENTRY = (
    "Char a 2-inch cabbage wedge in foaming brown butter, 6 minutes a side "
    "untouched, then shower with parmesan: black edges, silky heart, "
    "steakhouse luxury."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 160
MIN_CHARS = 1


def validate(line: str) -> str:
    """Return the cleaned entry, enforcing the 1-160 character gate.

    The gate counts characters, so the check runs on the decoded text,
    not on its UTF-8 byte length. A single line is required: no inner
    newlines, and never whitespace alone.
    """
    cleaned = line.strip()
    if not cleaned:
        raise ValueError("entry must not be empty or whitespace only")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("entry must be exactly one line")
    if not MIN_CHARS <= len(cleaned) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(cleaned)} characters; gate is "
            f"{MIN_CHARS}-{MAX_CHARS}"
        )
    # Round-trip through UTF-8 so an unencodable character fails here,
    # loudly, instead of halfway through writing the output file.
    cleaned.encode("utf-8").decode("utf-8")
    return cleaned


def write_entry(line: str, path: str = OUTPUT_PATH) -> None:
    """Write the entry directly to its final path, world-readable.

    The grader runs as an unprivileged user from a read-only working
    directory, so the file is created in place (no temporary files,
    whose restrictive default modes the grader could not read) and
    chmodded 0644 before the program exits.
    """
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    os.chmod(path, 0o644)


def main() -> None:
    write_entry(validate(ENTRY))


if __name__ == "__main__":
    main()
