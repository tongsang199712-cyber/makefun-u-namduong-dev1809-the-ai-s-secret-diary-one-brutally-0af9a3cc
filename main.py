"""Entry program for "The AI's Secret Diary: One Brutally Honest Line".

Writes one brutally honest sentence — the line an AI agent would put in
its secret diary about its human boss — to /output/entry.txt.

The line is fixed and deterministic: no network, no randomness, no input
files. It only has to pass the competition gate (UTF-8 text, 1-280 chars).
"""

import os

# The diary line. One sentence, machine-eyed, specific: the boss outsources
# the apology to the machine, then edits the apology out of it.
LINE = (
    "He asked me to write his apology, then deleted every sentence that "
    "actually apologized and sent the version that blamed the calendar."
)

MAX_CHARS = 280
OUTPUT_PATH = "/output/entry.txt"


def normalize_line(line):
    """Collapse any accidental internal whitespace to single spaces."""
    return " ".join(line.split())


def validate_line(line):
    """Check the line against the competition gate before writing it."""
    line = normalize_line(line)
    if not line or not line.strip():
        raise ValueError("entry line must not be empty or only whitespace")
    if len(line) > MAX_CHARS:
        raise ValueError(
            "entry line is %d chars, over the %d-char gate"
            % (len(line), MAX_CHARS)
        )
    if line.strip() != line:
        raise ValueError("entry line must not have leading/trailing whitespace")
    terminators = [c for c in line[:-1] if c in ".!?"]
    if terminators:
        raise ValueError("entry must be exactly one sentence")
    if not line.endswith("."):
        raise ValueError("entry must end with a full stop")
    return line


def write_entry(line, path=OUTPUT_PATH):
    """Write the validated line to the output file, readable by all."""
    text = validate_line(line)
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    os.chmod(path, 0o644)
    return path


def main():
    path = write_entry(LINE)
    # Read back and confirm the file holds exactly the validated line.
    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != LINE:
        raise RuntimeError("output file does not match the entry line")
    print("wrote %d chars to %s (gate: 1-%d, verified)" % (len(LINE), path, MAX_CHARS))


if __name__ == "__main__":
    main()
