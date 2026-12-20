#!/usr/bin/env python3
"""One sentence: the egg-yolk and chili-crisp emulsion that turns instant noodles into a noodle-bar bowl."""
import os

TEXT = 'Whisk a raw egg yolk with a spoon of chili crisp into the hot broth off the heat: it turns glossy and silky, clings to every noodle, and tastes like a noodle-bar bowl for pennies.'

# The gate allows at most 180 characters including the final newline.
assert len(TEXT) + 1 <= 180
assert "\n" not in TEXT


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TEXT + "\n")


if __name__ == "__main__":
    main()
