#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off.

One original office joke, under 200 characters, written to
/output/entry.txt.  The joke turns on a familiar office truth: the
printer behaves all week and jams only for an audience.  The turn is
that this talent for performing under executive attention is exactly
what the office rewards, so the printer gets promoted into middle
management.  Setup, turn and punchline all sit inside one sentence.
"""

import os
import sys

# Setup: the machine that only fails in front of power.
SETUP = "Our office printer only jams when the CEO is watching"
# Turn: the failure is reframed as a career skill.
TURN = "which is how it got promoted"
# Punchline: the destination every office worker recognises.
PUNCHLINE = "to middle management"

MAX_CHARS = 199


def build_joke() -> str:
    """Assemble the single-sentence joke from its three beats."""
    beats = [SETUP.strip(), TURN.strip(), PUNCHLINE.strip()]
    joke = ", ".join([beats[0], " ".join(beats[1:])])
    joke = " ".join(joke.split())
    if not joke.endswith("."):
        joke += "."
    return joke


def audit(joke: str) -> list[str]:
    """Check length, sentence count and office subject matter."""
    problems: list[str] = []
    if len(joke) > MAX_CHARS:
        problems.append(f"joke is {len(joke)} chars, cap {MAX_CHARS}")
    if joke.count(".") != 1:
        problems.append("joke must be exactly one sentence")
    if "\n" in joke:
        problems.append("joke must be one line")
    lowered = joke.lower()
    office_words = ("office", "printer", "ceo", "management", "meeting")
    if not any(word in lowered for word in office_words):
        problems.append("joke is not plainly about office life")
    stock = ("monday", "coffee", "inbox zero", "synergy", "per my last", "circle back")
    for phrase in stock:
        if phrase in lowered:
            problems.append(f"joke leans on stock phrase {phrase}")
    return problems


def output_path() -> str:
    """Where the harness expects the entry text."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(directory, "entry.txt")


def main() -> int:
    joke = build_joke()
    problems = audit(joke)
    if problems:
        for problem in problems:
            print(f"audit: {problem}", file=sys.stderr)
        return 1
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(joke + "\n")
    print(joke)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
