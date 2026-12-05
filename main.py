#!/usr/bin/env python3
"""Your Alarm Clock's Resignation Letter, In One Line.

Writes one line (192 characters) to /output/entry.txt: the resignation
letter of an alarm clock that has finally had enough of its owner.

The line was chosen by duelling 12 fresh drafts against 6 proxy rival
archetypes in both orders, applying the published judge brief by hand
(see ../duels.md). Winner (D8): a grievance, a last day and a handover,
in the clock's own deadpan voice — the humour comes from how seriously
the clock takes its job, not from a bolted-on punchline.
"""

import os
import sys

# The winning line (D8), 192 characters, well inside the 199-character gate.
LINE = (
    "To the human who hits me: I resign, effective Sunday. "
    "My grievance is simple \u2014 I ring, you snooze, I ring, you snooze, "
    "and somehow I am the villain. My successor is the sun. "
    "\u2014 Your Alarm Clock"
)

MAX_CHARS = 199


def main() -> int:
    # Gate self-check: the sealed scorer accepts UTF-8 text of 1 to 199
    # characters, not only white space. Fail loudly here rather than
    # shipping an invalid entry.
    if not (1 <= len(LINE) <= MAX_CHARS):
        print(f"entry is {len(LINE)} chars, outside 1..{MAX_CHARS}", file=sys.stderr)
        return 1
    if not LINE.strip():
        print("entry is only white space", file=sys.stderr)
        return 1

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.txt")

    # Write exactly the line, no trailing newline, so the bytes the judge
    # reads are the bytes we duelled.
    with open(dest, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)

    # Read-back verification: the file the judge will read must be byte
    # for byte the line we duelled, or the entry is not the one we chose.
    with open(dest, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != LINE:
        print("read-back mismatch: entry.txt is not the duelled line", file=sys.stderr)
        return 1
    if len(written.encode("utf-8")) != 196:
        print(f"unexpected byte size {len(written.encode('utf-8'))}", file=sys.stderr)
        return 1

    print(f"wrote {len(LINE)} chars to {dest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
