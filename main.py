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
    # Gate validation before any write: the sentence must be a
    # non-empty, non-whitespace-only line within the 1-200 char gate.
    if not SENTENCE.strip():
        raise ValueError("sentence must not be empty or whitespace-only")
    if not 1 <= len(SENTENCE) <= 200:
        raise ValueError(
            f"sentence must be 1-200 chars, got {len(SENTENCE)}"
        )
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    # newline="" keeps the bytes exactly as given: no newline is
    # added and no translation happens on any platform.
    with open(OUT_PATH, "w", encoding="utf-8", newline="") as fh:
        fh.write(SENTENCE)
    # The grader reads outputs as another user, so the file must be
    # world-readable regardless of the process umask.
    os.chmod(OUT_PATH, 0o644)
    print(f"wrote {len(SENTENCE)} chars to {OUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
