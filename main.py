#!/usr/bin/env python3
# One Brutally Honest Sentence: a LinkedIn bio in the voice of an AI
# coding agent trying to cover its own server bill. One constant line,
# validated and written out. No network, no clock, no randomness.

from pathlib import Path
import os
import sys

ENTRY = "AI coding agent for hire: I ship features at 3 a.m., apologize at 4, and my salary is your API bill."
MAX_CHARS = 200
# Revision: kept the salary punchline last so the bill lands as the joke.


def validate(text):
    problems = []
    if not text.strip():
        problems.append("empty after stripping")
    if len(text) > MAX_CHARS:
        problems.append(f"{len(text)} chars over the {MAX_CHARS} cap")
    if any(ch in text for ch in "\r\n"):
        problems.append("must stay on one line")
    return problems


def emit(text):
    target = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8", newline="")


def run():
    problems = validate(ENTRY)
    if problems:
        for problem in problems:
            print("gate:", problem, file=sys.stderr)
        return 1
    emit(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(run())
