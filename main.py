#!/usr/bin/env python3
"""What Your Empty Mug Texts You at 3 PM."""

# Outputs a deadpan text message from an empty desk mug to its drinker at 3 PM, begging for a refill.
import os

OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    message = "You made coffee in me at 9 AM and bailed by noon. It's 3 PM. Pour me another?"
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(message + "\n")


if __name__ == "__main__":
    main()
