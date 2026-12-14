#!/usr/bin/env python3
"""The Funniest One-Line Note You'd Stick on a Bathroom Mirror.

Writes one line (1 to 140 characters) to entry.txt in the output
directory: $MAKEFUN_OUTPUT_DIR when set (local grading), else /output
(the production sandbox).

Drafts considered:
- Morning, gorgeous - toothpaste on your chin, coffee's on, and yes,
  I'd still pick you before caffeine.
- Reminder: you're why the mirror fogs up. Also, we're out of toilet paper.
- Hey, sleepyhead - your hair is doing parkour, but your face is still
  my favorite view.
- Good morning! You survived yesterday and I made coffee: triple threat.
Winner below: it teases the morning look, then lands warm, the way a
real sticky note for a partner or housemate would.
"""

import os

# Revised: a warm "Morning, gorgeous" up front makes the tease land
# affectionate, and "staging a revolt" is funnier than "in revolt".
LINE = (
    "Morning, gorgeous: you look tired, your hair's staging a revolt, "
    "and you're still the best thing in this bathroom. Coffee?"
)

assert 1 <= len(LINE) <= 140, len(LINE)
assert "\n" not in LINE and LINE.strip() == LINE


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    payload = (LINE + "\n").encode("utf-8")
    with open(path, "wb") as fh:
        fh.write(payload)
    os.chmod(path, 0o644)
    with open(path, "rb") as fh:
        assert fh.read() == payload


if __name__ == "__main__":
    main()
