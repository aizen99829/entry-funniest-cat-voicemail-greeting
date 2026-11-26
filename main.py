#!/usr/bin/env python3
"""Funniest Cat Voicemail Greeting -- a one-line entry for make.fun.

The joke is a collision of two registers. On one side there is the
voicemail greeting: polite, recorded, businesslike, the kind of message
a responsible adult leaves on their phone. On the other side there is
a cat: an animal that has never once been polite about anything, and
that treats every closed door and every late dinner as a personal
insult delivered on purpose.

So the cat records the greeting itself. It keeps the formal shape --
"Hi, you've reached...", "leave a message after the tone" -- but it
fills that shape with grievances. The food is late. The bedroom door
is shut. Nobody has apologised. The beep at the end is not a beep at
all: it is a meow, because the cat is in charge of the machine now.

This program does one small thing: it writes that single recorded
greeting, exactly one line, to /output/entry.txt. The cat, for the
record, has reviewed this file and found it acceptable -- mostly
because it mentions the dinner situation, which remains unresolved.
"""

import os
import sys


# The greeting itself. Miso is the cat: proud, punctual about meals,
# and convinced the human is staff. The humour lives in the mismatch
# between the courteous voicemail frame and the list of complaints
# stuffed inside it -- dinner late, door closed, no apology offered.
# The sign-off replaces the usual beep with a meow, which is the only
# honest sound a cat would ever leave on a recording.
GREETING = (
    "Hi, you've reached Miso. I can't come to the phone -- dinner is "
    "forty minutes late, the bedroom door is closed, and you still "
    "haven't apologised. Leave a message after the meow. Meow."
)


def output_path() -> str:
    """Where the greeting goes: the grader's output directory."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def main() -> int:
    # One line, nothing else. The grader reads entry.txt and judges the
    # single greeting it finds there, so the program writes exactly
    # that: the line, plus a trailing newline, and no extra chatter
    # in the file itself.
    line = GREETING.strip()
    # Guardrails before anything touches the disk: the entry must be a
    # single line, and it must stay short enough to be spoken in one
    # breath, the way a real voicemail greeting would be. If either
    # rule ever broke, failing loudly here beats shipping a broken file.
    if "\n" in line or "\r" in line:
        print("error: greeting must be exactly one line", file=sys.stderr)
        return 1
    if len(line) > 200:
        print("error: greeting is too long", file=sys.stderr)
        return 1
    path = output_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(f"Wrote {len(line)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
