#!/usr/bin/env python3
"""Write the keys' one-sentence excuse (grocery bags, coat pocket, Tuesdays) to /output/entry.txt."""
import os

SENTENCE = (
    "In our defense, you grabbed both grocery bags and elbowed the door shut "
    "while we were napping in your coat pocket, where—unlike the spare key, "
    "who gets emergencies—we only ever get Tuesdays."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
