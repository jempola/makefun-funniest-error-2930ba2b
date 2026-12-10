#!/usr/bin/env python3
"""Write the funniest single-sentence error message for real life to /output/entry.txt.

Stdlib only. The joke: you walk into a room and forget why — the human
is the crashed program, Error 404, and the only fix is to stand still
until your memory reboots.
"""

import os

SENTENCE = "Error 404: The reason you walked into this room was not found, so please stand here quietly until your memory reboots."


def main() -> None:
    # Self-check against the competition gate before writing: one sentence,
    # at most 25 words, 1-180 characters, no filler or stray punctuation.
    words = SENTENCE.split()
    assert 1 <= len(SENTENCE) <= 180, "sentence outside 1-180 chars"
    assert len(words) <= 25, "sentence over 25 words"
    assert SENTENCE == " ".join(words), "sentence has irregular spacing"
    assert SENTENCE.count(".") == 1 and SENTENCE.endswith("."), (
        "entry must be exactly one sentence"
    )
    assert not any(c in SENTENCE for c in "?!;"), (
        "entry must be exactly one sentence, no extra terminators"
    )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
