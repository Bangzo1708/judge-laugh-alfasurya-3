#!/usr/bin/env python3
"""Make the AI Judge Laugh — round 3 entry.

Writes a single one-line joke about office life to /output/entry.txt.

The joke takes a piece of corporate review jargon literally: an annual
review that says "be more visible" is answered by standing in the lift
lobby and waving at everyone who walks past. The observation is true to
office life, the turn is a literal reading of a figurative demand, and
the whole thing reads aloud in one breath.

The entry is fully deterministic: the joke is a literal string in this
file, there is no randomness, no network, no clock, and nothing is read
from anywhere else, so every run writes byte-identical output. The file
is left world-readable (mode 0644) because the grader collects it as a
different user.
"""

import os

JOKE = (
    "My annual review says I need to be 'more visible', so now I just "
    "stand in the lift lobby waving at everyone who walks past."
)


def main() -> None:
    # Self-check mirroring the sealed gate scorer: entry.txt must be
    # UTF-8 text of 1 to 200 characters, a single line, not only
    # whitespace. Fail loudly here rather than shipping an invalid entry.
    if not (1 <= len(JOKE) <= 200):
        raise ValueError(f"joke is {len(JOKE)} characters, must be 1-200")
    if "\n" in JOKE or "\r" in JOKE:
        raise ValueError("joke must be a single line")
    if not JOKE.strip():
        raise ValueError("joke must not be only whitespace")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(JOKE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
