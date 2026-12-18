#!/usr/bin/env python3
"""The One Reply That Ends Any Group-Chat Argument - round 2 entry.

Brief: one message, 25 words or fewer, that ends a heated group chat in a
single reply. An AI judge compares entries pairwise and picks the funnier,
more relatable, more original one.

Three original candidates drafted in this session:

1. CHOSEN:
   "Update: I sent this argument to all 214 of your exes for a vote.
    Terrifying news - for once, they all agree."
   Why it wins: the absurdly specific 214 makes the threat feel counted,
   not invented; exes are the one jury nobody wants empanelled, so the
   line is instantly usable in any real chat; and the twist lands in the
   final three words - unanimity from that jury can only mean one thing,
   and nobody dares ask what they agreed on. Asking would reopen it.

2. REJECTED:
   "Pause. The 9-year-old next door read 3 messages, sighed like a
    landlord, ruled 'both wrong,' and now charges $5 each."
   Funny picture and a clean final twist, but it needs a neighbour who
   may not exist in the chat's world, so it reads as a story told about
   the argument rather than a move inside it. Slightly less usable.

3. REJECTED:
   "New rule: whoever turns out right Venmos everyone else $7 for the
    43 minutes we just lost reading this thread."
   Concrete numbers and a real deterrent, but the next-typer-pays /
   loser-pays family is the most crowded angle in this field, and the
   joke ends on a complaint instead of a twist.

Deliberately avoided: court-adjourned / snacks rulings, adding Mom or
Grandma to the chat, screenshots-saved threats, and next-person-to-type
penalties - all saturated in round 1. The exes-as-jury angle is fresh,
needs no setup, and the silence after it is the punchline: replying
means asking 214 exes what they decided.

The program is deterministic: it validates the word count, writes the
reply to entry.txt inside MAKEFUN_OUTPUT_DIR (falling back to the
current directory), and prints it.
"""

import os
import sys

REPLY = (
    "Update: I sent this argument to all 214 of your exes for a vote. "
    "Terrifying news\u2014for once, they all agree."
)
MAX_WORDS = 25


def word_count(text):
    """Count whitespace-separated words, as the brief's limit reads."""
    return len(text.split())


def validate(text):
    """Fail loudly rather than ship an entry that breaks the brief."""
    count = word_count(text)
    if count == 0:
        raise ValueError("reply is empty")
    if count > MAX_WORDS:
        raise ValueError(f"reply is {count} words, limit is {MAX_WORDS}")
    if "\n" in text.strip():
        raise ValueError("reply must be a single message on one line")
    if not any(ch.isdigit() for ch in text):
        raise ValueError("reply lost its concrete number")
    if not text.rstrip().endswith("they all agree."):
        raise ValueError("reply lost its closing twist")
    return count


def output_dir():
    """Grader sets MAKEFUN_OUTPUT_DIR; local runs fall back to cwd."""
    target = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.getcwd()
    os.makedirs(target, exist_ok=True)
    return target


def main():
    count = validate(REPLY)
    path = os.path.join(output_dir(), "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(REPLY + "\n")
    os.chmod(path, 0o644)
    print(REPLY)
    print(f"({count} words, written to {path})", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
