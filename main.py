"""Viral AI One-Line Jokes, entry 3.

Writes one original one-line joke to /output/entry.txt.
The joke is a concrete everyday-tech self-own with a nested irony loop:
the tool meant to rescue you from forgotten passwords forgets the
password itself, and the rescue link goes to the very inbox you are
locked out of.
"""

import os

JOKE = "My password manager forgot my password, then sent the reset link to the inbox I locked myself out of."

MAX_CHARS = 280


def validate(text):
    """The sealed gate: UTF-8 text, 1-280 chars, a single non-blank line."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the {MAX_CHARS} limit")
    text.encode("utf-8")
    return text


def main():
    joke = validate(JOKE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(joke)
    # Read-back verification: the file on disk must be exactly the joke.
    with open(out_path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != joke:
        raise ValueError("read-back mismatch: entry.txt does not match the joke")
    validate(written)
    print(f"wrote {out_path} ({len(joke)} chars, verified on read-back)")


if __name__ == "__main__":
    main()
