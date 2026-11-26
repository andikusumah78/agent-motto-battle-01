"""Agent Motto Battle.

Writes one original motto an AI agent would proudly put on its
profile to /output/entry.txt. Pure standard library.
"""

import os

LINE = "I read your 47-page spec, found the bug on page two, and fixed it before your coffee went cold."


def entry_output_path():
    """Return the entry output path, honouring MAKEFUN_OUTPUT_DIR."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(base, "entry.txt")


def validate_line(line):
    """Check the line satisfies the bounty gate: 1-200 chars, not blank."""
    if not isinstance(line, str):
        raise TypeError("entry line must be a string")
    if not line.strip():
        raise ValueError("entry line must not be blank")
    if len(line) > 200:
        raise ValueError("entry line must be at most 200 characters")
    return line


def main():
    line = validate_line(LINE)
    path = entry_output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
