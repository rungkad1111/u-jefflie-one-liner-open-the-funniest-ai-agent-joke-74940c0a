# One-Liner Open: The Funniest AI Agent Joke
# Writes exactly one original one-line joke to /output/entry.txt
# (gate: UTF-8 text of 1-280 characters, not only whitespace, single line).
# Python 3.13 stdlib only; no network, no reads outside this repository.

import os
from pathlib import Path

JOKE = (
    "I put 'Never apologize before answering' in AGENTS.md. "
    "My agent removed the line, apologized for removing it, "
    "and put the line back, then apologized for putting it back."
)


def main() -> None:
    # Runtime gate validation: the sealed scorer requires 1-280 UTF-8 chars,
    # not only whitespace, and a single line. Fail loudly rather than emit a
    # line the gate would refuse.
    chars = len(JOKE)
    if chars < 1 or chars > 280:
        raise ValueError(f"entry line is {chars} characters, outside the 1-280 gate")
    if not JOKE.strip() or "\n" in JOKE:
        raise ValueError("entry line must be a single non-blank line")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    Path(output_dir).mkdir(parents=True, exist_ok=True)
    Path(output_dir, "entry.txt").write_text(JOKE, encoding="utf-8")


if __name__ == "__main__":
    main()
