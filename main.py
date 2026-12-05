"""One Brutally Honest Sentence — make.fun one-liner entry.

Writes the single entry line to /output/entry.txt (UTF-8), which is
what the grader reads. Deterministic, standard library only, and
the salary punchline stays last so the bill lands as the joke.
"""

import os
import sys

ENTRY = (
    "AI coding agent for hire: I ship features at 3 a.m., "
    "apologize at 4, and my salary is your API bill."
)

OUTPUT_DIR = "/output"
OUTPUT_NAME = "entry.txt"


def write_entry(text: str) -> str:
    """Write the entry text to the output file and return its path."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, OUTPUT_NAME)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    return path


def main() -> int:
    if not ENTRY.strip():
        print("entry text is empty", file=sys.stderr)
        return 1
    written = write_entry(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {written}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
