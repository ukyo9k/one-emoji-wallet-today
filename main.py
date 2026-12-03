#!/usr/bin/env python3
"""One Emoji for Your Wallet Today — make.fun bounty entry.

Writes exactly one emoji to /output/entry.txt (or $ENTRY_OUTPUT when
set, for local testing): the melting face, U+1FAE0.

Why this emoji: the wallet it describes is mostly drained — BNB nearly
empty, bags down. The melting face is the wallet itself dissolving:
broke, overheated, gone soft at the edges. It is the funniest and most
painfully accurate single picture of that mood, and every trader reads
it instantly with no explanation. No words, no second emoji, nothing
else — one character, four bytes, deterministic on every run.
"""

import os
import sys

# U+1FAE0 MELTING FACE — the wallet, melting.
EMOJI = "\U0001fae0"


def main() -> int:
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    text = EMOJI
    # Gate: 1-280 chars, not only whitespace, valid UTF-8.
    if not (1 <= len(text) <= 280):
        print(f"entry is {len(text)} chars, must be 1-280", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is only whitespace", file=sys.stderr)
        return 1
    if len(text) != 1:
        print("entry must be exactly one emoji", file=sys.stderr)
        return 1
    text.encode("utf-8")  # raises if not valid UTF-8
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    # No trailing newline: the file is exactly the emoji, nothing else.
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
