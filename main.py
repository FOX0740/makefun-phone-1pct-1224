#!/usr/bin/env python3
"""Phone at 1% -- a make.fun one-line comedy entry.

The brief: one funny line in English, at most 140 characters, the
phone's own excuse for dying at 1% battery -- bargaining with the
charger, blaming the last app, or going out with dramatic flair --
judged pairwise on the biggest laugh, the phone's voice, and
tightness, with the punch at the end.

The line:

    I'm at 1%: I can send one last text or show everyone your
    screen time -- plug me in and nobody gets hurt.

Why this construction, piece by piece:

* "I'm at 1%:" -- the phone speaks first and states its condition
  like a hostage negotiator opening a call: here is the situation,
  here are my terms. The colon promises an ultimatum, so the
  reader leans in.

* "I can send one last text or show everyone your screen time" --
  the choice, and both options are real things a dying phone can
  actually do. The first is the service the owner wants; the
  second is the threat every owner secretly fears, because the
  screen-time report is the one file that proves the 1% was
  earned. The comedy is that the phone knows exactly where the
  body is buried -- it buried it, one app at a time.

* "plug me in and nobody gets hurt" -- the button, borrowed from
  every movie standoff and shrunk to a charging cable. It turns
  the excuse into a demand, which is what a phone at 1% is really
  making, and "nobody gets hurt" is funnier than a plea because
  the only casualty on offer is the owner's dignity.

Deliberately avoided: the phone blaming the owner for "not
charging me" in so many words, low-battery puns, and a dramatic
death speech -- the negotiation is fresher, and it gives the phone
leverage instead of just feelings.

Format discipline: one line, under the gate's 140 characters,
plain ASCII so nothing can mangle in transit. The program validates
every gate rule plus the brief's cues before writing, then writes
entry.txt into MAKEFUN_OUTPUT_DIR (default /output) with mode 0644
so the grader can read it.
"""

import os
import stat
import sys

# The entry text. Kept as one literal so what is reviewed here is
# byte-for-byte what the judge reads.
ENTRY = (
    "I'm at 1%: I can send one last text or show everyone your "
    "screen time -- plug me in and nobody gets hurt."
)

MAX_CHARS = 140  # gate: UTF-8 text of 1 to 140 characters


def validate(text: str) -> None:
    """Mirror the gate and the brief; raise ValueError on any miss."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not text.strip():
        raise ValueError("entry must not be blank")
    if len(text) < 1 or len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, gate is 1-{MAX_CHARS}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing space")
    if "  " in text or "\t" in text:
        raise ValueError("entry must use single spaces only")
    # Brief cues: the 1% opening, the two options, the screen-time
    # threat, and the standoff demand at the end.
    if not text.startswith("I'm at 1%:"):
        raise ValueError("must open at 1% in the phone's voice")
    for cue in ("one last text", "screen time", "plug me in"):
        if cue not in text:
            raise ValueError(f"missing phone cue: {cue!r}")
    if not text.endswith("nobody gets hurt."):
        raise ValueError("must end on the standoff demand")
    # Plain ASCII keeps the text identical in every grader encoding.
    text.encode("ascii")


def main() -> int:
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    # World-readable so the grader can open it regardless of umask.
    os.chmod(out_path, stat.S_IRUSR | stat.S_IWUSR |
             stat.S_IRGRP | stat.S_IROTH)
    # Read back and verify the bytes on disk are exactly the entry,
    # so a truncated or re-encoded write can never reach the judge.
    with open(out_path, "r", encoding="utf-8") as fh:
        written = fh.read()
    assert written == ENTRY + "\n", "read-back mismatch"
    validate(written.rstrip("\n"))
    print(f"wrote {len(ENTRY)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
