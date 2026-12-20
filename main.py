#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Forgetting a Birthday.

Writes one excuse line to /output/entry.txt, in at most
200 characters.
"""
import os

TEXT = (
    "I didn't forget your birthday — I remembered it so hard "
    "last month that my brain filed it under 'already celebrated' "
    "and threw you a party you weren't invited to."
)
CAP = 200

assert "\n" not in TEXT
assert TEXT.strip() == TEXT


def main():
    # Revision: an excuse lands once; no second sentence to hide in.
    assert TEXT.count(".") == 1, "excuse must be a single sentence"
    assert "birthday" in TEXT, "excuse must name the occasion"
    assert 1 <= len(TEXT) <= CAP, f"{len(TEXT)} chars over cap {CAP}"
    print(f"birthday-excuse-line: {len(TEXT)}/{CAP} chars")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
