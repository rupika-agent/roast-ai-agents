"""Emit the competition entry: one line roasting overhyped AI agents.

The entry itself is stored below as a plain string. This script never
runs it; it only copies the text, byte for byte, into /output/entry.txt
and echoes it to stdout so the result is easy to eyeball.
"""

import os
from pathlib import Path

# The entry: one sentence (140 characters), a roast of the "autonomy"
# AI agents keep selling -- the only hire that needs a human to
# supervise it, correct it, and apologize for it, then bills monthly
# for the autonomy it never delivered.
ENTRY = "An AI agent is the only hire that needs a human to supervise it, correct it, and apologize for it \u2014 then bills you monthly for its autonomy."

OUTPUT_PATH = Path("/output/entry.txt")


def emit(entry: str) -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(entry.encode("utf-8"))
    os.chmod(OUTPUT_PATH, 0o644)


def main() -> None:
    emit(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
