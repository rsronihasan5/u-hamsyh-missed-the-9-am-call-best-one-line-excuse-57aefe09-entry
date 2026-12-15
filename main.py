#!/usr/bin/env python3
"""Punctual in Denver — a one-line make.fun entry.

Bounty prompt
-------------
The funniest, most believable one-line excuse for missing a 9am
call. The kit gate is 1-120 characters on a single line. The brief
warns against the plain overslept/alarm family, so believability
and a fresh mechanism matter as much as the laugh.

Joke mechanism
--------------
The line works because it never admits fault; it claims perfect
behaviour in the wrong frame:

1. Apology plus culprit. "Sorry — my calendar set it to 9 a.m.
   Denver time" blames a tool everyone distrusts, and naming a real
   city makes the timezone slip concrete instead of vague. Calendar
   timezone bugs are a weekly remote-work event, so the excuse is
   maximally believable before it is funny.
2. False virtue. "so I showed up exactly on time" lets the speaker
   sound diligent — for half a second.
3. Final-clause flip. "four hours after the call ended" converts
   that diligence into the punchline: the speaker was punctual,
   just in a timezone nobody asked for. The twist is arithmetic the
   reader completes instantly, and it lands in the last clause.

Candidate scoring summary (full table in CANDIDATES.md)
--------------------------------------------------------
Ten original candidates were drafted and scored strictly on: one
concrete scene, specific detail, twist saved for the final clause,
show-not-tell, believability, and length near the gate.

- Chosen line: 9.1/10, 114 chars — believable mishap, clean flip.
- Runner-up (nodding in the wrong call's lobby): 8.8/10, 103
  chars; very visual, but a familiar remote-work gag.
- Laptop clock "living in yesterday": 8.4/10, 96 chars; believable,
  yet the size of the miss is fuzzy next to a named timezone.
- The remaining seven scored 8.2 down to 6.6: several drifted back
  toward the alarm/overslept family the brief excludes, and the
  rest traded believability for cuteness.

At 114 of 120 characters the winner fills the gate with mechanism,
not padding: city, claim, and flip each earn their words.

Output contract
---------------
Running this module writes the entry, plus exactly one trailing
newline, to ``entry.txt`` inside the directory named by the
``MAKEFUN_OUTPUT_DIR`` environment variable (default ``/output``).
The directory is created if missing and is never removed, so the
script is safe to run repeatedly: the output is byte-identical on
every run (idempotent). Standard library only; no network, no
input, no randomness. Note the entry contains an em dash, so the
file is written explicitly as UTF-8.
"""

import os
from pathlib import Path

# The chosen entry, kept verbatim, em dash included. Do not edit the
# wording: believability, the Denver detail, and the final flip were
# all scored exactly as written here.
ENTRY = "Sorry — my calendar set it to 9 a.m. Denver time, so I showed up exactly on time, four hours after the call ended."

# Kit gate: a single line of between 1 and 120 characters.
GATE_MIN = 1
GATE_MAX = 120

# File name the grader expects inside the output directory.
OUTPUT_FILENAME = "entry.txt"


def validate_entry(entry: str) -> None:
    """Check the entry against every kit rule before writing it.

    Raises AssertionError with a precise message if any rule fails,
    so a future edit that breaks the gate fails loudly here instead
    of silently producing an invalid submission file.
    """
    # Length gate: non-empty and no longer than the kit allows.
    # len() counts characters, so the em dash counts once, matching
    # the kit's character gate rather than a byte count.
    assert GATE_MIN <= len(entry) <= GATE_MAX, (
        f"entry length {len(entry)} outside {GATE_MIN}-{GATE_MAX}"
    )
    # Exactly one line: no embedded newline or carriage return.
    assert "\n" not in entry, "entry must be a single line"
    assert "\r" not in entry, "entry must not contain carriage returns"
    # No leading/trailing whitespace: the file adds one newline, and
    # stray spaces would change the judged text and its length.
    assert entry == entry.strip(), "entry must not have outer whitespace"
    # No tabs or double spaces: the scored line uses single spaces.
    assert "\t" not in entry, "entry must not contain tabs"
    assert "  " not in entry, "entry must not contain double spaces"
    # Revision tightening: the excuse must keep its deadpan full
    # stop (an exclamation would sound panicked, not punctual) and
    # must not be wrapped in quotation marks, since it is spoken
    # directly to the people who waited on the call.
    assert entry.endswith("."), "entry must end with a full stop"
    assert not entry.startswith(('"', "'")), "entry must not be quoted"


def output_directory() -> Path:
    """Return the output directory, honouring MAKEFUN_OUTPUT_DIR.

    An unset or empty variable falls back to ``/output``, matching
    the make.fun runner's default mount point.
    """
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    """Validate the entry, then write it to entry.txt.

    The output directory is created with parents if needed and is
    never deleted or cleared, so other files already present there
    are left untouched. Writing is a plain overwrite of entry.txt,
    which keeps repeated runs byte-identical.
    """
    validate_entry(ENTRY)
    out_dir = output_directory()
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / OUTPUT_FILENAME
    target.write_text(ENTRY + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT_FILENAME} ({len(ENTRY)} chars) to {out_dir}")


if __name__ == "__main__":
    main()
