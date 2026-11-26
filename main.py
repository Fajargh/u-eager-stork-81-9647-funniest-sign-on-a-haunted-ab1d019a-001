#!/usr/bin/env python3
"""Write the funniest sign for the door of a haunted server room.

The program writes exactly one line to /output/entry.txt. The line is
the entry itself: a sign a ghost would tape to a haunted server room door.
"""

import os

SIGN = "NOTICE: This server room is haunted. The ghost reboots the servers at 3 a.m. and blames IT."


def main() -> None:
    text = SIGN.strip()
    if not text:
        raise ValueError("sign must not be empty")
    if len(text) > 120:
        raise ValueError(f"sign must be at most 120 characters, got {len(text)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
