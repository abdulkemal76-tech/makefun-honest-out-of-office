#!/usr/bin/env python3
"""Painfully Honest Out-of-Office — make.fun entry.

Writes one brutally honest but still polite out-of-office auto-reply
to /output/entry.txt. The reply names the exact thing being avoided
(the Q4 budget spreadsheet) and the exact day of return (Thursday),
so the honesty is concrete instead of generic.
"""

import os
import sys


RETURN_DAY = "Thursday"
AVOIDED_TASK = "the Q4 budget spreadsheet"
AVOIDED_LIKE = "the way one avoids a dentist"


def build_reply() -> str:
    """Assemble the auto-reply from its honest parts."""
    opening = f"I am out until {RETURN_DAY},"
    middle = f"avoiding {AVOIDED_TASK} {AVOIDED_LIKE},"
    closing = "and I will return to it with fresh eyes and the same dread."
    raw = " ".join([opening, middle, closing])
    # Collapse any accidental double spaces so the file holds exactly
    # one clean sentence, with no trailing whitespace or newline.
    return " ".join(raw.split())


def main() -> int:
    reply = build_reply()
    if not 1 <= len(reply) <= 200:
        print(f"reply is {len(reply)} chars, must be 1-200", file=sys.stderr)
        return 1
    if reply.count(".") != 1 or not reply.endswith("."):
        print("reply must be exactly one sentence", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(reply)
    with open("/output/entry.txt", encoding="utf-8") as handle:
        written = handle.read()
    if written != reply:
        print("entry.txt does not match the reply", file=sys.stderr)
        return 1
    print(f"wrote /output/entry.txt: {len(written)} chars, 1 sentence")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
