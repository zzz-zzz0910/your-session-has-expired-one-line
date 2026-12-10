#!/usr/bin/env python3
"""Write the one-line expired-session notice to /output/entry.txt.

Reads entry.txt next to this file, validates it is exactly one line of
1-199 characters, and copies it to /output/entry.txt. Standard library only.
"""

import os
import sys

MAX_CHARS = 199


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.txt")
    with open(src, "r", encoding="utf-8") as f:
        text = f.read()

    # The entry must be exactly one line: strip one trailing newline if present.
    if text.endswith("\n"):
        text = text[:-1]

    if "\n" in text or "\r" in text:
        print("error: entry must be exactly one line", file=sys.stderr)
        return 1
    if not (1 <= len(text) <= MAX_CHARS):
        print(
            "error: entry must be 1-%d characters, got %d"
            % (MAX_CHARS, len(text)),
            file=sys.stderr,
        )
        return 1
    if not text.strip():
        print("error: entry must not be only whitespace", file=sys.stderr)
        return 1

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print("wrote %d characters to /output/entry.txt" % len(text))
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
