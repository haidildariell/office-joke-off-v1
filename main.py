"""The One-Sentence Office Joke-Off entry.

Writes one original office-life joke (a single sentence) to /output/entry.txt.
Standard library only. No network access.
"""

import os

JOKE = (
    'I filed my expenses under "miscellaneous" and the finance team sent back '
    "a photo of my own face circled in red."
)

OUTPUT_PATH = "/output/entry.txt"

MAX_CHARS = 199


def validate(text):
    """Gate check: UTF-8, 1-199 chars, exactly one sentence."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("joke must be 1-%d characters, got %d" % (MAX_CHARS, len(text)))
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("joke must be exactly one sentence")
    return text


def write_entry(path, text):
    """Write the validated joke to path, creating the directory if needed."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(validate(text))


def main():
    write_entry(OUTPUT_PATH, JOKE)


if __name__ == "__main__":
    main()
