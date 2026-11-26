#!/usr/bin/env python3
"""make.fun entry: The Painfully Honest Out-of-Office.

Writes one out-of-office auto-reply, a single sentence of at most
200 characters, to /output/entry.txt. The line is painfully honest
about the sender dodging a named task, and still polite enough that
a manager would let it stand.
"""

import os

ENTRY = (
    "I am out until Thursday, avoiding the Q4 budget spreadsheet "
    "the way one avoids a dentist, and I will return to it with "
    "fresh eyes and the same dread."
)


def main() -> None:
    # One sentence, no trailing newline: the gate counts the file's
    # characters, so the file holds exactly the line and nothing else.
    text = " ".join(ENTRY.split())
    assert 1 <= len(text) <= 200, f"entry is {len(text)} chars, must be 1-200"
    assert text.count(".") == 1 and text.endswith("."), "entry must be one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    # Read back what was written and confirm it is exactly the line.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == text, "entry.txt does not match the line"
    print(f"wrote /output/entry.txt: {len(written)} chars, 1 sentence")


if __name__ == "__main__":
    main()
