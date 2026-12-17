"""Last Cookie Excuse entry.

Writes one funny line (112 characters, within the 1-120 gate): an
excuse for eating the last Christmas cookie, to /output/entry.txt.
Deterministic: no clock, no randomness, no input.

The mechanism: the family kept reserving the cookie for "someone
special", nobody volunteered for three hours, so the narrator
promoted himself into the role. The punchline lands on the last
words, and the concrete "three hours" makes the excuse feel earned
rather than stock.
"""

import os

ENTRY = (
    "Everyone said save the last cookie for someone special; "
    "after three hours with no volunteers, I promoted myself."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 120, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
