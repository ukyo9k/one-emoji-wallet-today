#!/usr/bin/env python3
"""One Emoji for Your Wallet Today.

Writes exactly one emoji -- the melting face -- to the entry file.

The emoji is the whole entry: a single character, no trailing newline,
no extra text. The output path defaults to /output/entry.txt and can be
overridden with the ENTRY_OUTPUT environment variable for local testing.
"""

import os
import sys

EMOJI = "\U0001fae0"  # MELTING FACE
DEFAULT_OUTPUT = "/output/entry.txt"
MIN_LENGTH = 1
MAX_LENGTH = 280


def validate(text: str) -> None:
    """Raise ValueError unless text is exactly one non-whitespace emoji."""
    if len(text) != MIN_LENGTH:
        raise ValueError(
            f"entry must be exactly {MIN_LENGTH} character, got {len(text)}"
        )
    if len(text) > MAX_LENGTH:
        raise ValueError(f"entry exceeds {MAX_LENGTH} characters")
    if text.strip() == "":
        raise ValueError("entry must not be whitespace")
    # A plain ASCII letter or digit is not an emoji: the entry must live
    # outside the ASCII range, so a typo can never silently pass as valid.
    if ord(text) < 0x80:
        raise ValueError("entry must be an emoji, not an ASCII character")
    # Must survive a UTF-8 round trip byte-for-byte.
    if text.encode("utf-8").decode("utf-8") != text:
        raise ValueError("entry is not valid UTF-8 text")


def main() -> int:
    try:
        validate(EMOJI)
    except ValueError as exc:
        print(f"error: invalid entry: {exc}", file=sys.stderr)
        return 1

    output_path = os.environ.get("ENTRY_OUTPUT", DEFAULT_OUTPUT)
    try:
        os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
        with open(output_path, "w", encoding="utf-8", newline="") as handle:
            handle.write(EMOJI)
    except OSError as exc:
        print(f"error: could not write {output_path}: {exc}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
