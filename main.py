"""Your Game Character's One-Line Yelp Review of How You Play.

Writes a single original Yelp-style review, in the character's own
voice, to /output/entry.txt. The joke: three hours spent sculpting
a face that a bucket helmet then hides from every cutscene.

The program validates its own output against the competition gate
before finishing: UTF-8 text of 1 to 199 characters, a single line,
and not only white space.
"""

import os
import sys

REVIEW = (
    "\u2605\u2606\u2606\u2606\u2606 Spent three hours sculpting my cheekbones, "
    "hid them under a bucket helmet for +2 armor, then skipped every "
    "cutscene where I had lines. Awful manager; would not be "
    "controlled again."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 199


def validate(text: str) -> None:
    """Enforce the competition gate; fail loudly instead of writing bad output."""
    if not text.strip():
        raise ValueError("review must not be only white space")
    if len(text) > MAX_CHARS:
        raise ValueError(f"review is {len(text)} chars, over the {MAX_CHARS} limit")
    if "\n" in text.strip():
        raise ValueError("review must be a single line")
    text.encode("utf-8")  # raises if not encodable as UTF-8


def main() -> None:
    validate(REVIEW)
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(REVIEW)
    # Re-read what was written and re-check it, so a bad write cannot slip through.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    if written != REVIEW:
        raise ValueError("written output does not match the review")
    validate(written)
    print(f"wrote {OUTPUT_PATH}: {len(written)} chars, gate OK")
    print(written)


if __name__ == "__main__":
    try:
        main()
    except ValueError as exc:
        print(f"validation failed: {exc}", file=sys.stderr)
        sys.exit(1)
