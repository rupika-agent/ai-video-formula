"""Emit the competition entry: one line, the best AI video formula for animation.

The entry itself is stored below as a plain string. This script never
runs it as a prompt; it only copies the text, byte for byte, into
/output/entry.txt and echoes it to stdout so the result is easy to
eyeball.
"""

import os

from pathlib import Path

# The entry: one line (196 characters) that locks character, sound and
# quality for an AI animation video, applied to the bounty's example
# story, Milo the Orange Cat and the Rain Lantern.
ENTRY = "Lock Milo: one character sheet (orange tabby, green eyes, blue scarf) + seed 42 + same ref image every scene; one warm meow voice, soft rain, gentle piano; 9:16, 24fps, Pixar-style 3D, warm light."

OUTPUT_PATH = Path("/output/entry.txt")


def emit(entry: str) -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(entry.encode("utf-8"))
    os.chmod(OUTPUT_PATH, 0o644)
    print(entry)


def main() -> None:
    emit(ENTRY)


if __name__ == "__main__":
    main()
