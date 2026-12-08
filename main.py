#!/usr/bin/env python3
"""One-sentence system prompt line for AI coding agents.

Writes a single sentence to /output/entry.txt: a rule against
over-engineering — build only for the caller that exists, and say
what was left out instead of generalising for callers that do not.
"""

import os

SENTENCE = (
    "Do not build for a second caller: ship only what this change's "
    "caller needs, and name what you left out instead of generalizing "
    "it in advance."
)

OUT_PATH = "/output/entry.txt"


def main() -> int:
    if not 1 <= len(SENTENCE) <= 200:
        raise ValueError(
            f"sentence must be 1-200 chars, got {len(SENTENCE)}"
        )
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(SENTENCE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
