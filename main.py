#!/usr/bin/env python3
"""Emit the one-sentence noodle upgrade to /output/entry.txt."""
from pathlib import Path

SENTENCE = (
    "Whisk a raw egg yolk with a spoon of chili crisp into the hot broth "
    "off the heat: it turns glossy and silky, clings to every noodle, "
    "and tastes like a noodle-bar bowl for pennies."
)
LIMIT = 180


def entry_text() -> str:
    """Check the sentence against the gate and add its final newline.

    One upgrade only: the yolk-and-chili-crisp emulsion is the whole
    trick, so nothing else may sneak into the bowl or the sentence.
    """
    if "\n" in SENTENCE:
        raise ValueError("the upgrade must be a single sentence on one line")
    if len(SENTENCE) + 1 > LIMIT:
        raise ValueError("the sentence is longer than the gate allows")
    return SENTENCE + "\n"


def main() -> None:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(entry_text(), encoding="utf-8")


if __name__ == "__main__":
    main()
