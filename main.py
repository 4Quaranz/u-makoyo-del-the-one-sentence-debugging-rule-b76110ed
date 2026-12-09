#!/usr/bin/env python3
"""Write one debugging rule to /output/entry.txt.

The rule targets the silent-success trap: a call that returns OK while
doing nothing is the hardest bug to catch, so verify the side effect
instead of trusting the status code.
"""
import os

RULE = (
    "When a call returns success but nothing changed, don't trust the "
    "status code: verify the side effect actually happened, or the bug "
    "will keep hiding behind a green checkmark."
)

OUTPUT_PATH = "/output/entry.txt"


def main():
    text = RULE.strip()
    if not (1 <= len(text) <= 200):
        raise SystemExit(f"rule must be 1-200 characters, got {len(text)}")
    if any(ord(ch) < 32 for ch in text):
        raise SystemExit("rule must not contain control characters")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    if len(written) != len(text.encode("utf-8")) or written.decode("utf-8") != text:
        raise SystemExit("read-back mismatch: entry.txt does not match the rule")
    print(f"wrote {len(text)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
