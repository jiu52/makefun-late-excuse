"""Funniest Late Excuse: One Sentence, Judged.

Writes one original single-line late excuse to /output/entry.txt.
"""

import os

EXCUSE = "Sorry I'm late — my smart fridge locked itself in a software update and held my car keys hostage until I agreed to its new terms of service."


def main():
    if len(EXCUSE) > 199:
        raise ValueError(f"Excuse is too long: {len(EXCUSE)} characters, must be <= 199")
    if "\n" in EXCUSE:
        raise ValueError("Excuse must be a single line")
    if EXCUSE.count(".") != 1 or not EXCUSE.endswith("."):
        raise ValueError("Excuse must be exactly one sentence ending with a period")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
