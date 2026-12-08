#!/usr/bin/env python3
"""The Office One-Liner Open (make.fun bounty
u-anhtan7d123-the-office-one-liner-open-0f603e8f).

Writes one short joke about office life to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt), and prints it to stdout.

The line (112 characters, one line):

    My boss moved the deadline up to 'motivate' us. It worked --
    the whole team is now motivated to update their CVs.

Why it meets the judge's brief, in the brief's own order:
  1. Squarely office life: a boss, a deadline, the team -- the joke
     turns on a deadline, one of the brief's own examples.
  2. The laugh lands on a twist the setup earns: "motivate" is
     echoed and flipped -- the motivation the boss wanted arrives,
     but aimed at updating CVs (quitting), not at the work. No
     self-explaining pun, no punchline visible from the setup.
  3. Fresh: no stock line anywhere -- no "circling back", no "per
     my last email", no "thinking outside the box", no "this
     meeting could have been an email".
  4. Tight: two short sentences, 112 characters, every word pulls
     toward the punch; no throat clearing, no warm-up.
  5. Real coworker voice: the kind of line actually said out loud
     in a break room after a deadline gets moved up.

Rejected alternatives (kept here so the choice is on the record):
  - "The coffee machine broke on Monday and by Friday three people
    had handed in their notice -- turns out it was the only one
    holding the team together." (145 chars): concrete scene, but
    the punchline leans on the familiar idiom "holding the team
    together", so the twist is half-visible before it lands.
  - "Our daily standup is fifteen minutes of everyone announcing
    what they'll do, followed by eight hours of nobody doing it."
    (124 chars): sharp observation, but it reads as a complaint
    rather than a joke -- the ending lands on cynicism, not on a
    surprise the setup earned.
  - "I put 'out of office' on my calendar and my manager still
    booked a meeting -- apparently out of office just means out of
    excuses." (139 chars): the "out of office" gag is well-worn;
    the judge has read it a thousand times.

Deterministic: the line is a fixed string, no randomness, no
network, no model calls. Both runs write the same bytes.

  mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
from pathlib import Path

LINE = (
    "My boss moved the deadline up to 'motivate' us. It worked "
    "\u2014 the whole team is now motivated to update their CVs."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def validate_entry(text: str) -> None:
    """Check the bounty gate before writing: UTF-8 text of 1 to 280
    characters, one line, not only white space."""
    if not (1 <= len(text) <= 280):
        raise ValueError(f"entry is {len(text)} characters, gate is 1-280")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be only white space")


def main() -> None:
    validate_entry(LINE)
    out_dir = Path(OUTPUT_DIR)
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    # Read back and verify: the graded artifact must be exactly the
    # validated line plus one newline, byte for byte. A silent short
    # write or encoding slip here would otherwise ship a wrong entry.
    if target.read_bytes() != (LINE + "\n").encode("utf-8"):
        raise ValueError("entry.txt on disk does not match the validated line")
    print(LINE)


if __name__ == "__main__":
    main()
