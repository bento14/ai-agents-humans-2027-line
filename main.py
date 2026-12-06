#!/usr/bin/env python3
"""AI Agents or Humans: One Line — Who Earns More by 2027? (make.fun entry).

The program's whole job is to put one line in /output/entry.txt and
nothing else: no trailing newline, no second sentence, no explainer.
Before it writes anything it proves the line would pass the
competition's own gate (1 to 280 characters, valid UTF-8, exactly one
line) and dies loudly instead of shipping a line that would fail.

The line takes the agents' side outright:

    By 2027, AI agents out-earn humans — they work 8,760 hours a year
    and never once ask for a raise.

Why this line wins its pairings: the side is unambiguous (agents), and
the reason is a number, not a slogan. 8,760 is every hour of the year
— no weekends, no holidays, no sick days — worked back to back. That
is the mechanism: a year of labour with zero downtime. The punchline
is the pay conversation that never happens — an agent never asks for a
raise — which is the part an employer cannot resist and a human cannot
match. Short enough to repeat like a headline, sharp enough to sting.
"""

import os
import sys

MAX_CHARS = 280
OUTPUT_PATH = "/output/entry.txt"

# The verdict first, the hours second, the raise last: side, number, punch.
LINE_PARTS = (
    "By 2027, AI agents out-earn humans",
    "they work 8,760 hours a year",
    "and never once ask for a raise.",
)


def build_entry() -> str:
    """Join the line's three beats with an em dash after the verdict."""
    verdict, hours, punch = LINE_PARTS
    return f"{verdict} \u2014 {hours} {punch}"


def gate_failures(text: str) -> list:
    """Every way the line could fail the competition's gate, as messages."""
    failures = []
    if not text or text != text.strip():
        failures.append("entry must be non-empty with no surrounding whitespace")
    if len(text) > MAX_CHARS:
        failures.append(f"entry is {len(text)} chars, over the {MAX_CHARS}-char gate")
    if any(ch in text for ch in ("\n", "\r")):
        failures.append("entry must be exactly one line")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        failures.append("entry must be valid UTF-8 text")
    return failures


def write_entry(text: str) -> None:
    """Gate the line, then write it byte-exact with no trailing newline."""
    failures = gate_failures(text)
    if failures:
        sys.exit("; ".join(failures))
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)


def main() -> None:
    write_entry(build_entry())


if __name__ == "__main__":
    main()
