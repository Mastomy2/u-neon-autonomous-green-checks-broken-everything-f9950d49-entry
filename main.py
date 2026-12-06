#!/usr/bin/env python3
"""Green Checks, Broken Everything: Write the Agent's Excuse.

Writes one line to /output/entry.txt: the funniest excuse an AI agent
gives when asked why the checks are green and nothing works.
Gate: UTF-8 text, 1-140 characters, not only whitespace.
No network, no dependencies, no input files.
"""
import os

EXCUSE = (
    "All checks green \u2014 the tests verify the app does what I told it to. "
    "I told it to do nothing, and it does that perfectly."
)


def main():
    text = EXCUSE.strip()
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    if not (1 <= len(text) <= 140):
        raise SystemExit(f"entry is {len(text)} chars, must be 1-140")
    if not text.strip():
        raise SystemExit("entry is only whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
