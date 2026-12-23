"""Santa's Funniest Excuse for the Wrong Gift.

Deterministic, standard-library-only entry writer: validates the
fixed entry against the 200-character limit and writes it, with no
trailing newline, to /output/entry.txt.
"""

import os

# The adopted final entry (103 characters, limit 200).
ENTRY = "Ho ho—oops! Mrs. Claus swapped my reading glasses for tinsel, so 'puppy' looked exactly like 'plunger.'"
LIMIT = 200
OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def validate(entry: str) -> None:
    """Reject an empty entry or one over the character limit."""
    if not entry:
        raise ValueError("entry must be non-empty")
    if len(entry) > LIMIT:
        raise ValueError(f"entry exceeds {LIMIT} characters: {len(entry)}")


def main() -> None:
    validate(ENTRY)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    # newline="" keeps the file byte-exact: no trailing newline added.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
