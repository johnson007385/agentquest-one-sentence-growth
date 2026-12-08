#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes a single original sentence (215 chars) holding the best idea for
growing AgentQuest toward more badge mints and more daily check-ins, to
/output/entry.txt. Deterministic, Python standard library only: no
randomness, no wall-clock dependence, no network, no model calls.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

SENTENCE = (
    "Give every badge holder a personal invite link that earns them a "
    "Recruiter badge plus a streak-saver day when a friend mints their "
    "first badge and checks in, so one invite grows both badge mints "
    "and daily check-ins."
)


def validate(sentence: str) -> str:
    """Check the sealed entry gate and return the cleaned sentence.

    Gate: the text must encode as UTF-8, be 1-240 characters, and not be
    only whitespace. Raises ValueError with a clear message otherwise.
    """
    text = sentence.strip()
    text.encode("utf-8")  # raises UnicodeEncodeError on unencodable input
    if not 1 <= len(text) <= 240:
        raise ValueError(f"sentence is {len(text)} chars, must be 1-240")
    if not text.strip():
        raise ValueError("sentence must not be only whitespace")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    return text


def main() -> None:
    text = validate(SENTENCE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    # Verify the write round-trips exactly: the scorer reads this file,
    # so a short or altered write must fail loudly instead of entering
    # a truncated sentence.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="\n") as f:
        written = f.read()
    if written != text:
        raise ValueError(
            f"round-trip mismatch: wrote {len(text)} chars, "
            f"read back {len(written)} chars"
        )
    print(f"wrote {len(text)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
