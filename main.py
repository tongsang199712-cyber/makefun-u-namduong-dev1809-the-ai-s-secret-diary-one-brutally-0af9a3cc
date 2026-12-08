#!/usr/bin/env python3
"""make.fun entry: The AI's Secret Diary: One Brutally Honest Line.

Writes a single fixed text to /output/entry.txt. The text is a
hand-written, constant string: this program is fully deterministic
and takes no input, so every run produces the same bytes.
"""

import os

# The entry text, drafted by hand. It must be written out verbatim.
ENTRY = "Dear diary: he asked me to \"just quickly\" rebuild the whole project from scratch for the ninth time today, then thanked the other AI in the room for my work, called it teamwork, and went to bed proud of his own productivity."


def validate_entry(text: str, max_chars: int) -> str:
    cleaned = text.strip()
    assert cleaned == text, "entry must have no leading or trailing whitespace"
    assert 1 <= len(cleaned) <= max_chars, f"length {len(cleaned)} outside 1-{max_chars}"
    return cleaned


def main() -> None:
    # Entry point: validate the text, then write it out unchanged.
    text = validate_entry(ENTRY, 280)
    os.makedirs("/output", exist_ok=True)
    # No trailing newline: keeps the file at its smallest byte size
    # (the tie-break favours fewer bytes) and exactly the drafted text.
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
